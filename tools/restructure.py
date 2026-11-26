# -*- coding: utf-8 -*-
"""Migra el temario a la estructura de teach por clase.

- Renombra cada carpeta de clase a `NN-slug`.
- Si el README es monolítico (tiene `## 2. Explicación`), lo reparte en:
    README.md    índice y ruta de estudio
    guide.md     conocimiento comprimido (secciones 1–5 + fuentes)
    practice.md  diagnóstico + práctica + autoevaluación + producción + repaso
    lesson.html  lección interactiva con quiz
    notes.md     apuntes del estudiante
- Crea los esqueletos que falten sin pisar contenido existente.

Uso: python3 tools/restructure.py
"""
import html
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from curriculum import LEVELS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEC = re.compile(r"^## (.+?)\s*$", re.M)


def pairs():
    for level in LEVELS:
        for course in level["courses"]:
            total = len(course["classes"])
            for i, (slug, title, focus) in enumerate(course["classes"], 1):
                base = os.path.join(ROOT, level["dir"], course["dir"])
                yield (level, course, i, total, slug, title, focus,
                       os.path.join(base, slug), os.path.join(base, f"{i:02d}-{slug}"))


def git_mv(src, dst):
    try:
        subprocess.run(["git", "mv", src, dst], cwd=ROOT, check=True,
                       capture_output=True)
    except Exception:
        os.rename(src, dst)


def rename_all():
    renamed = 0
    for _, _, _, _, _, _, _, old, new in pairs():
        if not os.path.isdir(old):
            continue
        if os.path.isdir(new):
            for name in os.listdir(old):
                src, dst = os.path.join(old, name), os.path.join(new, name)
                if not os.path.exists(dst):
                    os.rename(src, dst)
            os.rmdir(old)
        else:
            git_mv(old, new)
        renamed += 1
    return renamed


def strip_nav(body):
    lines = body.split("\n")
    for i, line in enumerate(lines):
        if line.strip() == "---":
            return "\n".join(lines[:i]).rstrip(), "\n".join(lines[i:]).strip()
    return body.rstrip(), ""


def parse(text):
    matches = list(SEC.finditer(text))
    if not matches:
        return text, []
    header = text[:matches[0].start()]
    sections = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        sections.append((m.group(1), text[m.end():end].strip("\n")))
    return header, sections


def pick(sections, prefixes):
    out = []
    for name, body in sections:
        for p in prefixes:
            if name.startswith(p):
                out.append((name, body))
                break
    return out


def join(header, sections):
    parts = [header.rstrip(), ""]
    for name, body in sections:
        parts.append(f"## {name}")
        parts.append("")
        parts.append(body.strip())
        parts.append("")
    return "\n".join(parts).rstrip() + "\n"


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


def table_html(rows):
    def cells(row):
        row = row.strip()
        if row.startswith("|"):
            row = row[1:]
        if row.endswith("|"):
            row = row[:-1]
        return [c.strip() for c in row.split("|")]

    head = cells(rows[0])
    body = rows[2:] if len(rows) > 1 and re.match(r"^[\s|:-]+$", rows[1]) else rows[1:]
    out = ["<table>", "<thead><tr>"]
    out += [f"<th>{inline(c)}</th>" for c in head]
    out.append("</tr></thead><tbody>")
    for r in body:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells(r)) + "</tr>")
    out.append("</tbody></table>")
    return "\n".join(out)


def md_to_html(md):
    lines = md.split("\n")
    out, para, i = [], [], 0

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(x.strip() for x in para)) + "</p>")
            para.clear()

    while i < len(lines):
        s = lines[i].rstrip()
        if not s.strip():
            flush()
            i += 1
            continue
        if s.lstrip().startswith("<details"):
            flush()
            while i < len(lines) and "</details>" not in lines[i]:
                i += 1
            i += 1
            continue
        m = re.match(r"^(#{3,6})\s+(.*)$", s)
        if m:
            flush()
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            i += 1
            continue
        if s.lstrip().startswith("|"):
            flush()
            block = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            out.append(table_html(block))
            continue
        if re.match(r"^[-*]\s+", s.strip()):
            flush()
            items = []
            while i < len(lines) and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].strip()))
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"^\d+\.\s+", s.strip()):
            flush()
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ol>")
            continue
        if s.strip().startswith(">"):
            flush()
            q = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q.append(lines[i].strip()[1:].strip())
                i += 1
            out.append("<blockquote><p>" + inline(" ".join(q)) + "</p></blockquote>")
            continue
        if s.strip() == "---":
            flush()
            out.append("<hr>")
            i += 1
            continue
        para.append(s)
        i += 1
    flush()
    return "\n".join(out)


