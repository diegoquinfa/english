# -*- coding: utf-8 -*-
"""Genera lessons/index.html: el índice navegable de las 428 lecciones.

    python3 tools/build_lessons_index.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    with open(os.path.join(ROOT, "curriculum.json"), encoding="utf-8") as f:
        data = json.load(f)

    total = written = 0
    sections = []
    for level in data["levels"]:
        rows = []
        for course in level["courses"]:
            links = []
            for c in course["classes"]:
                total += 1
                base = os.path.join(ROOT, level["dir"], course["dir"], c["dir"])
                ok = os.path.exists(os.path.join(base, "lesson.html"))
                guide = os.path.join(base, "guide.md")
                has = os.path.exists(guide) and "## 2. Explicación" in open(
                    guide, encoding="utf-8").read()
                written += 1 if has else 0
                cls = "" if has else " pending"
                links.append(
                    f'<li class="lesson{cls}" data-title="{c["title"].lower()}">'
                    f'<a href="../{level["dir"]}/{course["dir"]}/{c["dir"]}/lesson.html">'
                    f'{c["title"]}</a></li>'
                )
            rows.append(
                f'<section class="course"><h3>{course["title"]}</h3>'
                f'<p class="goal">{course["goal"]}</p><ol>{"".join(links)}</ol></section>'
            )
        sections.append(
            f'<section class="level"><h2>{level["title"]}</h2>'
            f'<p class="goal">{level["goal"]}</p>{"".join(rows)}</section>'
        )

    html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lecciones · Guía de inglés</title>
<link rel="stylesheet" href="../assets/lesson.css">
<style>
  body {{ max-width: 52rem; }}
  .level {{ margin-top: 3rem; }}
  .course {{ margin: 1.6rem 0 2.4rem; }}
  .course h3 {{ margin-bottom: .2rem; }}
  .goal {{ color: var(--ink-soft); font-size: .92rem; margin: .2rem 0 1rem; }}
  .course ol {{ columns: 2; column-gap: 2.5rem; padding-left: 1.4rem; }}
  .course li {{ break-inside: avoid; margin-bottom: .45rem; font-size: .95rem; }}
  .course li.pending a {{ color: var(--ink-soft); }}
  #filtro {{ width: 100%; font: inherit; padding: .6em .8em; margin: 1.2rem 0;
             background: transparent; color: var(--ink);
             border: 1px solid var(--rule); border-radius: 6px; }}
  .count {{ color: var(--ink-soft); font-size: .9rem; }}
  @media (max-width: 640px) {{ .course ol {{ columns: 1; }} }}
</style>
</head>
<body>
<h1>Lecciones</h1>
<p class="count">{written} de {total} clases con contenido. Las pendientes aparecen en gris.</p>
<input id="filtro" type="search" placeholder="Filtrar por título…" aria-label="Filtrar lecciones">
{''.join(sections)}
<nav class="lesson-nav">
<a href="../README.md">← Guía</a>
<a href="../PLAN.md">Plan de estudio</a>
<a href="../reference/README.md">Referencia</a>
</nav>
<script>
  var input = document.getElementById('filtro');
  input.addEventListener('input', function () {{
    var q = input.value.trim().toLowerCase();
    document.querySelectorAll('.lesson').forEach(function (li) {{
      li.style.display = !q || li.dataset.title.indexOf(q) !== -1 ? '' : 'none';
    }});
    document.querySelectorAll('.course').forEach(function (s) {{
      var visible = s.querySelectorAll('.lesson:not([style*="none"])').length;
      s.style.display = visible ? '' : 'none';
    }});
  }});
</script>
</body>
</html>
"""
    out = os.path.join(ROOT, "lessons", "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"lessons/index.html: {written}/{total} con contenido")


if __name__ == "__main__":
    main()
