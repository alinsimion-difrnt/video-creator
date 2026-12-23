#!/usr/bin/env python3
"""video + captions.txt -> video cu caption: caseta de sticla blurata, cuvintele se aprind cand sunt spuse."""
import argparse, json, os, subprocess as sp, unicodedata
from fractions import Fraction
from functools import lru_cache
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from common import Aligner, audio, read_captions

p = argparse.ArgumentParser()
p.add_argument('video'); p.add_argument('captions'); p.add_argument('out', help='.mp4, sau .jpg cu --preview')
p.add_argument('--preview', help='secunde separate prin virgula, sau "auto": plansa cu cadre in loc de video')
p.add_argument('--y', type=float, help='centrul casetei, 0 = sus, 1 = jos (implicit 0.7495 pe vertical)')
p.add_argument('--size', type=float, default=1, help='marimea textului, 1 = ca in referinta')
p.add_argument('--keep-size', action='store_true', help='pastreaza rezolutia peste 1080p (mult mai lent)')
a = p.parse_args()

# ---- informatii despre video
i = json.loads(sp.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', a.video],
                      capture_output=True, check=True).stdout)
v = next(s for s in i['streams'] if s['codec_type'] == 'video' and not s.get('disposition', {}).get('attached_pic'))
au = next((s for s in i['streams'] if s['codec_type'] == 'audio'), None)
W, H = v['width'], v['height']
rot = next((d['rotation'] for d in v.get('side_data_list', []) if 'rotation' in d), 0)
if abs(int(rot)) % 180 == 90: W, H = H, W
if min(W, H) > 1080 and not a.keep_size:
    k = 1080 / min(W, H); W, H = W * k, H * k
W, H = int(round(W / 2)) * 2, int(round(H / 2)) * 2
r, g = Fraction(v['r_frame_rate']), Fraction(v.get('avg_frame_rate') or '0/1') if v.get('avg_frame_rate') != '0/0' else 0
fps = r
if g and abs(float(r - g)) > .02 * float(r) and r > 60:   # rata variabila cu valoare declarata fara sens
    fps = Fraction(min((24, 25, 30, 50, 60), key=lambda q: abs(q - float(g))))
if fps > 60: fps = Fraction(60)
DUR = float(v.get('duration') or i['format']['duration'])

# ---- stilul: masurat cadru cu cadru pe clipul de referinta (1080x1920, 30 fps); pixelii se scaleaza cu S
S = min(W, H) / 1080 * a.size
CY = H * (a.y if a.y is not None else .7495 if H > W * 1.2 else .86 if W > H * 1.2 else .82)
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'Poppins-Bold.ttf')
FS, LS = 52.25 * S, .0159                       # marimea literei; spatierea dintre litere, in em
PADX, PH, BASE = 42 * S, 126 * S, 79.6 * S      # marginea laterala, inaltimea casetei, linia de baza fata de sus
RAD, SQ = 56 * S, 2.3                           # colt "squircle": raza si exponentul superelipsei (2 = cerc)
BLUR = 19 * S                                   # sigma; se blureaza copia decupata, deci marginile raman mai clare
TINT, MIX = np.array([126, 114, 86], np.float32), .395   # tenta sticlei (BGR) si cat de tare coloreaza
WHITE, DIM, FADE = 252, .30, .10                # albul textului, opacitatea cuvintelor nespuse, aprinderea liniara (s)
SYNC, HOLD = .016, .30                          # intarzierea fata de aliniere; cat ramane caseta dupa ultimul cuvant (s)
SNAP, SNAPGAP = .095, .17                       # cuvant mai scurt de atat / urmatorul vine mai repede: se aprinde brusc


@lru_cache(None)
def font(s): return ImageFont.truetype(FONT, s)


# ---- cand se spune fiecare cuvant
def width(t, s): return font(s).getlength(t) + LS * s * len(t)


