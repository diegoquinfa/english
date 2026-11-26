# Informe de entrega

Qué se hizo, cómo se verificó y qué queda pendiente. Fecha: primera pasada
completa del temario.

## 1. Auditoría y poda

| | Antes | Después |
|---|---:|---:|
| Niveles | 7 | 7 |
| Cursos | 79 | 51 |
| Clases | 948 (plantillas vacías) | 428 (con contenido) |

Criterios: sustancia (¿da para 30–45 min?), granularidad (¿es un tema o un
fragmento?), duplicación (¿existe ya una clase canónica?), y encaje con la
misión. El mapa curso por curso y las decisiones están en `AUDITORIA.md`.

Ejemplos de decisión: "Cómo deletrear tu nombre" y "Números del 1 al 30" no eran
demasiado básicas, eran demasiado pequeñas; se conservaron y ampliaron. Cinco
clases de *to be* se fusionaron en dos. Se eliminaron seis cursos que duplicaban
temas ya cubiertos.

## 2. Estructura de cada clase (método `teach`)

```text
NN-slug/
├── README.md      índice y ruta de estudio (30–45 min)
├── lesson.html    lección interactiva generada, con 8 quizzes
├── guide.md       conocimiento: idea, explicación, 10 ejemplos, 5 errores, 12 palabras con IPA
├── practice.md    diagnóstico, 15 ejercicios, 8 MCQ, producción libre, prompts de tutor
└── notes.md       apuntes del estudiante (errores, dudas, repaso)
```

`lesson.html` se genera con `tools/render_lesson.py` desde `guide.md` y
`practice.md`: garantiza HTML válido, quiz funcional y una sesión de ≤900
palabras. No se edita a mano.

## 3. Contenido producido

- **428 clases** con guía, práctica, lección y notas.
- **3.424 preguntas** de autoevaluación con corrección y explicación.
- **5.455 entradas** de vocabulario con IPA y traducción.
- **≈1.089.000 palabras** de contenido (guía + práctica + lección).
- Hojas de referencia en `reference/` y hub navegable en `lessons/index.html`.

| Nivel | Clases | Palabras | Quizzes |
|---|---:|---:|---:|
| A1 · Básico | 94 | 229.420 | 752 |
| A2 · Básico | 78 | 192.449 | 624 |
| B1 · Intermedio | 95 | 243.832 | 760 |
| B2 · Intermedio alto | 55 | 144.755 | 440 |
| C1 · Avanzado | 39 | 106.286 | 312 |
| Propósitos específicos | 35 | 89.660 | 280 |
| Inglés de negocios | 32 | 82.819 | 256 |

## 4. Validación pedagógica y de carga cognitiva

`tools/qa.py` mide, por clase: palabras de lección, guía y explicación;
vocabulario activo; ejemplos; ítems de práctica; ratio práctica/teoría; longitud
media de frase; densidad de negritas; longitud relativa de opciones; distribución
de la respuesta correcta; y sincronía entre `lesson.html` y `practice.md`.
Umbrales y justificación: `tools/PEDAGOGY.md`.

Salida final:

```text
clases escritas: 428 · ok: 428 · con avisos: 0 · bloqueantes: 0 · pendientes: 0
```

Prueba funcional del quiz en navegador real (`tools/test_quiz.py`):

```text
fb no:Todavía no. am va con I. || fb ok:Correcto. tercera persona. || 1 / 2 correctas
OK: el quiz responde, corrige y actualiza el marcador
```

Enlaces internos (`tools/check_links.py`): 0 rotos.

Revisión docente hecha:

- A1 01–05 (43 clases) → 31 ok, 12 ajustadas. Informe: `qa/a1-01-05.md`.
- A1 06–10 (51 clases) → 31 ok, 20 ajustadas (16 corregidas en el sitio).
  Informe: `qa/a1-06-10.md`.
- A2 en curso al cerrar este informe; los informes quedan en `qa/`.

Las correcciones no fueron cosméticas: respuestas dobles válidas
(*fits/suits*, *usually don't*, *Brazilians*), una afirmación falsa sobre
cortesía, dos errores de IPA/ortografía, enunciados rotos y claves que
contradecían la regla enseñada.

## 5. Decisiones y límites conocidos

- **Formato de exámenes:** el módulo TOEFL asume el iBT mejorado (Reading y
  Listening adaptativos; Writing email + discusión; Speaking listen-and-repeat +
  interview). Si el examen objetivo es la versión anterior, hay que ajustar 4 clases.
- **Revisión docente:** A1 está revisado completo; A2 se revisó al cerrar. B1, B2,
  C1, específicos y negocios tienen QA automático limpio (0 avisos, 0
  bloqueantes) pero no revisión docente adicional. Es el siguiente trabajo, no
  contenido faltante.
- **Autoevaluación vs práctica:** en parte de A1 el quiz repite ítems del bloque C
  de la práctica. No es un error, pero reduce el valor de recuperación; corregirlo
  exige reescribir ~270 ítems y quedó documentado como mejora pendiente.
- **Hojas de referencia:** las 10 están creadas (`reference/`), con 120 verbos
  irregulares, 120 phrasal verbs, 60 false friends y las tablas de sonidos,
  tiempos, preposiciones, conectores, frases, escritura y vocabulario técnico.
- **Referencias:** las hojas de `reference/` son de consulta; se generan aparte del
  temario y no sustituyen una clase.
- **Audio:** las clases de pronunciación indican cómo practicar, pero no incluyen
  audio propio; se apoyan en Cambridge/BBC/YouGlish enlazados.

## 6. Cómo estudiarlo

1. Lee `MISSION.md` y `PLAN.md`.
2. Abre `lessons/index.html` y empieza por A1·01·01.
3. Por clase: quiz → guía → práctica → notas.
4. Cierra cada nivel cuando puedas explicar sus estructuras sin mirar.
