"""Semnale editoriale pentru copy în română. Nu modifică textul."""

import json
import re
import sys
import unicodedata

RULES = [
    (
        r"\b(intr-o lume (?:in care|a)|in era (?:digitala|moderna)|astazi mai mult ca oricand)\b",
        "Intră direct în situația clientului.",
    ),
    (
        r"\b(experient[aă] (?:culinara )?(?:de neuitat|unica)|la (?:un alt|urmatorul) nivel|"
        r"revolutionar[aei]?|de neegalat|solutia perfecta|premium de exceptie)\b",
        "Înlocuiește lauda cu o dovadă sau un detaliu.",
    ),
    (
        r"\b(?:nu (?:e|este|inseamna) (?:doar )?[^.!?\n]{1,70}[, ]+ci (?:si )?|mai mult decat (?:un|o) )",
        "Verifică dacă opoziția are sens și scurtează.",
    ),
    (
        r"\b(garantat[aei]?|ultimele (?:bucati|locuri)|cel mai (?:bun|rapid)|numarul (?:1|unu)|100%)"
        + r"(?!\w)",
        "Cere dovada sau scoate promisiunea.",
    ),
    (r"!{2,}", "Un singur semn poate fi suficient."),
]


def inspect(s):
    out = []
    for line_no, line in enumerate(unicodedata.normalize("NFC", s).splitlines(), 1):
        flat = "".join(
            next((x for x in unicodedata.normalize("NFD", ch.lower()) if not unicodedata.combining(x)), " ")
            for ch in line
        )
        for pattern, hint in RULES:
            for m in re.finditer(pattern, flat):
                out.append(dict(rand=line_no, text=line[m.start() : m.end()].strip(), sugestie=hint))
    return out


if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read()
    print(json.dumps(inspect(text), indent=2, ensure_ascii=False))
