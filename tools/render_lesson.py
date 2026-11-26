# -*- coding: utf-8 -*-
"""Genera lesson.html a partir de guide.md y practice.md.

    python3 tools/render_lesson.py <ruta-de-la-clase>
    python3 tools/render_lesson.py --level 01 --pending
    python3 tools/render_lesson.py --all

La lección es corta por construcción: incluye como máximo ~520 palabras de
explicación, 5 ejemplos, 8 palabras de vocabulario y los 8 quizzes. El resto se
queda en guide.md (referencia) y practice.md (drills).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mdlite  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPL_WORDS = 520
EXAMPLES = 5
VOCAB = 8


def meta(header):
    def grab(pattern):
        m = re.search(pattern, header)
        return m.group(1).strip() if m else ""
    idx = re.search(r"\*\*Clase:\*\*\s*(\d+)\s*de\s*(\d+)", header)
    return {
        "level": grab(r"\*\*Nivel:\*\*\s*(.+)"),
        "course": grab(r"\*\*Curso:\*\*\s*(.+)"),
        "idx": idx.group(1) if idx else "",
        "total": idx.group(2) if idx else "",
        "goal": grab(r">\s*\*\*Al terminar esta clase deberías poder:\*\*\s*(.+)"),
    }


def first_examples(body, how_many):
    items = re.findall(r"^\d+\.\s+(.*)$", body, re.M)
    if not items:
        return ""
    picked = "\n".join(f"{i}. {t}" for i, t in enumerate(items[:how_many], 1))
    more = "" if len(items) <= how_many else \
        f"\n\n<p><small>Los {len(items) - how_many} ejemplos restantes están en la guía.</small></p>"
    return mdlite.md_to_html(picked) + more


def vocab_table(body, how_many):
    rows = [l for l in body.split("\n") if l.strip().startswith("|")]
    if len(rows) < 3:
        return ""
    chosen = rows[:2 + how_many]
    html_table = mdlite.table_html([r.strip() for r in chosen])
    extra = len(rows) - 2 - how_many
    if extra > 0:
        html_table += f'\n<p><small>{extra} palabras más en la guía.</small></p>'
    return html_table


def primary_source(sections):
    for name, body in sections:
        if name.startswith("Fuentes"):
            m = re.search(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)
            if m:
                return m.group(1), m.group(2)
    return None, None


def render(class_dir):
    guide_path = os.path.join(class_dir, "guide.md")
    practice_path = os.path.join(class_dir, "practice.md")
    if not os.path.exists(guide_path) or not os.path.exists(practice_path):
        return False
    guide = open(guide_path, encoding="utf-8").read()
    practice = open(practice_path, encoding="utf-8").read()
    if "## 2. Explicación" not in guide or "## 7. Autoevaluación" not in practice:
        return False

    header, sections = mdlite.parse(guide)
    m = meta(header)
    idea = mdlite.by_prefix(sections, "1.")
    expl = mdlite.by_prefix(sections, "2.")
    examples = mdlite.by_prefix(sections, "3.")
    vocab = mdlite.by_prefix(sections, "5.")
    _, pract_sections = mdlite.parse(practice)
    quiz_body = mdlite.by_prefix(pract_sections, "7.")

    expl_short, cut = mdlite.trim_words(expl, EXPL_WORDS)
    questions, answers = mdlite.parse_quiz(quiz_body)

    title = re.search(r"^#\s+(.+)$", header, re.M)
    title_text = title.group(1).strip() if title else ""
    title_text = re.sub(r"\s*·\s*guía\s*$", "", title_text)

    parts = [
        "<!doctype html>",
        '<html lang="es">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{mdlite.inline(title_text)}</title>",
        '<link rel="stylesheet" href="../../../assets/lesson.css">',
        "</head>",
        "<body>",
    ]
    parts.append(f"<h1>{mdlite.inline(title_text)}</h1>")
    parts.append(f'<p class="meta"><span class="badge">{m["level"]}</span> '
                 f'<span class="badge">{m["course"]}</span> '
                 f'<span class="badge">Clase {m["idx"]} de {m["total"]}</span></p>')
    if m["goal"]:
        parts.append(f'<div class="goal"><p><strong>Objetivo:</strong> '
                     f'{mdlite.inline(m["goal"])}</p></div>')
    if idea:
        parts.append(mdlite.md_to_html(idea).replace("<p>", '<p class="lead">', 1))
    if expl_short:
        parts.append("<h2>La explicación</h2>")
        parts.append(mdlite.md_to_html(expl_short))
        if cut:
            parts.append('<p><small>La explicación completa está en '
                         '<a href="guide.md">guide.md</a>.</small></p>')
    if examples:
        parts.append("<h2>Ejemplos</h2>")
        parts.append(first_examples(examples, EXAMPLES))
    if vocab:
        parts.append("<h2>Vocabulario</h2>")
        parts.append(vocab_table(vocab, VOCAB))
    if questions:
        parts.append(mdlite.quiz_html(questions, answers))
    else:
        parts.append('<h2>Autoevaluación</h2><p>Disponible en '
                     '<a href="practice.md">practice.md</a>.</p>')

    src, url = primary_source(sections)
    if url:
        parts.append("<h2>Fuente principal</h2>")
        parts.append(f'<p>Para profundizar: <a href="{url}">'
                     f'{mdlite.inline(src)}</a>.</p>')

    parts += [
        '<div class="ok"><p><strong>¿Algo no cuadra?</strong> Copia la frase que te '
        "confunde y pídele a tu tutor IA que te explique la regla y te ponga dos "
        'ejemplos nuevos. Las preguntas listas están en <a href="practice.md">'
        "practice.md</a>.</p></div>",
        '<nav class="lesson-nav">',
        '<a href="README.md">← Índice de la clase</a>',
        '<a href="guide.md">Guía</a>',
        '<a href="practice.md">Práctica</a>',
        "</nav>",
        '<script src="../../../assets/quiz.js"></script>',
        "</body>",
        "</html>",
    ]
    with open(os.path.join(class_dir, "lesson.html"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    return True


def all_class_dirs():
    import json
    with open(os.path.join(ROOT, "curriculum.json"), encoding="utf-8") as f:
        data = json.load(f)
    for level in data["levels"]:
        for course in level["courses"]:
            for c in course["classes"]:
                yield os.path.join(ROOT, level["dir"], course["dir"], c["dir"])


def pending(class_dir):
    guide = os.path.join(class_dir, "guide.md")
    if not os.path.exists(guide):
        return False
    return "## 2. Explicación" in open(guide, encoding="utf-8").read()


def main():
    args = sys.argv[1:]
    if "--all" in args or "--pending" in args:
        only_pending = "--pending" in args
        n = 0
        for d in all_class_dirs():
            if only_pending and not pending(d):
                continue
            if render(d):
                n += 1
        print(f"lecciones generadas: {n}")
        return
    if not args:
        print(__doc__)
        return
    target = os.path.abspath(args[-1])
    print("generada" if render(target) else "no se pudo generar (faltan secciones)")


if __name__ == "__main__":
    main()
