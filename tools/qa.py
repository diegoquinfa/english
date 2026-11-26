# -*- coding: utf-8 -*-
"""Control de calidad del contenido de las clases (estructura de 5 archivos).

    python3 tools/qa.py                  # resumen global
    python3 tools/qa.py --level 01       # un nivel
    python3 tools/qa.py --errors         # problemas clase por clase
    python3 tools/qa.py --batch 01-c01-b1
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GUIDE_SECTIONS = ["## 1. La idea", "## 2. Explicación", "## 3. Ejemplos",
                  "## 4. Errores", "## 5. Vocabulario", "## Fuentes"]
PRACTICE_SECTIONS = ["## 0. Diagnóstico", "## 6. Práctica guiada",
                     "## 7. Autoevaluación", "## 8. Producción libre",
                     "## 9. Preguntas para tu tutor", "## 10. Repaso espaciado"]


def classes():
    with open(os.path.join(ROOT, "curriculum.json"), encoding="utf-8") as f:
        data = json.load(f)
    for level in data["levels"]:
        for course in level["courses"]:
            for c in course["classes"]:
                yield level, course, c


def read(path):
    try:
        return open(path, encoding="utf-8").read()
    except FileNotFoundError:
        return None


def check(base):
    problems = []
    readme = read(os.path.join(base, "README.md"))
    guide = read(os.path.join(base, "guide.md"))
    practice = read(os.path.join(base, "practice.md"))
    lesson = read(os.path.join(base, "lesson.html"))
    notes = read(os.path.join(base, "notes.md"))

    for name, text in [("README.md", readme), ("guide.md", guide),
                       ("practice.md", practice), ("lesson.html", lesson),
                       ("notes.md", notes)]:
        if text is None:
            problems.append(f"falta {name}")

    if readme:
        if "Estado:** escrita" not in readme and "Estado:** completada" not in readme:
            problems.append("README sin Estado: escrita")
        for f in ("lesson.html", "guide.md", "practice.md", "notes.md"):
            if f"]({f})" not in readme:
                problems.append(f"README no enlaza {f}")
        if "README.md)" not in readme:
            problems.append("README sin navegación")

    if guide:
        for s in GUIDE_SECTIONS:
            if s not in guide:
                problems.append(f"guide falta: {s}")
        rows = re.findall(r"^\|\s*[^|]+\|\s*/[^|]+/\s*\|", guide, re.M)
        if len(rows) < 10:
            problems.append(f"vocabulario con IPA insuficiente ({len(rows)})")
        if len(re.findall(r"^\d+\.\s", guide, re.M)) < 10:
            problems.append("menos de 10 ejemplos numerados")
        if guide.count("✗") < 5 or guide.count("✓") < 5:
            problems.append("menos de 5 pares ✗/✓")

    if practice:
        for s in PRACTICE_SECTIONS:
            if s not in practice:
                problems.append(f"practice falta: {s}")
        if practice.count("<details>") < 2:
            problems.append("practice con menos de 2 bloques de respuestas")
        qs = re.findall(r"^\d+\.\s+.*a\).*b\).*c\).*d\)", practice, re.M)
        if len(qs) < 8:
            problems.append(f"autoevaluación incompleta ({len(qs)}/8)")

    if lesson:
        for needle in ('lang="es"', "assets/lesson.css", "assets/quiz.js",
                       'class="quiz"', "data-correct", "lesson-nav"):
            if needle not in lesson:
                problems.append(f"lesson.html sin {needle}")
        quizzes = lesson.count('class="quiz"')
        correct = lesson.count("data-correct")
        if quizzes < 8:
            problems.append(f"lesson.html con {quizzes}/8 quizzes")
        if correct != quizzes:
            problems.append(f"lesson.html: {correct} data-correct para {quizzes} quizzes")

    return problems, len(guide.splitlines()) if guide else 0


def main():
    args = sys.argv[1:]
    level_filter = args[args.index("--level") + 1] if "--level" in args else None
    batch_filter = args[args.index("--batch") + 1] if "--batch" in args else None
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
        base = os.path.join(ROOT, level["dir"], course["dir"], c["dir"])
        problems, lines = check(base)
        total += 1
        if problems:
            bad.append((level["dir"], course["dir"], c["dir"], problems, lines))
        else:
            ok += 1

    print(f"clases: {total} · completas: {ok} · con problemas: {len(bad)}")
    if only_errors:
        for lvl, crs, slug, problems, lines in bad:
            print(f"\n{lvl}/{crs}/{slug} (guía {lines} líneas)")
            for p in problems:
                print(f"  - {p}")
    elif bad:
        from collections import Counter
        counter = Counter(p.split(" (")[0] for *_, problems, _ in bad for p in problems)
        for k, v in counter.most_common():
            print(f"  {v:4d}  {k}")


if __name__ == "__main__":
    main()
