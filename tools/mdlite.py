# -*- coding: utf-8 -*-
"""Utilidades mínimas de Markdown y quiz compartidas por las herramientas."""
import html
import re


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", s)

    def bold(m):
        inner = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", m.group(1))
        return "<strong>" + inner + "</strong>"

    s = re.sub(r"\*\*(.+?)\*\*", bold, s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


def _cells(row):
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|"):
        row = row[:-1]
    return [c.strip() for c in row.split("|")]


def table_html(rows):
    head = _cells(rows[0])
    body = rows[2:] if len(rows) > 1 and re.match(r"^[\s|:-]+$", rows[1]) else rows[1:]
    out = ["<table>", "<thead><tr>"]
    out += [f"<th>{inline(c)}</th>" for c in head]
    out.append("</tr></thead><tbody>")
    for r in body:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in _cells(r)) + "</tr>")
    out.append("</tbody></table>")
    return "\n".join(out)


def md_to_html(md):
    """Convierte el subconjunto de Markdown que usan las clases."""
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


SEC = re.compile(r"^## (.+?)\s*$", re.M)
SUB = re.compile(r"^### (.+?)\s*$", re.M)


def parse(text):
    """Devuelve (header, [(titulo, cuerpo)]) por secciones de nivel 2."""
    matches = list(SEC.finditer(text))
    if not matches:
        return text, []
    header = text[:matches[0].start()]
    sections = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        sections.append((m.group(1), text[m.end():end].strip("\n")))
    return header, sections


def by_prefix(sections, prefix):
    return next((body for name, body in sections if name.startswith(prefix)), "")


def strip_nav(body):
    lines = body.split("\n")
    for i, line in enumerate(lines):
        if line.strip() == "---":
            return "\n".join(lines[:i]).rstrip(), "\n".join(lines[i:]).strip()
    return body.rstrip(), ""


def trim_words(text, limit):
    """Recorta un bloque Markdown en el último párrafo que quepa en `limit` palabras."""
    if words(text) <= limit:
        return text, False
    blocks = re.split(r"\n(?=### |\||[-*]\s|\d+\.\s)", text)
    out, count = [], 0
    for b in blocks:
        w = words(b)
        if count + w > limit and out:
            return "\n".join(out).rstrip(), True
        out.append(b)
        count += w
    return "\n".join(out).rstrip(), True


def words(text):
    return len(re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9'’/-]+", html.unescape(text)))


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
        num, text = int(m.group(1)), re.sub(r"\s+", " ", m.group(2)).strip()
        # cortar en el marcador de la primera opción, no en cualquier raya
        marker = re.search(r"\s*—\s*a\)", text)
        if marker:
            qtext = text[:marker.start()]
            optpart = "a)" + text[marker.end():]
        elif "—" in text:
            qtext, optpart = text.rsplit("—", 1)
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


def quiz_html(questions, answers, title="Autoevaluación"):
    out = [f"<h2>{title}</h2>",
           '<p class="meta"><span class="badge">8 preguntas</span> '
           '<span data-score>0 / 0 correctas</span></p>']
    for q in questions:
        if len(q["opts"]) != 4:
            out.append(f'<div class="quiz"><p class="q">{q["num"]}. {inline(q["q"])}</p>'
                       '<div class="opts"><p>Opciones en la práctica.</p></div></div>')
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