def parse_quiz(body):
    main = body.split("<details>")[0]
    ans = ""
    if "<details>" in body:
        ans = body.split("<details>", 1)[1]
        ans = ans.split("</summary>", 1)[-1].split("</details>")[0]

    questions = []
    for block in re.split(r"\n(?=\d+\.\s)", main.strip()):
        m = re.match(r"(\d+)\.\s+(.*)", block.strip(), re.S)
        if not m:
            continue
        num, text = int(m.group(1)), m.group(2).replace("\n", " ").strip()
        if "—" in text:
            qtext, optpart = text.split("—", 1)
        else:
            qtext, optpart = text, ""
        opts = [(o.group(1), o.group(2).strip()) for o in
                re.finditer(r"([a-d])\)\s*([^·]+?)(?=\s*·\s*[a-d]\)|$)", optpart)]
        if len(opts) != 4:
            opts = [(o.group(1), o.group(2).strip()) for o in
                    re.finditer(r"(?:^|\n)\s*[-*]?\s*([a-d])\)\s*(.+)", block)]
        questions.append({"num": num, "q": qtext.strip(), "opts": opts})

    answers = {}
    for a in re.finditer(r"(?:^|\n)\s*(\d+)\.\s*([a-d])\)\s*(.*)", ans):
        answers[int(a.group(1))] = (a.group(2), a.group(3).strip())
    return questions, answers


def quiz_html(questions, answers):
    out = ['<p class="meta"><span class="badge">8 preguntas</span> '
           '<span data-score>0 / 0 correctas</span></p>']
    for q in questions:
        if len(q["opts"]) != 4:
            out.append(f'<div class="quiz"><p class="q">{q["num"]}. {inline(q["q"])}</p>'
                       '<div class="opts"><p>Opciones en la guía.</p></div></div>')
            continue
        letter, text = answers.get(q["num"], ("", ""))
        expl = text.split("—", 1)[1].strip() if "—" in text else text
        out.append(f'<div class="quiz" data-quiz data-explain="{html.escape(expl, quote=True)}">')
        out.append(f'<p class="q">{q["num"]}. {inline(q["q"])}</p>')
        out.append('<div class="opts">')
        for letter_opt, option in q["opts"]:
            correct = " data-correct" if letter_opt == letter else ""
            out.append(f'<button data-opt="{letter_opt}"{correct}>{inline(option)}</button>')
        out.append("</div></div>")
    if answers:
        out.append("<details><summary>Respuestas y por qué</summary><ol>")
        for num in sorted(answers):
            letter, text = answers[num]
            out.append(f"<li>{letter}) {inline(text)}</li>")
        out.append("</ol></details>")
    return "\n".join(out)


def primary_source(sections):
    for name, body in sections:
        if name.startswith("Fuentes"):
            m = re.search(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)
            if m:
                return m.group(1), m.group(2)
    return None, None


def meta(header):
    level = re.search(r"\*\*Nivel:\*\*\s*(.+)", header)
    course = re.search(r"\*\*Curso:\*\*\s*(.+)", header)
    idx = re.search(r"\*\*Clase:\*\*\s*(\d+)\s*de\s*(\d+)", header)
    goal = re.search(r">\s*\*\*Al terminar esta clase deberías poder:\*\*\s*(.+)", header)
    return {
        "level": level.group(1).strip() if level else "",
        "course": course.group(1).strip() if course else "",
        "idx": idx.group(1) if idx else "",
        "total": idx.group(2) if idx else "",
        "goal": goal.group(1).strip() if goal else "",
    }


README = """# {title}

- **Nivel:** {level}
- **Curso:** {course}
- **Clase:** {idx} de {total}
- **Estado:** escrita

> **Al terminar esta clase deberías poder:** {goal}

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
|---|---|
| [lesson.html](lesson.html) | La lección: explicación visual y quiz con corrección inmediata. |
| [guide.md](guide.md) | Referencia comprimida: reglas, ejemplos y vocabulario. |
| [practice.md](practice.md) | Diagnóstico, ejercicios, autoevaluación y producción libre. |
| [notes.md](notes.md) | Tus apuntes, dudas y errores de esta clase. |

## Cómo estudiarla (35 min)

1. Abre `lesson.html` y haz el quiz del final **antes** de leer la guía.
2. Lee `guide.md` y subraya lo que te sorprenda.
3. Haz `practice.md` completo y corrige con las respuestas.
4. Anota en `notes.md` los errores y las dudas para tu tutor IA.

## Progreso

- [ ] Hice el quiz sin mirar.
- [ ] Leí la guía y entendí las reglas.
- [ ] Completé la práctica y la autoevaluación.
- [ ] Escribí mi producción libre.
- [ ] Anoté mis errores en `notes.md`.

## Navegación

{nav}
"""

NOTES = """# Mis notas — {title}

## Fecha de estudio

## Lo que ya sabía

## Dudas para mi tutor

## Errores que cometí

| Escribí | Correcto | Regla |
|---|---|---|
|  |  |  |

## Frases propias

## Repaso

| Fecha | Qué repasé | Resultado |
|---|---|---|
|  |  |  |
"""


