# -*- coding: utf-8 -*-
"""QA del temario: estructura + pedagogía + carga cognitiva.

    python3 tools/qa.py                   # resumen global
    python3 tools/qa.py --level 01        # un nivel
    python3 tools/qa.py --batch 01-c01-b1
    python3 tools/qa.py --errors          # detalle clase por clase
    python3 tools/qa.py --pedagogy        # solo avisos pedagógicos
    python3 tools/qa.py --metrics         # tabla de métricas (CSV)

Cada problema lleva severidad:
    !!  bloqueante: incumple el spec o impide estudiar la clase
    !   aviso: probable problema de diseño didáctico o de carga cognitiva

Los umbrales no son estéticos: salen del método (una sesión de 30–45 min, memoria
de trabajo limitada, recuperación antes de exposición). Están documentados en
tools/PEDAGOGY.md.
"""
import html as htmlmod
import json
import os
import re
import statistics
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mdlite  # noqa: E402

GUIDE_SECTIONS = ["## 1. La idea", "## 2. Explicación", "## 3. Ejemplos",
                  "## 4. Errores", "## 5. Vocabulario", "## Fuentes"]
PRACTICE_SECTIONS = ["## 0. Diagnóstico", "## 6. Práctica guiada",
                     "## 7. Autoevaluación", "## 8. Producción libre",
                     "## 9. Preguntas para tu tutor", "## 10. Repaso espaciado"]

# Umbrales pedagógicos (ver tools/PEDAGOGY.md para la justificación)
LIMITS = {
    "lesson_words_max": 900,
    "lesson_words_hard": 1150,
    "guide_words_max": 1400,
    "guide_words_hard": 1750,
    "practice_words_max": 1000,
    "explanation_words_max": 700,
    "vocab_max": 13,
    "vocab_hard": 15,
    "vocab_min": 8,
    "lesson_vocab_max": 10,
    "lesson_vocab_hard": 12,
    "examples_min": 8,
    "examples_max": 12,
    "sentence_words_max": 26,
    "bold_density_min_words": 45,
    "practice_theory_ratio": 0.45,
    "max_same_answer": 4,
}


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


