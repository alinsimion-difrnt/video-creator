"""Functii comune: sunet, aliniere cuvant cu cuvant, citirea fisierului de caption."""
import os, re, subprocess as sp
import numpy as np

MODELS = os.environ.get('CAPTION_MODELS', os.path.expanduser('~/.cache/caption-video'))
CTC = os.path.join(MODELS, 'sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12')


def audio(path):
    r = sp.run(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:a:0', '-ac', '1', '-ar', '16000',
                '-f', 'f32le', '-'], capture_output=True)
    if r.returncode or not r.stdout:
        raise SystemExit('Videoul nu are sunet sau nu poate fi citit: ' + r.stderr.decode()[-300:])
    return np.frombuffer(r.stdout, np.float32)


class Aligner:
    """Aliniere fortata CTC: gaseste cand se spune fiecare cuvant dintr-un text cunoscut."""

    def __init__(self):
        self.s = None
        model = os.path.join(CTC, 'model.int8.onnx')
        if not os.path.exists(model):
            return
        import onnxruntime as ort
        o = ort.SessionOptions()
        o.intra_op_num_threads = os.cpu_count() or 2
        self.s = ort.InferenceSession(model, o)
        self.tok = {}
        for line in open(os.path.join(CTC, 'tokens.txt'), encoding='utf-8').read().split('\n'):
            if ' ' in line:
                a, b = line.rsplit(' ', 1)
                self.tok.setdefault(a, int(b))

    def logp(self, x):
        x = (x - x.mean()) / (x.std() + 1e-5)
        l = self.s.run(None, {'x': x[None].astype(np.float32)})[0][0].astype(np.float64)
        return l - np.logaddexp.reduce(l, axis=1, keepdims=True)

    def words(self, wav, a, b, spoken):
        """spoken: lista de forme rostite. Intoarce ([(start, end)], scor); scor None = estimat."""
        wav = wav[int(a * 16000):int(b * 16000)]
        b = a + len(wav) / 16000
        clean = [re.sub(r"[^\w'\- ]", '', w.lower()).strip("-' ") for w in spoken]
        if self.s is not None and len(wav) > 3200:
            ids, own = [], []
            for i, w in enumerate(clean):
                if not w:
                    continue
                if ids:
                    ids.append(self.tok[' ']); own.append(-1)
                for c in w:
                    if c in self.tok:
                        ids.append(self.tok[c]); own.append(i)
            l = self.logp(wav)
            if ids and len(l) > len(ids) + 2:
                st, sc = self._viterbi(l, ids)
                f = (b - a) / len(l)
                out = [None] * len(spoken)
                for k, i in enumerate(own):
                    if i >= 0 and k in st:
                        s, e = a + st[k][0] * f, a + (st[k][1] + 1) * f
                        out[i] = (min(out[i][0], s), max(out[i][1], e)) if out[i] else (s, e)
                return self._fill(out, a, b), (sc - l.max(1).sum()) / len(ids)
        return self._even(clean, a, b, wav), None

    @staticmethod
    def _viterbi(l, ids):
        e = np.zeros(2 * len(ids) + 1, int)
        e[1::2] = ids
        m, F = len(e), len(l)
        d = np.full(m, -1e18); d[0], d[1] = l[0, 0], l[0, e[1]]
        bp = np.zeros((F, m), np.int8)
        skip = np.zeros(m, bool)
        skip[3::2] = e[3::2] != e[1:-2:2]
        for t in range(1, F):
            c1 = np.r_[-1e18, d[:-1]]
            c2 = np.where(skip, np.r_[-1e18, -1e18, d[:-2]], -1e18)
            s = np.stack([d, c1, c2]); k = s.argmax(0)
            d = s[k, np.arange(m)] + l[t, e]; bp[t] = k
        j = m - 1 if d[-1] > d[-2] else m - 2
        sc, path = d[j], [j]
        for t in range(F - 1, 0, -1):
            j -= int(bp[t, j]); path.append(j)
        st = {}
        for t, j in enumerate(path[::-1]):
            if j % 2:
                st.setdefault(j // 2, [t, t])[1] = t
        return st, sc

    @staticmethod
    def _even(clean, a, b, wav):
        """Fara model: imparte cuvintele dupa lungime, dar numai peste portiunile in care se aude vorbire."""
        n = len(wav) // 320
        w = np.cumsum([0] + [max(1, len(c)) + 1 for c in clean]) / sum(max(1, len(c)) + 1 for c in clean)
        if n < 5:
            x = a + (b - a) * w
        else:
            r = 20 * np.log10(np.sqrt((wav[:n * 320].reshape(n, 320) ** 2).mean(1)) + 1e-6)
            lo, hi = np.percentile(r, [15, 95]); on = (r > lo + .5 * (hi - lo)).astype(float)
            on = (np.convolve(on, np.ones(9), 'same') > 0) + 1e-3
            c = np.r_[0, np.cumsum(on)]; x = a + np.interp(w, c / c[-1], np.arange(n + 1) * .02)
        return [(float(p), float(p + (q - p) * .9)) for p, q in zip(x[:-1], x[1:])]

    @staticmethod
    def _fill(out, a, b):
        for i, w in enumerate(out):
            if w is None:
                p = out[i - 1][1] if i else a
                q = next((x[0] for x in out[i + 1:] if x), b)
                out[i] = (p, max(p, q))
        return out


WORD = re.compile(r'([^\s{}]+)(?:\{([^}]*)\}([^\s{}]*))?')


def read_captions(path):
    """captions.txt -> [(start, end, [[(scris, rostit), ...], ...])]"""
    seg = []
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        m = re.fullmatch(r'\[\s*([\d.]+)\s*-\s*([\d.]+)\s*\]', line)
        if m:
            a, b = float(m[1]), float(m[2])
            if b <= a:
                raise SystemExit(f'Linia {n}: sfarsitul trebuie sa fie dupa inceput')
            seg.append((a, b, []))
        elif not seg:
            raise SystemExit(f'Linia {n}: textul apare inainte de primul interval [start-sfarsit]')
        else:
            seg[-1][2].append([(w + z, s or w) for w, s, z in WORD.findall(line)])
    return [s for s in seg if s[2]]
