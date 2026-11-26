# -*- coding: utf-8 -*-
"""Genera indices y esqueletos del temario a partir de tools/curriculum.py.

    python3 tools/build.py               # regenera indices (curso, nivel, raiz)
    python3 tools/build.py --skeletons   # crea archivos faltantes de cada clase
    python3 tools/build.py --reset       # BORRA los niveles y reconstruye todo

Nunca sobreescribe contenido existente salvo con --reset.
"""
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from curriculum import LEVELS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

README = """# {title}

- **Nivel:** {level}
- **Curso:** {course}
- **Clase:** {idx} de {total}
- **Estado:** pendiente

> **Al terminar esta clase deberías poder:** {focus}.

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
|---|---|
| [lesson.html](lesson.html) | La lección: explicación visual y quiz con corrección inmediata. |
| [guide.md](guide.md) | Referencia comprimida: reglas, ejemplos y vocabulario. |
| [practice.md](practice.md) | Diagnóstico, ejercicios, autoevaluación y producción libre. |
| [notes.md](notes.md) | Tus apuntes, dudas y errores de esta clase. |

## Cómo estudiarla (30–45 min)

1. Abre `lesson.html` y haz el quiz del final sin mirar la guía.
2. Lee `guide.md` y subraya lo que te sorprenda.
3. Haz `practice.md` completo y corrige con las respuestas.
4. Anota en `notes.md` los errores y las dudas para tu tutor IA.

## Navegación

{nav}
"""

GUIDE = """# {title} · guía

- **Nivel:** {level}
- **Curso:** {course}
- **Clase:** {idx} de {total}

> **Foco:** {focus}.

<!-- Contenido pendiente: secciones 1–5 y fuentes según tools/CONTENT-SPEC.md -->
"""

PRACTICE = """# {title} · práctica

- **Nivel:** {level}
- **Curso:** {course}
- **Clase:** {idx} de {total}

<!-- Contenido pendiente: secciones 0 y 6–10 según tools/CONTENT-SPEC.md -->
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

LESSON = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../../../assets/lesson.css">
</head>
<body>
<h1>{title}</h1>
<p class="meta"><span class="badge">{level}</span> <span class="badge">{course}</span> <span class="badge">Clase {idx} de {total}</span></p>
<div class="goal"><p><strong>Objetivo:</strong> {focus}.</p></div>
<p>Esta lección todavía no tiene contenido. Se escribe en la fase de contenido.</p>
<nav class="lesson-nav">
<a href="README.md">← Índice de la clase</a>
<a href="guide.md">Guía</a>
<a href="practice.md">Práctica</a>
</nav>
<script src="../../../assets/quiz.js"></script>
</body>
</html>
"""


def class_dir(level, course, idx, slug):
    return os.path.join(ROOT, level["dir"], course["dir"], f"{idx:02d}-{slug}")


def rel_nav(level, course, idx, total):
    prev = course["classes"][idx - 2] if idx > 1 else None
    nxt = course["classes"][idx] if idx < total else None
    parts = []
    if prev:
        parts.append(f"[← {prev[1]}](../{idx - 1:02d}-{prev[0]}/README.md)")
    parts.append(f"[Índice del curso](../README.md)")
    if nxt:
        parts.append(f"[{nxt[1]} →](../{idx + 1:02d}-{nxt[0]}/README.md)")
    return " · ".join(parts)


def validate():
    seen = set()
    for level in LEVELS:
        for course in level["courses"]:
            slugs = [c[0] for c in course["classes"]]
            assert len(slugs) == len(set(slugs)), f"slug duplicado en {course['dir']}"
            for s in slugs:
                key = (level["dir"], course["dir"], s)
                assert key not in seen, key
                seen.add(key)
    return sum(len(c["classes"]) for l in LEVELS for c in l["courses"])


