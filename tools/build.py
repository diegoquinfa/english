# -*- coding: utf-8 -*-
"""Genera el arbol de carpetas del temario a partir de tools/curriculum.py.

Uso:
    python3 tools/build.py            # reconstruye toda la estructura
    python3 tools/build.py --indexes  # solo regenera indices (README de nivel/curso/raiz)

Borra los directorios de nivel existentes antes de reconstruir.
"""
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from curriculum import LEVELS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SKELETON = """# {title}

- **Nivel:** {level}
- **Curso:** {course}
- **Clase:** {idx} de {total}
- **Estado:** pendiente

> **Al terminar esta clase deberías poder:** {focus}.

<!-- El contenido de esta clase se escribe en tools/CONTENT-SPEC.md -->
"""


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


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def build():
    total_classes = validate()
    # limpiar estructura anterior (niveles)
    for level in LEVELS:
        d = os.path.join(ROOT, level["dir"])
        if os.path.isdir(d):
            shutil.rmtree(d)

    for level in LEVELS:
        for course in level["courses"]:
            for i, (slug, title, focus) in enumerate(course["classes"], 1):
                path = os.path.join(ROOT, level["dir"], course["dir"], slug, "README.md")
                write(
                    path,
                    SKELETON.format(
                        title=title,
                        level=level["title"],
                        course=course["title"],
                        idx=i,
                        total=len(course["classes"]),
                        focus=focus,
                    ),
                )
    write_indexes()
    write_manifest()
    print(f"OK: {len(LEVELS)} niveles, "
          f"{sum(len(l['courses']) for l in LEVELS)} cursos, {total_classes} clases")


def write_indexes():
    # README de curso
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
                lines.append(f"| {i} | [{title}]({slug}/README.md) | {focus} |")
            lines.append("")
            write(os.path.join(ROOT, level["dir"], course["dir"], "README.md"),
                  "\n".join(lines))

    # README de nivel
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
        write(os.path.join(ROOT, level["dir"], "README.md"), "\n".join(lines))

    # README raiz
    total_courses = sum(len(l["courses"]) for l in LEVELS)
    total_classes = sum(len(c["classes"]) for l in LEVELS for c in l["courses"])
    lines = [
        "# Guía de inglés · A1 a C1",
        "",
        "Un temario para aprender inglés desde las bases, con contenido real para",
        "estudiar en cada clase: explicación, ejemplos, errores típicos, práctica con",
        "respuestas y preguntas para tu tutor IA.",
        "",
        "## Empieza aquí",
        "",
        "- [MISSION.md](MISSION.md) — por qué estudias inglés y qué quieres lograr.",
        "- [PLAN.md](PLAN.md) — orden de estudio y cómo usar la guía.",
        "- [GLOSSARY.md](GLOSSARY.md) — glosario de términos gramaticales.",
        "- [RESOURCES.md](RESOURCES.md) — fuentes de confianza y comunidades.",
        "- [reference/](reference/README.md) — hojas de referencia para imprimir.",
        "- [lessons/](lessons/README.md) — lecciones interactivas en HTML.",
        "",
        "## Estructura",
        "",
        "```",
        "01-a1-basico/",
        "└── 01-fundamentos/",
        "    ├── README.md                 índice del curso",
        "    └── el-alfabeto-y-deletrear/",
        "        └── README.md             la clase completa",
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
        "2. En cada clase: lee el objetivo, intenta el diagnóstico **antes** de la",
        "   explicación, y escribe tus respuestas en un archivo aparte.",
        "3. Haz la práctica y la autoevaluación sin mirar las respuestas.",
        "4. Cierra con la tarea de producción y las preguntas para tu tutor IA.",
        "5. Marca la clase como completada solo cuando puedas explicarla sin mirar.",
        "",
        "## Estado del temario",
        "",
        "Cada clase indica su estado en el encabezado: `pendiente`, `en progreso` o",
        "`completada`. Los índices de curso y nivel se regeneran con",
        "`python3 tools/build.py --indexes`.",
        "",
    ]
    write(os.path.join(ROOT, "README.md"), "\n".join(lines))


def write_manifest():
    data = {
        "version": 2,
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
                            {"slug": s, "title": t, "focus": f}
                            for s, t, f in c["classes"]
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
    if "--indexes" in sys.argv:
        write_indexes()
        write_manifest()
        print("indices regenerados")
    else:
        build()
