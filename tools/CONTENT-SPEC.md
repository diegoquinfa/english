# Especificación de contenido de una clase

Cada clase es una carpeta con **cinco archivos**. No se escribe un README
monolítico: el estudiante necesita saber dónde está cada cosa.

```text
NN-slug/
├── README.md      índice y ruta de estudio (generado; solo actualizas el estado)
├── guide.md       conocimiento: reglas, ejemplos, errores, vocabulario, fuentes
├── practice.md    habilidad: diagnóstico, ejercicios, autoevaluación, producción
├── lesson.html    lección interactiva: lo esencial + quiz con feedback inmediato
└── notes.md       apuntes del estudiante (no se toca)
```

## Reglas duras

1. **Idioma:** explicaciones, consignas y títulos en español neutro; ejemplos,
   vocabulario, ejercicios y textos modelo en inglés natural.
2. **Una clase = una cosa.** Si el tema necesita dos habilidades, se parte. Si no
   alcanza para 30 minutos, se fusiona.
3. **Contraste con el español obligatorio:** qué hace el español distinto y por
   qué el error es predecible (his/her, do/does, in/on/at, ser/estar).
4. **Nada inventado.** Reglas y excepciones estándar; ante duda, simplificar a lo
   indiscutible antes que afirmar algo falso.
5. **IPA** entre barras, británico por defecto; nota si el americano difiere.
6. **Ejercicios resolubles con la clase:** ningún ítem usa vocabulario ausente.
7. **Sin duplicar** otra clase: enlázala y enseña solo el ángulo nuevo.
8. **Respuestas ocultas** en `<details>` dentro de los `.md`.
9. **Vocabulario en tabla** `| Inglés | IPA | Español | Nota |`, 10–15 entradas.
10. **El quiz debe funcionar de verdad:** antes de dar una clase por escrita, ejecuta
    `python3 tools/test_quiz.py` (prueba en Chromium que un clic corrige y suma).

## Límites de carga cognitiva (obligatorios)

Antes de escribir, asume que el estudiante solo puede sostener **4±1 ideas nuevas**
a la vez. Los límites están justificados en `tools/PEDAGOGY.md`:

| Métrica | Límite |
|---|---:|
| Palabras de `lesson.html` | 900 (aviso) · 1150 (bloqueante) |
| Palabras de `guide.md` | 1400 · 1750 |
| Palabras de la explicación (sección 2) | 700 |
| Vocabulario activo | 8–12 (máx. 15) |
| Ejemplos | 8–12 |
| Ítems por bloque A/B/C | 5 |
| Frase media | ≤ 26 palabras |
| Práctica / teoría | ≥ 0.45 |
| Respuesta correcta | ≤ 4 de 8 en la misma letra |

Si no cabe: **divide la clase** en dos o mueve el detalle a `reference/`. No
comprimas quitando explicación necesaria ni práctica. Al terminar, ejecuta
`python3 tools/qa.py --batch <id>` y corrige todo lo que marque como `!!` o `!`.

## `guide.md` — el conocimiento

Encabezado (nivel, curso, clase) y estas secciones:

```md
## 1. La idea en 60 segundos
Dos o tres frases: el modelo mental mínimo. Sin tablas.

## 2. Explicación
Subsecciones numeradas (### 2.1, 2.2…), tablas cuando ayuden y un apartado
**Contraste con el español**.

## 3. Ejemplos
Diez ejemplos numerados, inglés + traducción + nota breve de por qué funciona.
Varía persona, tiempo y contexto.

## 4. Errores típicos de hispanohablantes
Cinco pares ✗ / ✓ con una línea de explicación.

## 5. Vocabulario y expresiones
Tabla de 10–15 entradas, todas usadas en la clase.

## Fuentes
2–4 enlaces de RESOURCES.md con una línea de para qué sirven.
```

Extensión: 90–150 líneas.

## `practice.md` — la habilidad

