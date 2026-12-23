#!/usr/bin/env python3
"""video -> captions.txt (text impartit in casete scurte, cu intervale de timp, gata de corectat)."""
import argparse, os, re
import numpy as np
from common import MODELS, Aligner, audio

p = argparse.ArgumentParser()
p.add_argument('video'); p.add_argument('-o', default='captions.txt')
p.add_argument('--lang', default='ro', help='codul limbii vorbite: ro, en, ...')
p.add_argument('--max', type=int, default=21, help='caractere maxime intr-o caseta')
a = p.parse_args()
import sherpa_onnx as so

W = os.path.join(MODELS, 'sherpa-onnx-whisper-turbo', 'turbo-')
cores = os.cpu_count() or 2
rec = so.OfflineRecognizer.from_whisper(encoder=W + 'encoder.int8.onnx', decoder=W + 'decoder.int8.onnx',
                                        tokens=W + 'tokens.txt', language=a.lang, num_threads=cores)
c = so.VadModelConfig(); c.silero_vad.model = os.path.join(MODELS, 'silero_vad.onnx')
c.silero_vad.threshold = .35; c.silero_vad.min_silence_duration = .3
c.silero_vad.max_speech_duration = 15; c.sample_rate = 16000
wav = audio(a.video); vad = so.VoiceActivityDetector(c, buffer_size_in_seconds=max(60, len(wav) // 16000 + 10))
seg = []


def drain():
    while not vad.empty():
        seg.append((vad.front.start / 16000, (vad.front.start + len(vad.front.samples)) / 16000)); vad.pop()


for i in range(0, len(wav), 512):
    b = wav[i:i + 512]
    vad.accept_waveform(np.pad(b, (0, 512 - len(b)))); drain()
vad.flush(); drain()

al = Aligner(); out = []; last = 0; T = len(wav) / 16000
for k, (s, e) in enumerate(seg):
    s = max(0, s - .15, last); e = min(T, e + .15); last = e
    x = wav[int(s * 16000):int(e * 16000)]; x = x * (.7 / max(float(abs(x).max()), 1e-3))
    st = rec.create_stream()
    try: st.set_option('max_tokens_per_second', '25')
    except Exception: pass
    st.accept_waveform(16000, x); rec.decode_stream(st)
    ws = st.result.text.split()
    if not ws: continue
    t, sc = al.words(wav, s, e, ws)
    box, cur = [], []
    for i, w in enumerate(ws):
        gap = i and t[i][0] - t[i - 1][1] > .6
        if cur and (len(' '.join(cur + [w])) > a.max or gap or re.search(r'[.!?,;:…]$', cur[-1])):
            box.append(' '.join(cur)); cur = []
        cur.append(w)
    box.append(' '.join(cur))
    warn = '# DE VERIFICAT: textul nu se potriveste bine cu sunetul\n' if sc is not None and sc < -2.5 else ''
    out.append(f'{warn}[{s:.2f}-{e:.2f}]\n' + '\n'.join(box))
    print(f'{s:7.2f}-{e:7.2f}  {"" if sc is None else f"{sc:5.1f}"}  {" ".join(ws)}', flush=True)
open(a.o, 'w', encoding='utf-8').write(
    '# O linie = o caseta pe ecran. Corecteaza textul aici, apoi ruleaza render.py.\n'
    '# Scris altfel decat se aude: 60{șaizeci} ml{de mililitri}\n\n' + '\n\n'.join(out) + '\n')
print('scris', a.o, '-', len(out), 'fragmente')