def strip_html(text):
    text = re.sub(r"<script.*?</script>", " ", text, flags=re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    return text


def words(text):
    return len(re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9'’/-]+", htmlmod.unescape(text)))


def prose_words(text):
    return words(strip_html(text))


def section(text, prefix):
    m = re.search(rf"^## {re.escape(prefix)}.*?$", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    n = re.search(r"^## ", rest, re.M)
    return rest[:n.start()] if n else rest


def metrics(base):
    readme = read(os.path.join(base, "README.md"))
    guide = read(os.path.join(base, "guide.md"))
    practice = read(os.path.join(base, "practice.md"))
    lesson = read(os.path.join(base, "lesson.html"))
    notes = read(os.path.join(base, "notes.md"))

    m = {
        "readme": readme, "guide": guide, "practice": practice,
        "lesson": lesson, "notes": notes,
        "guide_words": words(guide) if guide else 0,
        "practice_words": words(practice) if practice else 0,
        "lesson_words": prose_words(lesson) if lesson else 0,
    }
    if guide:
        expl = section(guide, "2. Explicación")
        m["explanation_words"] = words(expl)
        m["bold_terms"] = len(re.findall(r"\*\*[^*]+\*\*", expl))
        m["contrast_es"] = "contraste con el español" in expl.lower()
        m["examples"] = len(re.findall(r"^\d+\.\s+", section(guide, "3. Ejemplos"), re.M))
        m["vocab_rows"] = len(re.findall(r"^\|\s*[^|]+\|\s*/[^|]+/\s*\|",
                                         section(guide, "5. Vocabulario"), re.M))
        m["guide_sentences"] = 0
        sentences = [s for s in re.split(r"[.!?]\s", strip_html(guide)) if words(s) > 2]
        if sentences:
            m["guide_sentences"] = round(statistics.mean(words(s) for s in sentences), 1)
    if practice:
        m["details"] = practice.count("<details>")
        sec6 = section(practice, "6. Práctica guiada")
        blocks = re.split(r"\*\*([ABC])\.", sec6)
        for i in range(1, len(blocks) - 1, 2):
            label = blocks[i].lower()
            body = blocks[i + 1].split("<details>")[0]
            m[f"items_{label}"] = len(
                re.findall(r"^\s*(?:[-*]|\d+\.)\s+", body, re.M))
        for label in ("a", "b", "c"):
            m.setdefault(f"items_{label}", 0)
        m["mcq"] = len(re.findall(r"^\d+\.\s+.*a\).*b\).*c\).*d\)",
                                  section(practice, "7. Autoevaluación"), re.M))
    if lesson:
        m["quizzes"] = lesson.count('class="quiz"')
        m["correct"] = lesson.count("data-correct")
        positions = []
        for block in re.findall(r'<div class="quiz"[^>]*>(.*?)</div>\s*</div>',
                                lesson, re.S):
            buttons = re.findall(r"<button[^>]*>", block)
            for i, b in enumerate(buttons):
                if "data-correct" in b:
                    positions.append("abcd"[i] if i < 4 else "?")
        m["answer_positions"] = positions
        if practice:
            _, psec = mdlite.parse(practice)
            pqs, pans = mdlite.parse_quiz(mdlite.by_prefix(psec, "7."))
            m["practice_answers"] = [pans.get(q["num"], ("", ""))[0] for q in pqs]
            m["practice_questions"] = [q["q"] for q in pqs]
            m["lesson_questions"] = [
                re.sub(r"^\d+\.\s*", "", strip_html(q))
                for q in re.findall(r'<p class="q">(.*?)</p>', lesson, re.S)
            ]
        m["lesson_contrast_es"] = "contraste con el español" in strip_html(lesson).lower()
        # vocabulario de la lección (la sesión), no de la guía (referencia)
        vsec = re.search(r"<h2>Vocabulario</h2>(.*?)</table>", lesson, re.S)
        m["lesson_vocab"] = len(re.findall(r"<tr>", vsec.group(1))) - 1 if vsec else 0
        # ratio por pregunta: comparar opciones de quizzes distintos no significa nada
        ratios = []
        for block in re.findall(r'<div class="quiz"[^>]*>(.*?)</div>\s*</div>', lesson, re.S):
            lengths = [words(b) for b in re.findall(r"<button[^>]*>(.*?)</button>", block, re.S)]
            if len(lengths) > 1 and min(lengths) > 0:
                ratios.append(max(lengths) / min(lengths))
        m["option_len_ratio"] = round(max(ratios), 1) if ratios else 1
    return m


def structural(m):
    p = []
    for name in ("readme", "guide", "practice", "lesson", "notes"):
        if m[name] is None:
            p.append(("!!", f"falta {name}"))
    if m["readme"]:
        if "Estado:** escrita" not in m["readme"] and "Estado:** completada" not in m["readme"]:
            p.append(("!!", "README sin Estado: escrita"))
        for f in ("lesson.html", "guide.md", "practice.md", "notes.md"):
            if f"]({f})" not in m["readme"]:
                p.append(("!!", f"README no enlaza {f}"))
    if m["guide"]:
        for s in GUIDE_SECTIONS:
            if s not in m["guide"]:
                p.append(("!!", f"guide falta: {s}"))
        if m["vocab_rows"] < LIMITS["vocab_min"]:
            p.append(("!!", f"vocabulario insuficiente ({m['vocab_rows']})"))
        if m["examples"] < LIMITS["examples_min"]:
            p.append(("!!", f"pocos ejemplos ({m['examples']})"))
        if m["guide"].count("✗") < 5:
            p.append(("!!", "menos de 5 errores ✗/✓"))
    if m["practice"]:
        for s in PRACTICE_SECTIONS:
            if s not in m["practice"]:
                p.append(("!!", f"practice falta: {s}"))
        if m["details"] < 2:
            p.append(("!!", "menos de 2 bloques de respuestas"))
        if m["mcq"] < 8:
            p.append(("!!", f"autoevaluación incompleta ({m['mcq']}/8)"))
    if m["lesson"]:
        for needle in ('lang="es"', "assets/lesson.css", "assets/quiz.js",
                       'class="quiz"', "data-correct", "lesson-nav"):
            if needle not in m["lesson"]:
                p.append(("!!", f"lesson.html sin {needle}"))
        if m["quizzes"] < 8:
            p.append(("!!", f"lesson.html con {m['quizzes']}/8 quizzes"))
        if "**" in strip_html(m["lesson"]) or re.search(r"(?<!\*)\*[A-Za-zÁÉÍÓÚáéíóúÑñ]", strip_html(m["lesson"])):
            p.append(("!!", "lesson.html conserva asteriscos de Markdown sin convertir"))
        if m.get("practice_answers") and m["answer_positions"] != m["practice_answers"]:
            p.append(("!!", "lesson.html desincronizada: las respuestas correctas no "
                            "coinciden con practice.md (re-renderiza)"))
        if m.get("correct") != m["quizzes"]:
            p.append(("!!", f"{m['correct']} data-correct para {m['quizzes']} quizzes"))
    return p


def pedagogical(m):
    p = []
    if m["lesson_words"] > LIMITS["lesson_words_hard"]:
        p.append(("!!", f"lección demasiado larga ({m['lesson_words']} palabras): "
                        "no cabe en una sesión; mueve detalle a guide.md"))
    elif m["lesson_words"] > LIMITS["lesson_words_max"]:
        p.append(("!", f"lección larga ({m['lesson_words']} palabras): "
                       "candidata a recortar o dividir"))

    if m["guide_words"] > LIMITS["guide_words_hard"]:
        p.append(("!!", f"guía demasiado larga ({m['guide_words']} palabras): "
                        "divide la clase o mueve tablas a reference/"))
    elif m["guide_words"] > LIMITS["guide_words_max"]:
        p.append(("!", f"guía densa ({m['guide_words']} palabras)"))

    if m["practice_words"] > LIMITS["practice_words_max"]:
        p.append(("!", f"práctica larga ({m['practice_words']} palabras): "
                       "probablemente hay ejercicios de más"))

    if m.get("explanation_words", 0) > LIMITS["explanation_words_max"]:
        p.append(("!", f"explicación densa ({m['explanation_words']} palabras): "
                       "trocea en subsecciones o divide la clase"))

    if m.get("lesson_vocab", 0) > LIMITS["lesson_vocab_hard"]:
        p.append(("!!", f"{m['lesson_vocab']} palabras en la lección: excede la memoria "
                        "de trabajo; deja 8–10 y mueve el resto a guide.md"))
    elif m.get("lesson_vocab", 0) > LIMITS["lesson_vocab_max"]:
        p.append(("!", f"{m['lesson_vocab']} palabras en la lección: roza el límite de "
                       "una sesión (ideal 8–10)"))

    if m.get("vocab_rows", 0) > 20:
        p.append(("!", f"{m['vocab_rows']} entradas en la guía: es referencia, pero "
                       "revisa que sean de consulta y no todas nuevas"))

    if m.get("examples", 0) > LIMITS["examples_max"]:
        p.append(("!", f"{m['examples']} ejemplos: más de 12 diluye la atención"))

    if not m.get("contrast_es"):
        p.append(("!!", "la explicación no tiene contraste con el español"))

    if m.get("bold_terms", 0) and m.get("explanation_words", 1):
        density = m["explanation_words"] / max(1, m["bold_terms"])
        if density < LIMITS["bold_density_min_words"]:
            p.append(("!", f"{m['bold_terms']} términos en negrita: "
                           "demasiados conceptos destacados compiten por la atención"))

    if m.get("guide_sentences") and m["guide_sentences"] > LIMITS["sentence_words_max"]:
        p.append(("!", f"frases de {m['guide_sentences']} palabras de media: "
                       "difíciles de procesar; divide"))

    if m.get("guide_words") and m.get("practice_words"):
        ratio = m["practice_words"] / m["guide_words"]
        if ratio < LIMITS["practice_theory_ratio"]:
            p.append(("!", f"práctica/teoría = {ratio:.2f}: hay teoría sin suficiente "
                           "recuperación activa"))

    positions = m.get("answer_positions") or []
    if positions:
        from collections import Counter
        common = Counter(positions).most_common(1)[0]
        if common[1] > LIMITS["max_same_answer"]:
            p.append(("!", f"la respuesta correcta cae {common[1]}/8 veces en "
                           f"'{common[0]}': el patrón delata la respuesta"))

    if m.get("option_len_ratio", 1) > 3:
        p.append(("!", f"opciones de longitud desigual ({m['option_len_ratio']}x): "
                       "la más larga suele ser la correcta"))

    for k in ("items_a", "items_b", "items_c"):
        if m.get(k) and abs(m[k] - 5) > 0:
            p.append(("!", f"{k} = {m[k]} ítems (esperado 5)"))

    return p


def verdict(problems):
    if any(s == "!!" for s, _ in problems):
        return "bloqueante"
    if problems:
        return "revisar"
    return "ok"


def main():
    args = sys.argv[1:]
    level_filter = args[args.index("--level") + 1] if "--level" in args else None
    batch_filter = args[args.index("--batch") + 1] if "--batch" in args else None
    dir_filter = args[args.index("--dir") + 1] if "--dir" in args else None
    only_errors = "--errors" in args
    only_pedagogy = "--pedagogy" in args
    show_metrics = "--metrics" in args

    todo = list(classes())
    if level_filter:
        todo = [t for t in todo if t[0]["dir"].startswith(level_filter)]
    if dir_filter:
        raw = os.path.abspath(dir_filter)
        if raw.startswith(ROOT):
            raw = os.path.relpath(raw, ROOT)
        parts = [x for x in raw.split(os.sep) if x not in (".", "..")]
        narrowed = [t for t in todo if t[0]["dir"] in parts]
        if narrowed:
            todo = narrowed
        if parts and any(t[2]["dir"] == parts[-1] for t in todo):
            todo = [t for t in todo if t[2]["dir"] == parts[-1]]
        elif parts and any(t[1]["dir"] == parts[-1] for t in todo):
            todo = [t for t in todo if t[1]["dir"] == parts[-1]]
    if batch_filter:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        from batch import batches
        b = next(x for x in batches() if x["id"] == batch_filter)
        keys = {(b["course"]["dir"], c["slug"]) for c in b["classes"]}
        todo = [t for t in todo if (t[1]["dir"], t[2]["slug"]) in keys]

    rows = []
    pending = 0
    for level, course, c in todo:
        base = os.path.join(ROOT, level["dir"], course["dir"], c["dir"])
        m = metrics(base)
        if m["guide"] is not None and "## 2. Explicación" not in m["guide"]:
            pending += 1
            if "--include-pending" in args:
                rows.append((f"{level['dir']}/{course['dir']}/{c['dir']}", m,
                             [("!!", "pendiente de contenido")]))
            continue
        problems = structural(m) if only_pedagogy else structural(m) + pedagogical(m)
        rows.append((f"{level['dir']}/{course['dir']}/{c['dir']}", m, problems))

    ok = sum(1 for _, _, p in rows if not p)
    blockers = sum(1 for _, _, p in rows if any(s == "!!" for s, _ in p))
    warnings = sum(1 for _, _, p in rows if p and not any(s == "!!" for s, _ in p))

    print(f"clases escritas: {len(rows)} · ok: {ok} · con avisos: {warnings} · "
          f"bloqueantes: {blockers} · pendientes: {pending}")

    if show_metrics:
        print("clase,guia_palabras,explicacion_palabras,leccion_palabras,"
              "practica_palabras,vocabulario,ejemplos,mcq,ratio_practica")
        for name, m, _ in rows:
            ratio = (m["practice_words"] / m["guide_words"]) if m.get("guide_words") else 0
            print(f"{name},{m['guide_words']},{m.get('explanation_words', 0)},"
                  f"{m['lesson_words']},{m['practice_words']},{m.get('vocab_rows', 0)},"
                  f"{m.get('examples', 0)},{m.get('mcq', 0)},{ratio:.2f}")
        return

    if only_errors:
        for name, m, problems in rows:
            if not problems:
                continue
            print(f"\n{name} — {verdict(problems)}")
            print(f"  guía {m['guide_words']}w · lección {m['lesson_words']}w · "
                  f"práctica {m['practice_words']}w · vocab lección "
                  f"{m.get('lesson_vocab', 0)}/guía {m.get('vocab_rows', 0)} · "
                  f"ejemplos {m.get('examples', 0)}")
            for sev, text in problems:
                print(f"  {sev} {text}")
    elif not only_pedagogy:
        from collections import Counter
        counter = Counter(text.split(" (")[0] for _, _, p in rows for _, text in p)
        for text, n in counter.most_common(15):
            print(f"  {n:4d}  {text}")


if __name__ == "__main__":
    main()