def write_if_missing(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    return False


def skeletons():
    created = 0
    for level in LEVELS:
        for course in level["courses"]:
            total = len(course["classes"])
            for idx, (slug, title, focus) in enumerate(course["classes"], 1):
                d = class_dir(level, course, idx, slug)
                data = dict(title=title, level=level["title"], course=course["title"],
                            idx=idx, total=total, focus=focus,
                            nav=rel_nav(level, course, idx, total))
                created += write_if_missing(os.path.join(d, "README.md"), README.format(**data))
                created += write_if_missing(os.path.join(d, "guide.md"), GUIDE.format(**data))
                created += write_if_missing(os.path.join(d, "practice.md"), PRACTICE.format(**data))
                created += write_if_missing(os.path.join(d, "notes.md"), NOTES.format(**data))
                created += write_if_missing(os.path.join(d, "lesson.html"), LESSON.format(**data))
    return created


def refresh_pending_readmes():
    """Reescribe el README de las clases sin contenido con la plantilla nueva."""
    changed = 0
    for level in LEVELS:
        for course in level["courses"]:
            total = len(course["classes"])
            for idx, (slug, title, focus) in enumerate(course["classes"], 1):
                d = class_dir(level, course, idx, slug)
                guide = os.path.join(d, "guide.md")
                if not os.path.exists(guide):
                    continue
                if "## 2. Explicación" in open(guide, encoding="utf-8").read():
                    continue
                data = dict(title=title, level=level["title"], course=course["title"],
                            idx=idx, total=total, focus=focus,
                            nav=rel_nav(level, course, idx, total))
                with open(os.path.join(d, "README.md"), "w", encoding="utf-8") as f:
                    f.write(README.format(**data))
                changed += 1
    return changed


def write_indexes():
    for level in LEVELS:
        for course in level["courses"]:
            lines = [
                f"# {course['title']}",
                "",
                f"- **Nivel:** {level['title']}",
                f"- **Clases:** {len(course['classes'])}",
                "",
                f"**Objetivo del curso:** {course['goal']}",
                "",
                "## Clases",
                "",
                "| # | Clase | Al terminar podrás |",
                "|---:|---|---|",
            ]
            for i, (slug, title, focus) in enumerate(course["classes"], 1):
                lines.append(f"| {i} | [{title}]({i:02d}-{slug}/README.md) | {focus} |")
            lines.append("")
            with open(os.path.join(ROOT, level["dir"], course["dir"], "README.md"),
                      "w", encoding="utf-8") as f:
                f.write("\n".join(lines))

    for level in LEVELS:
        n = sum(len(c["classes"]) for c in level["courses"])
        lines = [
            f"# {level['title']}",
            "",
            f"**Objetivo del nivel:** {level['goal']}",
            "",
            f"{len(level['courses'])} cursos · {n} clases.",
            "",
            "## Cursos",
            "",
            "| # | Curso | Clases | Objetivo |",
            "|---:|---|---:|---|",
        ]
        for i, course in enumerate(level["courses"], 1):
            lines.append(
                f"| {i} | [{course['title']}]({course['dir']}/README.md) "
                f"| {len(course['classes'])} | {course['goal']} |"
            )
        lines.append("")
        with open(os.path.join(ROOT, level["dir"], "README.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    total_courses = sum(len(l["courses"]) for l in LEVELS)
    total_classes = sum(len(c["classes"]) for l in LEVELS for c in l["courses"])
    lines = [
        "# Guía de inglés · A1 a C1",
        "",
        "Un temario para aprender inglés desde las bases, con contenido real para",
        "estudiar en cada clase: lección interactiva, guía de referencia, práctica con",
        "respuestas y espacio para tus notas.",
        "",
        "## Empieza aquí",
        "",
        "- [MISSION.md](MISSION.md) — por qué estudias inglés y qué quieres lograr.",
        "- [PLAN.md](PLAN.md) — orden de estudio y cómo usar la guía.",
        "- [GLOSSARY.md](GLOSSARY.md) — glosario de términos gramaticales.",
        "- [RESOURCES.md](RESOURCES.md) — fuentes de confianza y comunidades.",
        "- [INFORME.md](INFORME.md) — qué se hizo, métricas y verificación.",
        "- [reference/](reference/README.md) — hojas de referencia para imprimir.",
        "- [learning-records/](learning-records/) — lo que ya sabes y lo que aprendiste.",
        "",
        "## Estructura de una clase",
        "",
        "```",
        "01-a1-basico/",
        "└── 01-fundamentos/",
        "    ├── README.md                 índice del curso",
        "    └── 01-el-alfabeto-y-deletrear/",
        "        ├── README.md             índice y ruta de estudio de la clase",
        "        ├── lesson.html           lección interactiva con quiz",
        "        ├── guide.md              referencia: reglas, ejemplos, vocabulario",
        "        ├── practice.md           ejercicios, autoevaluación, producción",
        "        └── notes.md              tus apuntes y errores",
        "```",
        "",
        "## Mapa de progreso",
        "",
        "| Nivel | Cursos | Clases |",
        "|---|---:|---:|",
    ]
    for level in LEVELS:
        n = sum(len(c["classes"]) for c in level["courses"])
        lines.append(f"| [{level['title']}]({level['dir']}/README.md) | {len(level['courses'])} | {n} |")
    lines += [
        f"| **Total** | **{total_courses}** | **{total_classes}** |",
        "",
        "## Cómo estudiar",
        "",
        "1. Lee `PLAN.md` y elige tu punto de partida. Si vuelves después de un tiempo,",
        "   empieza por el repaso del nivel anterior.",
        "2. En cada clase: abre `lesson.html`, haz el quiz, lee `guide.md` y completa",
        "   `practice.md` sin mirar las respuestas.",
        "3. Anota en `notes.md` lo que te costó y las dudas para tu tutor IA.",
        "4. Marca la clase como completada solo cuando puedas explicarla sin mirar.",
        "",
        "## Estado del temario",
        "",
        "Cada clase indica su estado: `pendiente`, `escrita` (contenido listo) o",
        "`completada` (estudiada). Los índices se regeneran con",
        "`python3 tools/build.py`.",
        "",
    ]
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def write_manifest():
    data = {
        "version": 3,
        "levels": [
            {
                "dir": l["dir"],
                "title": l["title"],
                "goal": l["goal"],
                "courses": [
                    {
                        "dir": c["dir"],
                        "title": c["title"],
                        "goal": c["goal"],
                        "classes": [
                            {"slug": s, "title": t, "focus": f, "dir": f"{i:02d}-{s}"}
                            for i, (s, t, f) in enumerate(c["classes"], 1)
                        ],
                    }
                    for c in l["courses"]
                ],
            }
            for l in LEVELS
        ],
    }
    with open(os.path.join(ROOT, "curriculum.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


if __name__ == "__main__":
    if "--reset" in sys.argv:
        validate()
        for level in LEVELS:
            d = os.path.join(ROOT, level["dir"])
            if os.path.isdir(d):
                shutil.rmtree(d)
        print("esqueletos creados:", skeletons())
    if "--refresh-pending" in sys.argv:
        print("readmes pendientes reescritos:", refresh_pending_readmes())
    if "--skeletons" in sys.argv:
        print("esqueletos creados:", skeletons())
    write_indexes()
    write_manifest()
    print("indices y manifiesto regenerados")
