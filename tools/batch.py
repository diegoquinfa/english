# -*- coding: utf-8 -*-
"""Herramienta de lotes para escribir el contenido de las clases.

    python3 tools/batch.py --list              # todos los lotes con su estado
    python3 tools/batch.py --list --pending    # solo los que faltan
    python3 tools/batch.py <batch-id>          # brief completo para un lote
    python3 tools/batch.py --next              # el siguiente lote pendiente

Se escriben dos archivos por clase (`guide.md` y `practice.md`); `lesson.html`
se genera con tools/render_lesson.py.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZE = {"01-a1-basico": 5, "02-a2-basico": 5}


def load():
    with open(os.path.join(ROOT, "curriculum.json"), encoding="utf-8") as f:
        return json.load(f)


def batches():
    data = load()
    out = []
    for level in data["levels"]:
        for ci, course in enumerate(level["courses"], 1):
            size = SIZE.get(level["dir"], 6)
            classes = course["classes"]
            k = -(-len(classes) // size)
            each = -(-len(classes) // k)
            for start in range(0, len(classes), each):
                chunk = classes[start:start + each]
                bid = f"{level['dir'].split('-')[0]}-c{ci:02d}-b{start // each + 1}"
                out.append({"id": bid, "level": level, "course": course,
                            "classes": chunk, "offset": start})
    return out


def class_dir(level, course, c):
    return os.path.join(ROOT, level["dir"], course["dir"], c["dir"])


def is_done(level, course, c):
    try:
        text = open(os.path.join(class_dir(level, course, c), "guide.md"),
                    encoding="utf-8").read()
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


def course_brief(target):
    """Brief de un curso completo, para trabajarlo clase a clase."""
    data = load()
    for level in data["levels"]:
        for ci, course in enumerate(level["courses"], 1):
            full = f"{level['dir']}/{course['dir']}"
            if target not in (course["dir"], full, str(ci)):
                continue
            total = len(course["classes"])
            pending = [c for c in course["classes"]
                       if not is_done(level, course, c)]
            print(f"# Curso: {course['title']}")
            print(f"\nNivel: {level['title']} ({level['dir']})")
            print(f"Curso: {course['dir']}")
            print(f"Objetivo: {course['goal']}")
            print(f"\nClases: {total} · pendientes: {len(pending)}")
            print("\nTrabaja UNA CLASE A LA VEZ, en el orden del curso. Por cada clase:")
            print("1. Escribe `guide.md` y `practice.md` según tools/CONTENT-SPEC.md.")
            print("2. Pon `Estado: escrita` en su `README.md`.")
            print("3. `python3 tools/render_lesson.py <carpeta>`")
            print("4. `python3 tools/qa.py --dir <carpeta>` y corrige lo que marque.")
            print("5. Pasa a la siguiente. No dejes clases a medias.")
            print("\nLee antes: tools/CONTENT-SPEC.md, tools/PEDAGOGY.md, NOTES.md y")
            print("una clase terminada del mismo nivel como modelo.\n")
            print("## Clases\n")
            for i, c in enumerate(course["classes"], 1):
                state = "escrita" if is_done(level, course, c) else "PENDIENTE"
                print(f"{i:02d}. [{state}] {c['title']}")
                print(f"    - carpeta: {level['dir']}/{course['dir']}/{c['dir']}/")
                print(f"    - foco: {c['focus']}")
            print("\nAl terminar el curso responde con: tabla clase → líneas de guía,")
            print("resultado de qa.py --level <n> --errors para el curso y dudas.")
            return
    print(f"curso desconocido: {target}", file=sys.stderr)
    sys.exit(1)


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
    print(f"\nEscribe el contenido de ESTAS {len(b['classes'])} clases. "
          "Dos archivos por clase: guide.md y practice.md. "
          "No toques ningún otro archivo.\n")
    print("Lee primero, completos:")
    print("- tools/CONTENT-SPEC.md")
    print("- tools/PEDAGOGY.md")
    print("- NOTES.md")
    print(f"- {level['dir']}/{course['dir']}/README.md (orden y vecinos)")
    print("- Una clase ya escrita del mismo nivel como modelo, si existe.")
    print("\n## Clases del lote\n")
    for i, c in enumerate(b["classes"], offset + 1):
        print(f"### {i}. {c['title']}")
        print(f"- Carpeta: {level['dir']}/{course['dir']}/{c['dir']}/")
        print(f"- Foco: {c['focus']}")
        print(f"- Clase {i} de {total}")
        print(f"- Escribe: {c['dir']}/guide.md y {c['dir']}/practice.md")
        print(f"- Cambia en {c['dir']}/README.md: Estado a escrita")
        if i > 1:
            print(f"- Anterior: ../{i - 1:02d}-{course['classes'][i - 2]['slug']}/README.md")
        if i < total:
            print(f"- Siguiente: ../{i + 1:02d}-{course['classes'][i]['slug']}/README.md")
        print()

    print("## Reglas de entrega\n")
    print("1. `guide.md`: secciones 1–5 y Fuentes; explicación ≤ 700 palabras con")
    print("   **Contraste con el español**, 10 ejemplos y tabla de 10–15 palabras con IPA.")
    print("2. `practice.md`: diagnóstico con respuestas, A/B/C (5+5+5), 8 MCQ en el")
    print("   formato exacto `N. Enunciado — a) … · b) … · c) … · d) …`, respuestas")
    print("   `N. letra) … — explicación`, producción libre, prompts de tutor y repaso.")
    print("3. Español para explicar; inglés para ejemplos, vocabulario y ejercicios.")
    print("4. Una sola idea por clase; si no cabe en 35–45 min, avísalo (no la infles).")
    print("5. No escribas `lesson.html`: se genera. No toques `notes.md` ni índices.")
    print("6. Al terminar, por cada clase:")
    print("     python3 tools/render_lesson.py <ruta-de-la-clase>")
    print("   y después:")
    print("     python3 tools/qa.py --batch <id>")
    print("     python3 tools/test_quiz.py")
    print("   Corrige todo `!!` y los avisos que puedas resolver.")
    print("\nResponde solo: lote, clases escritas, resultado de los comandos y dudas.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
    elif args[0] == "--list":
        listing("--pending" in args)
    elif args[0] == "--course":
        course_brief(args[1])
    elif args[0] == "--next":
        for b in batches():
            if status(b) < len(b["classes"]):
                print(b["id"])
                break
    else:
        brief(args[0])
