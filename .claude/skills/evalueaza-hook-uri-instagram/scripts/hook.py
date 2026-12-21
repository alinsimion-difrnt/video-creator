"""Scor comparativ în română. Utilizează numai biblioteca standard."""

import argparse
import json
import re
import unicodedata


def words(s):
    s = unicodedata.normalize("NFD", s.casefold())
    return re.findall(r"[a-z0-9]+", "".join(c for c in s if not unicodedata.combining(c)))


def score(s, details, stakes, audience):
    w = words(s)
    n = len(w)
    marks = [i for i, t in enumerate(w) if t in details or t.isdigit()]
    aims = [i for i, t in enumerate(w) if t in stakes]
    first = min(marks + aims + [100])
    parts = dict(
        lungime=20 if 3 <= n <= 9 else 12 if 1 <= n <= 12 else 5 if n <= 15 else 0,
        detaliu=20 if marks else 0,
        miza=20 if aims else 0,
        pozitie=20 if first < 3 else 10 if first < 6 else 0,
        public=20 if audience.intersection(w) else 10 if "?" in s else 0,
    )
    if not w or set(w) <= set(
        words("hei salut salutare buna lume tuturor prieteni hey guys in acest video astazi va arat")
    ):
        parts = dict.fromkeys(parts, 0)
    return dict(text=s, cuvinte=n, criterii=parts, scor=sum(parts.values()))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--detalii", default="")
    p.add_argument(
        "--miza",
        default="alegi pastrăm pastrezi pierzi castigi eviti schimbi preferi salvezi "
        "economisesti gresesti repari",
    )
    p.add_argument(
        "--public", default="tu te iti ti ta tau tale voi alegeti alegi vezi ai preferi pastrezi cauti vrei"
    )
    p.add_argument("replici", nargs="+")
    a = p.parse_args()
    args = [set(words(x)) for x in (a.detalii, a.miza, a.public)]
    print(
        json.dumps(
            sorted((score(s, *args) for s in a.replici), key=lambda x: -x["scor"]),
            ensure_ascii=False,
            indent=2,
        )
    )
