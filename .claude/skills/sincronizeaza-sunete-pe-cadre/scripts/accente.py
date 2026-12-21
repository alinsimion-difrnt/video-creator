#!/usr/bin/env python3
"""Generează o pistă stereo de efecte originale, pornind de la cadre indexate de la zero."""

import argparse
import array
import csv
import math
import random
import sys
import wave
from fractions import Fraction
from pathlib import Path

SR = 48000
T = math.tau
DUR = dict(tap=0.061, pop=0.155, chime=0.60, swish=0.41, flip=0.22, impact=0.32)


def synth(kind, pitch, seed):
    rng = random.Random(seed)
    n = round(DUR[kind] * SR / pitch)
    low = 0.0
    prev = 0.0
    out = []
    for i in range(n):
        x = i / n
        t = i * pitch / SR
        z = rng.uniform(-1.0, 1.0)
        low += (0.055 + 0.35 * math.sin(math.pi * x) ** 4) * (z - low)
        band = low - prev
        prev += 0.037 * band
        if kind == "tap":
            v = (0.66 * math.sin(T * 1850 * t) + 0.4 * z) * math.exp(-115 * t)
        elif kind == "pop":
            phase = T * (295 * t + 710 * (1 - math.exp(-45 * t)) / 45)
            v = (math.sin(phase) + 0.15 * math.sin(2 * phase)) * math.exp(-32 * t)
        elif kind == "chime":
            v = (
                math.sin(T * 880 * t) + 0.48 * math.sin(T * 1320 * t) + 0.20 * math.sin(T * 1765 * t)
            ) * math.exp(-8.5 * t)
        elif kind == "swish":
            v = (band + 0.28 * low) * math.sin(math.pi * x) ** 3
        elif kind == "flip":
            v = (band + 0.24 * z) * (math.exp(-44 * t) + 0.64 * math.exp(-48 * abs(t - 0.078)))
        else:
            phase = T * (68 * t + 130 * (1 - math.exp(-46 * t)) / 46)
            v = math.sin(phase) * math.exp(-17 * t) + z * 0.26 * math.exp(-130 * t)
        attack = 0.003 if kind in ("chime", "impact") else 0.00065
        v *= min(1.0, i / (SR * attack)) * min(1.0, (n - 1 - i) / (SR * 0.012))
        out.append(v)
    peak = max(map(abs, out)) or 1.0
    return [v / peak for v in out]


def render(path, output, fps, frames):
    if not (1 <= fps <= 240 and frames > 0):
        raise ValueError("Durată sau fps în afara domeniului.")

    def sample(f):
        return round(f * SR / fps)

    length = sample(frames)
    mix = array.array("f", [0.0]) * (length * 2)
    count = 0
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f)
        if rows.fieldnames != ["frame", "effect", "db", "pitch", "pan"]:
            raise ValueError("Antetul cerut este frame,effect,db,pitch,pan")
        for idx, r in enumerate(rows, 2):
            try:
                frame, kind = int(r["frame"]), r["effect"].strip()
                db, pitch, pan = map(float, (r["db"], r["pitch"], r["pan"]))
                if None in r or kind not in DUR or not 0 <= frame < frames:
                    raise ValueError
                if not (-80 <= db <= 0 and 0.5 <= pitch <= 2 and -1 <= pan <= 1):
                    raise ValueError
            except (TypeError, AttributeError, ValueError) as err:
                raise ValueError(f"Eveniment invalid la rândul {idx}") from err
            a = synth(kind, pitch, idx * 739 + frame)
            start = sample(frame) - (len(a) // 2 if kind == "swish" else 0)
            end = start + len(a)
            if start < 0 or end > length:
                print(
                    f"Atenție la rândul {idx}. Sunetul depășește limita pistei și se scurtează.",
                    file=sys.stderr,
                )
            angle = (pan + 1) * math.pi / 4
            gain = 10 ** (db / 20)
            left, right = gain * math.cos(angle), gain * math.sin(angle)
            for s in range(max(start, 0), min(end, length)):
                v = a[s - start]
                if start < 0:
                    v *= min(1.0, s / (SR * 0.005))
                if end > length:
                    v *= min(1.0, (length - 1 - s) / (SR * 0.010))
                mix[2 * s] += v * left
                mix[2 * s + 1] += v * right
            count += 1
            print(f"{kind:7s}  cadru {frame}  reper {sample(frame)}  început {max(0, start)}")
    if not count:
        raise ValueError("Lista nu conține efecte.")
    peak = max(map(abs, mix)) or 1.0
    scale = min(1.0, 0.89 / peak)
    with output.open("xb") as f, wave.open(f, "wb") as w:
        w.setparams((2, 2, SR, length, "NONE", "not compressed"))
        for offset in range(0, len(mix), SR * 2):
            chunk = array.array("h", (round(v * 32767 * scale) for v in mix[offset : offset + SR * 2]))
            if sys.byteorder != "little":
                chunk.byteswap()
            w.writeframesraw(chunk.tobytes())
    print(f"{count} evenimente, {length} eșantioane pe canal, factor de nivel {scale:.4f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("wav", type=Path)
    parser.add_argument("--fps", type=Fraction, required=True)
    parser.add_argument("--frames", type=int, required=True)
    args = parser.parse_args()
    try:
        render(args.csv, args.wav, args.fps, args.frames)
    except (OSError, ValueError, csv.Error) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
