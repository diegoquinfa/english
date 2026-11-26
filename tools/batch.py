# -*- coding: utf-8 -*-
"""Herramienta de lotes para escribir el contenido de las clases.

    python3 tools/batch.py --list              # todos los lotes con su estado
    python3 tools/batch.py --list --pending    # solo los que faltan
    python3 tools/batch.py <batch-id>          # brief completo para un lote

Un lote es un grupo de clases de un mismo curso. Cada clase tiene cinco
archivos: README.md, guide.md, practice.md, lesson.html y notes.md.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZE = {"01-a1-basico": 4, "02-a2-basico": 5}
FILES = ["README.md", "guide.md", "practice.md", "lesson.html", "notes.md"]


def load():
    with open(os.path.join(ROOT, "curriculum.json"), encoding="utf-8") as f:
        return json.load(f)


def batches():
    data = load()
    out = []
    for level in data["levels"]:
        for ci, course in enumerate(level["courses"], 1):
            size = SIZE.get(level["dir"], 8)
            classes = course["classes"]
            k = max(1, len(classes) // size)
            each = -(-len(classes) // k)
            for start in range(0, len(classes), each):
                chunk = classes[start:start + each]
                bid = f"{level['dir'].split('-')[0]}-c{ci:02d}-b{start // each + 1}"
                out.append({"id": bid, "level": level, "course": course,
                            "classes": chunk, "offset": start})
    return out


def class_dir(level, course, c):
    return os.path.join(ROOT, level["dir"], course["dir"], c["dir"])


def path(level, course, c, name):
    return os.path.join(class_dir(level, course, c), name)


def is_done(level, course, c):
    try:
        text = open(path(level, course, c, "guide.md"), encoding="utf-8").read()
    except FileNotFoundError:
        return False
    return "## 2. Explicación" in text


def status(b):
    return sum(1 for c in b["classes"] if is_done(b["level"], b["course"], c))


def listing(only_pending):
    for b in batches():
        n = len(b["classes"])
        done = status(b)
        if only_pending and done == n:
            continue
        print(f"{b['id']:14s} {done}/{n}  {b['level']['title']:22s} "
              f"{b['course']['dir']:32s} {b['classes'][0]['title']}")


def brief(bid):
    b = next((x for x in batches() if x["id"] == bid), None)
    if b is None:
        print(f"lote desconocido: {bid}", file=sys.stderr)
        sys.exit(1)

    level, course, offset = b["level"], b["course"], b["offset"]
    total = len(course["classes"])
    print(f"# Lote {bid}")
    print(f"\nNivel: {level['title']} ({level['dir']})")
    print(f"Curso: {course['title']} ({course['dir']})")
    print(f"Objetivo del curso: {course['goal']}")
    print(f"\nEscribe el contenido completo de ESTAS {len(b['classes'])} clases, "
          "cinco archivos por clase. No toques ningún otro archivo.\n")
    print("Lee primero, completos:")
    print("- tools/CONTENT-SPEC.md")
    print("- NOTES.md")
    print(f"- {level['dir']}/{course['dir']}/README.md (orden y vecinos)")
    print("- Una clase ya escrita del mismo nivel como modelo, si existe")
    print("  (por ejemplo 01-a1-basico/01-fundamentos/01-el-alfabeto-y-deletrear/).")
    print("\n## Clases del lote\n")
    for i, c in enumerate(b["classes"], offset + 1):
        print(f"### {i}. {c['title']}")
        print(f"- Carpeta: {c['dir']}/")
        print(f"- Foco: {c['focus']}")
        print(f"- Clase {i} de {total}")
        print("- Archivos:")
        print(f"    - {c['dir']}/guide.md      (conocimiento: secciones 1–5 + Fuentes)")
        print(f"    - {c['dir']}/practice.md   (secciones 0 y 6–10)")
        print(f"    - {c['dir']}/lesson.html   (lección interactiva con quiz)")
        print(f"    - {c['dir']}/README.md     (índice; actualiza Estado a escrita)")
        print(f"    - {c['dir']}/notes.md      (déjalo como está)")
        if i > 1:
            print(f"- Anterior: ../{i - 1:02d}-{course['classes'][i - 2]['slug']}/README.md")
        if i < total:
            print(f"- Siguiente: ../{i + 1:02d}-{course['classes'][i]['slug']}/README.md")
        print()

    print("## Reglas de entrega\n")
    print("1. `guide.md`: secciones 1–5 y Fuentes, con la explicación completa,")
    print("   10 ejemplos, 5 errores ✗/✓ y tabla de vocabulario con IPA.")
    print("2. `practice.md`: diagnóstico con respuestas, práctica A/B/C (5+5+5),")
    print("   autoevaluación de 8 MCQ con respuestas razonadas, producción libre,")
    print("   prompts de tutor y repaso espaciado.")
    print("3. `lesson.html`: HTML válido y autocontenido que enlaza")
    print("   `../../../assets/lesson.css` y `../../../assets/quiz.js`; incluye")
    print("   objetivo, explicación, ejemplos, vocabulario y los 8 MCQ como")
    print("   `<div class=\"quiz\" data-quiz data-explain=\"...\">` con botones")
    print("   `data-opt` y exactamente uno `data-correct` por pregunta.")
    print("4. `README.md`: conserva el encabezado y pon `- **Estado:** escrita`;")
    print("   mantén la tabla de archivos y la ruta de estudio.")
    print("5. `notes.md`: no lo toques.")
    print("6. Español para explicar; inglés para ejemplos, vocabulario y ejercicios.")
    print("7. Nada inventado. IPA británica por defecto. Ejercicios resolubles con la clase.")
    print("8. No crees índices, no modifiques README de curso ni de nivel, no ejecutes")
    print("   tools/build.py ni tools/restructure.py.")
    print("9. Al final, verifica con `python3 tools/qa.py --batch <id>` y corrige lo que marque.")
    print("\nResponde solo: lote, archivos escritos por clase, resultado del QA y dudas.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
    elif args[0] == "--list":
        listing("--pending" in args)
    else:
        brief(args[0])
