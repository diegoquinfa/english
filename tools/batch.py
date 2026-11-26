# -*- coding: utf-8 -*-
"""Herramienta de lotes para escribir el contenido de las clases.

    python3 tools/batch.py --list              # todos los lotes con su estado
    python3 tools/batch.py --list --pending    # solo los que faltan
    python3 tools/batch.py <batch-id>          # brief completo para un lote

Un lote es un grupo de clases de un mismo curso. El brief incluye rutas
absolutas, encabezado exacto, foco, vecinos y recordatorio de la especificación.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZE = {"01-a1-basico": 4, "02-a2-basico": 5}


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
                out.append({
                    "id": bid,
                    "level": level,
                    "course": course,
                    "classes": chunk,
                    "offset": start,
                })
    return out


def class_path(level, course, slug):
    return os.path.join(ROOT, level["dir"], course["dir"], slug, "README.md")


def is_done(path):
    try:
        with open(path, encoding="utf-8") as f:
            return "## 2. Explicación" in f.read()
    except FileNotFoundError:
        return False


def status(batch):
    return sum(
        1 for c in batch["classes"]
        if is_done(class_path(batch["level"], batch["course"], c["slug"]))
    )


def listing(only_pending):
    for b in batches():
        n = len(b["classes"])
        done = status(b)
        if only_pending and done == n:
            continue
        first = b["classes"][0]["title"]
        print(f"{b['id']:14s} {done}/{n}  {b['level']['title']:22s} "
              f"{b['course']['dir']:32s} {first}")


def brief(bid):
    for b in batches():
        if b["id"] == bid:
            break
    else:
        print(f"lote desconocido: {bid}", file=sys.stderr)
        sys.exit(1)

    level, course, offset = b["level"], b["course"], b["offset"]
    total = len(course["classes"])
    print(f"# Lote {bid}")
    print(f"\nNivel: {level['title']} ({level['dir']})")
    print(f"Curso: {course['title']} ({course['dir']})")
    print(f"Objetivo del curso: {course['goal']}")
    print(f"\nEscribe el contenido completo de ESTAS {len(b['classes'])} clases. "
          "No toques ningún otro archivo.\n")
    print("Lee primero, completos:")
    print("- tools/CONTENT-SPEC.md")
    print("- NOTES.md")
    print(f"- {level['dir']}/{course['dir']}/README.md (orden y vecinos)")
    print("\n## Clases del lote\n")
    for i, c in enumerate(b["classes"], offset + 1):
        path = class_path(level, course, c["slug"])
        print(f"### {i}. {c['title']}")
        print(f"- Archivo: {os.path.relpath(path, ROOT)}")
        print(f"- Foco: {c['focus']}")
        print(f"- Clase {i} de {total}")
        if i > 1:
            print(f"- Anterior: {course['classes'][i - 2]['slug']}/README.md")
        else:
            print("- Anterior: (es la primera del curso)")
        if i < total:
            print(f"- Siguiente: {course['classes'][i]['slug']}/README.md")
        else:
            print("- Siguiente: (es la última del curso)")
        print()

    print("## Reglas de entrega\n")
    print("1. Reemplaza el README completo de cada clase; conserva el encabezado")
    print("   (`Nivel`, `Curso`, `Clase`) y pon `- **Estado:** escrita`.")
    print("2. Sigue la plantilla y las reglas de tools/CONTENT-SPEC.md al pie de la letra.")
    print("3. Español para explicar; inglés para ejemplos, vocabulario y ejercicios.")
    print("4. Vocabulario con IPA correcta. Nada inventado.")
    print("5. Al final de cada archivo, línea de navegación con las rutas dadas.")
    print("6. No crees índices, no modifiques README de curso ni de nivel,")
    print("   no ejecutes tools/build.py.")
    print("7. Cuando termines, responde solo: lote, clases escritas (ruta + líneas),")
    print("   y cualquier duda de contenido que hayas tenido.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
    elif args[0] == "--list":
        listing("--pending" in args)
    else:
        brief(args[0])