def split_class(level, course, i, total, slug, title, focus, new):
    readme = os.path.join(new, "README.md")
    if not os.path.exists(readme):
        return False
    text = open(readme, encoding="utf-8").read()
    if "## 2. Explicación" not in text:
        return False

    header, sections = parse(text)
    m = meta(header)
    if not m["goal"]:
        m["goal"] = focus + "."

    nav_line = ""
    for name, body in sections:
        if name.startswith("Fuentes"):
            _, nav_line = strip_nav(body)

    guide_body = []
    for name, body in pick(sections, ["1.", "2.", "3.", "4.", "5.", "Fuentes"]):
        body, _ = strip_nav(body)
        guide_body.append((name, body))
    practice_body = []
    for name, body in pick(sections, ["0.", "6.", "7.", "8.", "9.", "10."]):
        body, _ = strip_nav(body)
        practice_body.append((name, body))

    guide_header = "# {} · guía\n\n".format(title) + \
        "\n".join(l for l in header.strip().split("\n")[1:] if l.strip()) + \
        "\n\n> Referencia comprimida de la clase. Para estudiar, abre " \
        "[lesson.html](lesson.html); para practicar, [practice.md](practice.md).\n"
    practice_header = "# {} · práctica\n\n".format(title) + \
        "\n".join(l for l in header.strip().split("\n")[1:] if l.strip()) + \
        "\n\n> Ejercicios y autoevaluación. La explicación está en " \
        "[guide.md](guide.md) y la lección en [lesson.html](lesson.html).\n"

    open(os.path.join(new, "guide.md"), "w", encoding="utf-8").write(
        join(guide_header, guide_body))
    open(os.path.join(new, "practice.md"), "w", encoding="utf-8").write(
        join(practice_header, practice_body))

    # README índice
    open(readme, "w", encoding="utf-8").write(README.format(
        title=title, level=m["level"], course=m["course"], idx=m["idx"],
        total=m["total"], goal=m["goal"],
        nav=nav_line or "[Índice del curso](../README.md)",
    ))

    # notes.md (no pisar si ya existe)
    notes = os.path.join(new, "notes.md")
    if not os.path.exists(notes):
        open(notes, "w", encoding="utf-8").write(NOTES.format(title=title))

    # lesson.html
    body = {name: body for name, body in sections}
    parts = [
        "<!doctype html>",
        '<html lang="es">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{html.escape(title)}</title>",
        '<link rel="stylesheet" href="../../../assets/lesson.css">',
        "</head>",
        "<body>",
        f"<h1>{html.escape(title)}</h1>",
        f'<p class="meta"><span class="badge">{html.escape(m["level"])}</span> '
        f'<span class="badge">{html.escape(m["course"])}</span> '
        f'<span class="badge">Clase {m["idx"]} de {m["total"]}</span></p>',
        f'<div class="goal"><p><strong>Objetivo:</strong> {inline(m["goal"])}</p></div>',
    ]
    if "1. La idea en 60 segundos" in body:
        parts.append(md_to_html(body["1. La idea en 60 segundos"]).replace("<p>", '<p class="lead">', 1))
    for name, label in [
        ("2. Explicación", "La explicación"),
        ("3. Ejemplos", "Ejemplos"),
        ("5. Vocabulario y expresiones", "Vocabulario"),
    ]:
        key = next((k for k in body if k.startswith(name.split(".")[0] + ".")), None)
        if key:
            parts.append(f"<h2>{label}</h2>")
            parts.append(md_to_html(body[key]))

    quiz_key = next((k for k in body if k.startswith("7.")), None)
    if quiz_key:
        questions, answers = parse_quiz(body[quiz_key])
        if questions:
            parts.append("<h2>Autoevaluación</h2>")
            parts.append(quiz_html(questions, answers))

    title_src, url = primary_source(sections)
    if url:
        parts.append("<h2>Fuente principal</h2>")
        parts.append(f'<p>Para profundizar: <a href="{url}">{html.escape(title_src)}</a>.</p>')

    parts += [
        '<div class="ok"><p><strong>¿Algo no cuadra?</strong> Copia la frase que te '
        "confunde y pídele a tu tutor IA que te explique la regla y te ponga dos "
        "ejemplos nuevos. Las preguntas listas están en "
        '<a href="practice.md">practice.md</a>.</p></div>',
        '<nav class="lesson-nav">',
        '<a href="README.md">← Índice de la clase</a>',
        '<a href="guide.md">Guía</a>',
        '<a href="practice.md">Práctica</a>',
        "</nav>",
        '<script src="../../../assets/quiz.js"></script>',
        "</body>",
        "</html>",
    ]
    open(os.path.join(new, "lesson.html"), "w", encoding="utf-8").write("\n".join(parts))
    return True


def main():
    print("renombradas:", rename_all())
    split = 0
    for level, course, i, total, slug, title, focus, old, new in pairs():
        if split_class(level, course, i, total, slug, title, focus, new):
            split += 1
    print("repartidas:", split)


if __name__ == "__main__":
    main()
