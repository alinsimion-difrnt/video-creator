"""Animație UI de 15 secunde. Scrie un CSV UTF-8 în ieșirea standard."""

import argparse
import csv
import sys
import unicodedata


def tasta(ch):
    baza = unicodedata.normalize("NFD", ch.lower())[0]
    for i, rand in enumerate(("qwertyuiop", "asdfghjkl", "zxcvbnm")):
        if baza in rand:
            return (0.50 + (rand.index(baza) - (len(rand) - 1) / 2) * 0.089, 0.705 + i * 0.066)
    if ch == " ":
        return (0.5, 0.907)
    raise ValueError("Tastatura exemplului acceptă litere latine și spații")


def smooth(x):
    v = min(1.0, max(0.0, x))
    return v * v * (3.0 - 2.0 * v)


def plan(text="mango", fps=30):
    text = unicodedata.normalize("NFC", text.strip())
    if not 1 <= len(text) <= 12 or not 24 <= fps <= 60 or int(fps) != fps:
        raise ValueError("Folosește 1–12 caractere și fps întreg între 24 și 60")  # noqa: RUF001

    def cadru(k):
        return round(k * fps / 30)

    faze = [
        (0, "play"),
        (15, "dispersie"),
        (51, "căutare"),
        (105, "rezultat"),
        (116, "player"),
        (192, "card"),
        (264, "confirmare"),
        (283, "favorite"),
        (310, "redare"),
        (339, "retragere"),
        (401, "simbol"),
        (425, "play"),
    ]
    taste = [(cadru(62 + 34 * i / max(1, len(text) - 1)), *tasta(c), "scrie") for i, c in enumerate(text)]
    repere = [(0, 0.5, 0.5, ""), (cadru(15), 0.5, 0.5, "deschide"), (cadru(51), 0.5, 0.18, "caută")]
    repere += taste
    repere += [
        (cadru(116), 0.5, 0.315, "selectează"),
        (cadru(168), 0.5, 0.76, ""),
        (cadru(192), 0.5, 0.41, "glisează"),
        (cadru(246), 0.81, 0.59, ""),
        (cadru(264), 0.81, 0.59, "salvează"),
        (cadru(283), 0.25, 0.84, "listă"),
        (cadru(310), 0.22, 0.31, "redă"),
        (cadru(339), 0.5, 0.5, "închide"),
        (cadru(450), 0.5, 0.5, ""),
    ]
    evenimente = {t: e for t, x, y, e in repere if e}
    j = 0
    for f in range(cadru(450)):
        while repere[j + 1][0] <= f:
            j += 1
        a, x, y, _ = repere[j]
        b, u, v, _ = repere[j + 1]
        k = smooth((f - a) / (b - a))

        def rampa(start, end, f=f):
            return smooth((f - cadru(start)) / (cadru(end) - cadru(start)))

        activ = cadru(51) <= f < cadru(116)
        count = sum(t <= f for t, *_ in taste)
        puls = max(max(0, 1 - abs(f - t) / max(1, cadru(3))) for t in evenimente)
        lentila = rampa(15, 22) * (1 - rampa(332, 339))
        stare = next(n for at, n in reversed(faze) if cadru(at) <= f)

        def rot(z):
            return round(z, 6)

        yield dict(
            cadru=f,
            secunde=rot(f / fps),
            stare=stare,
            eveniment=evenimente.get(f, ""),
            x=rot(x + (u - x) * k),
            y=rot(y + (v - y) * k),
            lentila=rot(lentila),
            apasare=rot(puls),
            raza=rot(lentila * 0.076 * (1 - 0.18 * puls)),
            cautare=text[:count] if activ else "",
            dispersie=rot(rampa(15, 48) * (1 - rampa(339, 401))),
            rand=rot(sum(rampa(t, t + 11) for t in (203, 223, 243))) if cadru(192) <= f < cadru(264) else 0,
            salvat=int(cadru(264) <= f < cadru(401)),
            redare=int(cadru(310) <= f < cadru(339)),
            simbol=rot(rampa(390, 404) * (1 - rampa(425, 445))),
            play=rot(1 - rampa(15, 29) + rampa(425, 445)),
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--text", default="mango")
    p.add_argument("--fps", type=int, default=30)
    args = p.parse_args()
    try:
        randuri = list(plan(args.text, args.fps))
    except ValueError as exc:
        p.error(str(exc))
    out = csv.DictWriter(sys.stdout, fieldnames=list(randuri[0]), lineterminator="\n")
    out.writeheader()
    out.writerows(randuri)
