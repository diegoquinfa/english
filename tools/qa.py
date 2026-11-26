# -*- coding: utf-8 -*-
"""Control de calidad del contenido de las clases.

    python3 tools/qa.py                  # resumen global
    python3 tools/qa.py --level 01       # un nivel
    python3 tools/qa.py --errors         # solo problemas, clase por clase
    python3 tools/qa.py --batch 01-c01-b1
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTIONS = [
    "## 0. Diagnóstico",
    "## 1. La idea en 60 segundos",
    "## 2. Explicación",
    "## 3. Ejemplos",
    "## 4. Errores típicos",
    "## 5. Vocabulario",
    "## 6. Práctica guiada",
    "## 7. Autoevaluación",
    "## 8. Producción libre",
    "## 9. Preguntas para tu tutor",
    "## 10. Repaso espaciado",
    "## Fuentes",
]


def classes():
    with open(os.path.join(ROOT, "curriculum.json"), encoding="utf-8") as f:
        data = json.load(f)
    for level in data["levels"]:
        for course in level["courses"]:
            for c in course["classes"]:
                yield level, course, c


def check(path):
    try:
        text = open(path, encoding="utf-8").read()
    except FileNotFoundError:
        return ["sin archivo"], 0
    problems = []
    for s in SECTIONS:
        if s not in text:
            problems.append(f"falta: {s}")
    if "<details>" not in text:
        problems.append("sin <details> (respuestas visibles)")
    if text.count("<details>") < 2:
        problems.append("menos de 2 bloques de respuestas")
    if not re.search(r"/[^/\s]{1,20}/", text):
        problems.append("sin transcripción IPA")
    if "| Inglés |" not in text and "| Inglés" not in text:
        problems.append("sin tabla de vocabulario")
    if "README.md)" not in text:
        problems.append("sin navegación")
    if "Estado:** escrita" not in text and "Estado:** completada" not in text:
        problems.append("estado no actualizado")
    eng = len(re.findall(r"\b(the|to|of|and|is|are|you|I)\b", text))
    if eng < 40:
        problems.append("muy poco inglés en ejemplos")
    lines = len(text.splitlines())
    if lines < 90:
        problems.append(f"corta ({lines} líneas)")
    return problems, lines


def main():
    args = sys.argv[1:]
    level_filter = None
    batch_filter = None
    if "--level" in args:
        level_filter = args[args.index("--level") + 1]
    if "--batch" in args:
        batch_filter = args[args.index("--batch") + 1]
    only_errors = "--errors" in args

    todo = list(classes())
    if level_filter:
        todo = [t for t in todo if t[0]["dir"].startswith(level_filter)]

    if batch_filter:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        from batch import batches
        b = next(x for x in batches() if x["id"] == batch_filter)
        keys = {(b["course"]["dir"], c["slug"]) for c in b["classes"]}
        todo = [t for t in todo if (t[1]["dir"], t[2]["slug"]) in keys]

    total = ok = 0
    bad = []
    for level, course, c in todo:
        path = os.path.join(ROOT, level["dir"], course["dir"], c["slug"], "README.md")
        problems, lines = check(path)
        total += 1
        if problems:
            bad.append((level["dir"], course["dir"], c["slug"], problems, lines))
        else:
            ok += 1
            if only_errors:
                continue

    print(f"clases: {total} · completas: {ok} · con problemas: {len(bad)}")
    if only_errors:
        for lvl, crs, slug, problems, lines in bad:
            print(f"\n{lvl}/{crs}/{slug} ({lines} líneas)")
            for p in problems:
                print(f"  - {p}")
    else:
        from collections import Counter
        counter = Counter(p.split(" (")[0] for *_, problems, _ in bad for p in problems)
        for k, v in counter.most_common():
            print(f"  {v:4d}  {k}")


if __name__ == "__main__":
    main()