wav, al, C = audio(a.video) if au else np.zeros(int(DUR * 16000), np.float32), Aligner(), []
if al.s is None: print('Fara modelul de aliniere: momentele cuvintelor sunt estimate din lungimea lor.')
for s, e, boxes in read_captions(a.captions):
    e = min(e, DUR); boxes = [[(unicodedata.normalize('NFC', w), q) for w, q in b] for b in boxes]; flat = [w for b in boxes for w in b]
    if s >= e: raise SystemExit(f'Intervalul care incepe la {s} este dupa sfarsitul videoului ({DUR:.2f} s)')
    t, _ = al.words(wav, s, e, [q for _, q in flat]); n = 0
    for b in boxes:
        tt = t[n:n + len(b)]; n += len(b)
        size = FS; txt = ' '.join(w for w, _ in b); full = width(txt, size)
        if full + 2 * PADX > W * .94:
            size = FS * (W * .94 - 2 * PADX) / full
            print(f'Caseta prea lata, text micsorat; mai bine o imparti in doua linii: "{txt}"')
        C.append({'w': [w for w, _ in b], 's': [x[0] + SYNC for x in tt], 'd': [x[1] - x[0] for x in tt], 'e': tt[-1][1] + SYNC, 'size': size})
C.sort(key=lambda c: c['s'][0])
al_s = [x for c in C for x in c['s']] + [1e9]; n = 0
for k, c in enumerate(C):
    c['snap'] = [d < SNAP or al_s[n + j + 1] - al_s[n + j] < SNAPGAP for j, d in enumerate(c['d'])]; n += len(c['w'])
    c['a'] = c['s'][0]                                    # apare odata cu primul cuvant
    c['b'] = min(C[k + 1]['s'][0] if k + 1 < len(C) else 1e9, c['e'] + HOLD)   # la pauze dispare brusc


# ---- desen
@lru_cache(64)
def text(ws, size, w, h, x0, y0):
    """Cate o masca pentru fiecare cuvant, litera cu litera (spatiere, pozitii la sfert de pixel)."""
    F, ls, out, pre = font(size * 4), LS * size, [], ''
    for t in ws:
        im = Image.new('L', (w * 4, h * 4)); d = ImageDraw.Draw(im); n = len(pre)
        for u in (t if max(t) < '\u0590' else [t]):       # scrierile legate (hindi etc.) nu se despart in litere
            x = F.getlength(pre + u) - F.getlength(u) + ls * 4 * n; n += len(u); pre += u
            d.text((x0 * 4 + x, y0 * 4), u, font=F, fill=255, anchor='ls')
        pre += ' '
        m = np.asarray(im.resize((w, h), Image.BOX), np.float32) / 255; X = np.flatnonzero(m.any(0))
        out.append((X[0], X[-1] + 1, m[:, X[0]:X[-1] + 1, None]) if len(X) else (0, 0, m[:, :0, None]))
    return out


@lru_cache(64)
def glass(w, h, x0, y0, bw, bh):
    """Masca squircle a casetei intr-un decupaj w x h si aceeasi masca blurata (pe sfert de rezolutie)."""
    r = min(RAD, bh / 2, bw / 2); x, y = np.arange(w) + .5 - x0, np.arange(h) + .5 - y0
    qx, qy = np.maximum(np.abs(x - bw / 2) - bw / 2 + r, 0)[None], np.maximum(np.abs(y - bh / 2) - bh / 2 + r, 0)[:, None]
    m = np.clip(.5 + r - (qx ** SQ + qy ** SQ) ** (1 / SQ), 0, 1).astype(np.float32)[..., None]
    return m, soft(m)[..., None]


