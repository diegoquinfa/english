# Especificación de contenido de una clase

Cada clase es una carpeta con **cinco archivos**, pero solo **dos se escriben a
mano**: `guide.md` y `practice.md`. `lesson.html` se genera; `README.md` y
`notes.md` ya existen.

```text
NN-slug/
├── README.md      índice y ruta de estudio (solo cambias el Estado)
├── guide.md       conocimiento: reglas, ejemplos, errores, vocabulario, fuentes
├── practice.md    habilidad: diagnóstico, ejercicios, autoevaluación, producción
├── lesson.html    GENERADO desde guide.md + practice.md (no lo escribas a mano)
└── notes.md       apuntes del estudiante (no se toca)
```

## Reglas duras

1. **Idioma:** explicaciones, consignas y títulos en español neutro; ejemplos,
   vocabulario, ejercicios y textos modelo en inglés natural.
2. **Una clase = una cosa.** Dos objetivos ⇒ dos clases. Menos de 30 minutos ⇒
   se fusiona.
3. **Contraste con el español obligatorio** en la explicación (his/her, do/does,
   in/on/at, ser/estar, artículos genéricos).
4. **Nada inventado.** Reglas estándar; ante duda, simplifica a lo indiscutible.
5. **IPA** entre barras, británico por defecto; nota si el americano difiere.
6. **Ejercicios resolubles con la clase:** nada de vocabulario ausente.
7. **Sin duplicar** otra clase: enlázala y enseña solo el ángulo nuevo.
8. **Respuestas ocultas** en `<details>` dentro de los `.md`.

## Límites de carga cognitiva (obligatorios)

El estudiante sostiene **4±1 ideas nuevas** a la vez. Justificación en
`tools/PEDAGOGY.md`.

| Métrica | Límite |
|---|---:|
| Palabras de la explicación (guía §2) | 700 |
| Vocabulario en la guía | 10–15 (referencia; la lección mostrará 8) |
| Ejemplos | 10 |
| Errores ✗/✓ | 5 |
| Ítems por bloque A/B/C | 5 |
| Preguntas de autoevaluación | 8, opciones de longitud parecida |
| Frase media | ≤ 26 palabras |
| Práctica / teoría | ≥ 0.45 |

Si no cabe: **divide la clase** o mueve detalle a `reference/`. No recortes
explicación necesaria ni práctica.

## `guide.md` — el conocimiento

Encabezado (nivel, curso, clase):

```md
- **Nivel:** …
- **Curso:** …
- **Clase:** n de m
```

Secciones:

```md
## 1. La idea en 60 segundos
Dos o tres frases: el modelo mental mínimo. Sin tablas.

## 2. Explicación
Subsecciones `### 2.1`, `### 2.2`… con tablas cuando ayuden.
Cierra con un apartado **Contraste con el español**.
Máximo ~700 palabras.

## 3. Ejemplos
Diez ejemplos numerados: inglés — traducción — nota breve.
Varía persona, tiempo y contexto.

## 4. Errores típicos de hispanohablantes
Cinco pares ✗ / ✓ con una línea de explicación.

## 5. Vocabulario y expresiones
Tabla `| Inglés | IPA | Español | Nota |` con 10–15 entradas, todas usadas
en la clase.

## Fuentes
2–4 enlaces de RESOURCES.md con una línea de para qué sirven.
```

Extensión: 90–150 líneas. Sin navegación al final (la pone el generador).

## `practice.md` — la habilidad

```md
## 0. Diagnóstico: ¿ya lo sabes?
Tres preguntas.
<details><summary>Respuestas del diagnóstico</summary>
1. ...
</details>

## 6. Práctica guiada
- **A. Completa** (5 ítems)
- **B. Transforma** (5 ítems)
- **C. Elige la opción correcta** (5 ítems)

<details><summary>Respuestas</summary>
A1. … · A2. … (una línea por bloque)
</details>

## 7. Autoevaluación
Ocho MCQ, una línea por pregunta:
1. Enunciado — a) opción · b) opción · c) opción · d) opción

<details><summary>Respuestas y por qué</summary>
1. b) opción — explicación de una línea.
</details>

## 8. Producción libre
Escritura (80–120 palabras), oral (60 s) y checklist.

## 9. Preguntas para tu tutor IA
Cinco prompts en inglés, copiables.

## 10. Repaso espaciado
Mañana / en una semana / en un mes.
```

**Formato del MCQ (crítico):** el generador lo parsea. Debe ser exactamente
`N. Enunciado — a) … · b) … · c) … · d) …` y las respuestas
`N. letra) texto — explicación`. Si el formato falla, la lección sale sin quiz.

## `lesson.html` — generado

No lo escribas ni lo edites a mano. Después de `guide.md` y `practice.md`:

```bash
python3 tools/render_lesson.py <ruta-de-la-clase>
```

El generador toma la idea, las primeras ~520 palabras de la explicación, 5
ejemplos, 8 palabras y los 8 quizzes. Así la lección queda por debajo de 900
palabras y siempre funciona.

## `README.md` y `notes.md`

- `README.md`: cambia `- **Estado:** pendiente` por `- **Estado:** escrita`.
  No dupliques contenido.
- `notes.md`: no se toca.

## Entrega (checklist)

```bash
python3 tools/render_lesson.py <ruta>     # genera lesson.html
python3 tools/qa.py --batch <id>          # 0 bloqueantes y sin avisos nuevos
python3 tools/test_quiz.py                # el quiz responde
```

Responde con: clases escritas, resultado de los tres comandos y dudas.

## Criterios de calidad (los revisa un QA distinto del autor)

- ¿Se puede estudiar sin conexión y sin otro material?
- ¿Diagnóstico, práctica y autoevaluación miden lo que enseña la clase?
- ¿Hay alguna afirmación gramatical dudosa o falsa?
- ¿Hay ejemplos antinaturales o traducciones literales?
- ¿La IPA es correcta?
- ¿La clase se distingue de sus vecinas?
- ¿Cabe en 35–45 minutos de trabajo real?
