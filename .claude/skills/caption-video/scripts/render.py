#!/usr/bin/env python3
"""video + captions.txt -> video cu caption: caseta de sticla blurata, cuvintele se aprind cand sunt spuse."""
import argparse, json, os, subprocess as sp
from fractions import Fraction
from functools import lru_cache
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from common import Aligner, audio, read_captions

p = argparse.ArgumentParser()
p.add_argument('video'); p.add_argument('captions'); p.add_argument('out', help='.mp4, sau .jpg cu --preview')
p.add_argument('--preview', help='secunde separate prin virgula, sau "auto": plansa cu cadre in loc de video')
p.add_argument('--y', type=float, help='centrul casetei, 0 = sus, 1 = jos (implicit 0.75 pe vertical)')
p.add_argument('--size', type=float, default=1, help='marimea textului, 1 = ca in stilul original')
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

# ---- stilul: masurile sunt pentru 1080 px latime si se scaleaza
S = min(W, H) / 1080 * a.size
CY = H * (a.y if a.y is not None else .7484 if H > W * 1.2 else .86 if W > H * 1.2 else .82)
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'Poppins-Bold.ttf')
FS, PADX, PH, RAD = 54 * S, 42 * S, 126 * S, 48 * S
TINT, MIX = np.array([142, 134, 118], np.float32), .42   # gri-albastrui (BGR), cat de tare coloreaza sticla
DIM, FADE = .36, .12                                      # opacitatea cuvintelor nespuse, durata aprinderii (s)


@lru_cache(None)
def font(s): return ImageFont.truetype(FONT, s)


# ---- cand se spune fiecare cuvant
wav, al, C = audio(a.video) if au else np.zeros(int(DUR * 16000), np.float32), Aligner(), []
if al.s is None: print('Fara modelul de aliniere: momentele cuvintelor sunt estimate din lungimea lor.')
for s, e, boxes in read_captions(a.captions):
    e = min(e, DUR); flat = [w for b in boxes for w in b]
    if s >= e: raise SystemExit(f'Intervalul care incepe la {s} este dupa sfarsitul videoului ({DUR:.2f} s)')
    t, _ = al.words(wav, s, e, [q for _, q in flat]); n = 0
    for b in boxes:
        tt = t[n:n + len(b)]; n += len(b)
        size = FS; txt = ' '.join(w for w, _ in b); full = font(size).getlength(txt)
        if full + 2 * PADX > W * .94:
            size = FS * (W * .94 - 2 * PADX) / full
            print(f'Caseta prea lata, text micsorat; mai bine o imparti in doua linii: "{txt}"')
        C.append({'w': [w for w, _ in b], 's': [x[0] for x in tt], 'e': tt[-1][1], 'size': size})
C.sort(key=lambda c: c['s'][0])
for k, c in enumerate(C):
    nx = C[k + 1]['s'][0] - .04 if k + 1 < len(C) else DUR + 1
    c['a'] = c['s'][0] - .04
    c['b'] = nx if nx - c['e'] < .6 else c['e'] + .35     # ramane pana la urmatoarea; dispare la pauze


# ---- desen
@lru_cache(None)
def word(t, s):
    F = font(s); x, d = F.getmetrics()
    im = Image.new('L', (int(F.getlength(t)) + 12, x + d)); ImageDraw.Draw(im).text((4, 0), t, font=F, fill=255)
    return np.asarray(im, np.float32) / 255


@lru_cache(None)
def mask(w, h, r):
    im = Image.new('L', (w * 4, h * 4)); ImageDraw.Draw(im).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), r * 4, fill=255)
    return np.asarray(im.resize((w, h), Image.LANCZOS), np.float32)[..., None] / 255


def draw(f, t):
    c = next((c for c in C if c['a'] <= t < c['b']), None)
    if c is None: return f
    F = font(c['size']); xs, pre = [], ''
    for w in c['w']: xs.append(F.getlength(pre)); pre += w + ' '
    tw = F.getlength(pre[:-1]); bb = F.getbbox('Hx'); mid = (bb[1] + bb[3]) / 2
    w, h = int(round(tw + 2 * PADX)), int(round(PH)); x = int(round((W - w) / 2)); y = int(round(min(max(CY - h / 2, 0), H - h)))
    P = int(60 * S); y0, y1, x0, x1 = max(0, y - P), min(H, y + h + P), max(0, x - P), min(W, x + w + P)
    q = f[y0:y1, x0:x1]; z = cv2.GaussianBlur(cv2.resize(q, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 7 * S)
    z = cv2.resize(z, (q.shape[1], q.shape[0]))[y - y0:y - y0 + h, x - x0:x - x0 + w].astype(np.float32)
    m = mask(w, h, int(min(RAD, h / 2))); d = f[y:y + h, x:x + w]
    d[:] = (d * (1 - m) + (z * (1 - MIX) + TINT * MIX) * m + .5).astype(np.uint8)
    for wd, s, dx in zip(c['w'], c['s'], xs):
        u = min(1, max(0, (t - s + .04) / FADE)); o = DIM + (1 - DIM) * u * u * (3 - 2 * u)
        im = word(wd, c['size']); X, Y = int(round((W - tw) / 2 + dx - 4)), int(round(y + h / 2 - mid))
        X0, Y0 = max(X, 0), max(Y, 0); d = f[Y0:Y + im.shape[0], X0:X + im.shape[1]]
        k = (im[Y0 - Y:Y0 - Y + d.shape[0], X0 - X:X0 - X + d.shape[1]] * o)[..., None]
        d[:] = (d * (1 - k) + 255 * k + .5).astype(np.uint8)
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