def soft(z):
    h, w = z.shape[:2]; q = cv2.resize(z, (max(1, w // 4), max(1, h // 4)), interpolation=cv2.INTER_AREA)
    return cv2.resize(cv2.GaussianBlur(q, (0, 0), BLUR / 4, borderType=cv2.BORDER_CONSTANT), (w, h), interpolation=cv2.INTER_CUBIC)


def draw(f, t):
    c = next((c for c in C if c['a'] <= t < c['b']), None)
    if c is None: return f
    U = [1. if z and t >= s else min(1, max(0, (t - s) / FADE)) for s, z in zip(c['s'], c['snap'])]
    bw = width(' '.join(c['w']), c['size']) + 2 * PADX; bx, by = (W - bw) / 2, float(round(min(max(CY - PH / 2, 0), H - PH)))
    P = int(3 * BLUR) + 2; y0, y1 = max(0, int(by) - P), min(H, int(by + PH) + P); x0, x1 = max(0, int(bx) - P), min(W, int(bx + bw) + P)
    d = f[y0:y1, x0:x1]; z = d.astype(np.float32); h, w = d.shape[:2]
    m, ma = glass(w, h, bx - x0, by - y0, bw, PH)
    g = (soft(z * m) + (1 - ma) * z) * (1 - MIX) + TINT * MIX
    z += (g - z) * m * (U[0] if len(U) == 1 else 1)       # caseta de un singur cuvant apare odata cu el
    y = by - y0 + BASE + (c['size'] / FS - 1) * (BASE - PH / 2)   # textul micsorat ramane centrat pe verticala
    for k, (u, (l, r, im)) in enumerate(zip(U, text(tuple(c['w']), c['size'], w, h, bx - x0 + PADX, y))):
        o = u if k == 0 else DIM + (1 - DIM) * u           # primul cuvant porneste de la 0, restul de la DIM
        z[:, l:r] += (WHITE - z[:, l:r]) * im * o
    d[:] = np.clip(z + .5, 0, 255).astype(np.uint8)
    return f


# ---- citire / scriere cu culorile pastrate (HDR de telefon -> SDR)
Q = 'flags=accurate_rnd+full_chroma_int+full_chroma_inp+bicubic'
hdr = v.get('color_transfer') in ('arib-std-b67', 'smpte2084')
mat = 'bt601' if v.get('color_space') in ('smpte170m', 'bt470bg') else 'bt709'
rng = 'pc' if v.get('color_range') == 'pc' else 'tv'
tone = 'zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:param=0.3:desat=0:peak=4.9,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,' if hdr else ''
if hdr: mat, rng = 'bt709', 'tv'
vf = f'{tone}scale={W}:{H}:in_color_matrix={mat}:in_range={rng}:{Q},setsar=1,format=bgr24'


def read(ss=None):
    pre = ['-ss', f'{ss:.3f}'] if ss is not None else []
    end = ['-frames:v', '1'] if ss is not None else []
    return ['ffmpeg', '-v', 'error', *pre, '-i', a.video, '-map', f"0:{v['index']}", *end, '-vf',
            vf if ss is not None else f'fps={fps},{vf}', '-f', 'rawvideo', '-']


N = W * H * 3
if a.preview:
    if a.preview == 'auto':
        k = max(1, -(-len(C) // 20)); ts = [min((c['s'][-1] + c['e']) / 2, DUR - .1) for c in C[::k]]
    else: ts = [float(x) for x in a.preview.split(',')]
    im = []
    for t in ts:
        b = sp.run(read(t), capture_output=True).stdout
        if len(b) < N: print(f'nu exista cadru la {t:.2f} s'); continue
        f = draw(np.frombuffer(b[:N], np.uint8).reshape(H, W, 3).copy(), t)
        k = 430 / W if H > W else 640 / W
        f = cv2.resize(f, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
        cv2.putText(f, f'{t:.1f}s', (8, 26), 0, .7, (0, 0, 0), 4, 16); cv2.putText(f, f'{t:.1f}s', (8, 26), 0, .7, (0, 255, 255), 1, 16)
        im.append(f)
    n = min(len(im), 5 if H > W else 3); im += [np.zeros_like(im[0])] * (-len(im) % n)
    cv2.imwrite(a.out, np.vstack([np.hstack(im[k:k + n]) for k in range(0, len(im), n)]))
    raise SystemExit(print('plansa:', a.out))

I = sp.Popen(read(), stdout=sp.PIPE, bufsize=N)
X = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
              '-i', a.video, '-map', '0:v', '-map', '1:a:0?', '-vf', f'scale=out_color_matrix=bt709:out_range=tv:{Q},format=yuv420p',
              '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-color_primaries', 'bt709', '-color_trc', 'bt709',
              '-colorspace', 'bt709', '-color_range', 'tv',
              *(['-c:a', 'copy'] if au and au['codec_name'] == 'aac' else ['-c:a', 'aac', '-b:a', '256k']),
              '-movflags', '+faststart', a.out], stdin=sp.PIPE)
n = 0
while len(b := I.stdout.read(N)) == N:
    X.stdin.write(draw(np.frombuffer(b, np.uint8).reshape(H, W, 3).copy(), n / float(fps)).tobytes()); n += 1
    if n % 500 == 0: print(f'{n / float(fps):.0f} / {DUR:.0f} s', flush=True)
X.stdin.close()
if I.wait() or X.wait(): raise SystemExit('ffmpeg s-a oprit cu eroare')
print(f'gata: {a.out}  {W}x{H}  {n} cadre  {n / float(fps):.2f} s')