```md
## 0. Diagnóstico: ¿ya lo sabes?
Tres preguntas para decidir si puedes saltar la clase.
<details><summary>Respuestas del diagnóstico</summary>

1. ...
</details>

## 6. Práctica guiada
- **A. Completa** (5 ítems)
- **B. Transforma** (5 ítems)
- **C. Elige la opción correcta** (5 ítems)

<details><summary>Respuestas</summary>
A1. ... · A2. ... (una línea por bloque)
</details>

## 7. Autoevaluación
Ocho MCQ. Cuatro opciones de longitud parecida, una correcta, posición variable.
Formato compacto de una línea por pregunta:
1. Enunciado — a) opción · b) opción · c) opción · d) opción

<details><summary>Respuestas y por qué</summary>
1. b) opción — explicación de una línea.
</details>

## 8. Producción libre
Escritura (80–120 palabras), oral (60 segundos) y checklist de autocorrección.

## 9. Preguntas para tu tutor IA
Cinco prompts en inglés, copiables.

## 10. Repaso espaciado
Mañana / en una semana / en un mes.
```

Extensión: 80–130 líneas.

## `lesson.html` — la lección interactiva

HTML5 autocontenido, en español, con esta estructura:

```html
<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Título</title>
<link rel="stylesheet" href="../../../assets/lesson.css">
</head>
<body>
<h1>Título</h1>
<p class="meta"><span class="badge">Nivel</span> <span class="badge">Curso</span>
<span class="badge">Clase n de m</span></p>
<div class="goal"><p><strong>Objetivo:</strong> …</p></div>
<p class="lead">La idea en 60 segundos.</p>

<h2>La explicación</h2>
<p>…</p><table>…</table>
<div class="pair">
  <div class="bad">✗ …</div>
  <div class="good">✓ …</div>
</div>

<h2>Ejemplos</h2>
<ol><li>…</li></ol>

<h2>Vocabulario</h2>
<table>…</table>

<h2>Autoevaluación</h2>
<p class="meta"><span class="badge">8 preguntas</span>
<span data-score>0 / 0 correctas</span></p>
<div class="quiz" data-quiz data-explain="explicación breve">
  <p class="q">1. Enunciado</p>
  <div class="opts">
    <button data-opt="a">opción</button>
    <button data-opt="b" data-correct>opción</button>
    <button data-opt="c">opción</button>
    <button data-opt="d">opción</button>
  </div>
</div>
<!-- 8 quizzes; exactamente un data-correct por quiz -->

<h2>Fuente principal</h2>
<p>Para profundizar: <a href="…">…</a>.</p>

<div class="ok"><p><strong>¿Algo no cuadra?</strong> Pregúntale a tu tutor IA…</p></div>

<nav class="lesson-nav">
<a href="README.md">← Índice de la clase</a>
<a href="guide.md">Guía</a>
<a href="practice.md">Práctica</a>
</nav>
<script src="../../../assets/quiz.js"></script>
</body>
</html>
```

Reglas del quiz:
- 8 preguntas; la correcta **varía de posición** (no siempre b).
- Opciones de longitud parecida; sin pistas de formato.
- `data-explain` con la razón en una frase.
- El HTML debe verse bien sin JavaScript: sin `quiz.js`, las opciones siguen ahí.

## `README.md`

Conserva el encabezado y la tabla de archivos. Solo cambia
`- **Estado:** pendiente` por `- **Estado:** escrita`. No dupliques contenido.

## `notes.md`

No se toca. Es del estudiante.

## Criterios de calidad (los revisa un QA distinto del autor)

- ¿Se puede estudiar la clase sin conexión y sin otro material?
- ¿Diagnóstico, práctica y autoevaluación miden lo que enseña la clase?
- ¿Hay alguna afirmación gramatical dudosa o falsa?
- ¿Hay ejemplos antinaturales o traducciones literales?
- ¿La IPA es correcta y corresponde a la palabra?
- ¿La clase se distingue de sus vecinas o repite lo mismo?
- ¿El `lesson.html` funciona sin JS y tiene un solo `data-correct` por quiz?
