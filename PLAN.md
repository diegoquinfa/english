# Plan de estudio

## Cómo está organizado esto

- **Nivel** (carpeta `0X-...`): A1, A2, B1, B2, C1 y módulos específicos.
- **Curso** (subcarpeta): un bloque temático con objetivo propio.
- **Clase** (carpeta final): una sesión de 30–45 minutos con explicación,
  ejemplos, errores típicos, práctica, autoevaluación y tarea.

Cada clase es autosuficiente: puedes estudiarla sin conexión y sin otro material.

## Ruta recomendada

1. **A1 completo, en orden.** Aunque tu nivel percibido sea B1, aquí están los
   huecos: artículos, do/does, preposiciones, pronunciación de -s y -ed.
   Si una clase te resulta trivial, haz el diagnóstico: si sale perfecto, sáltala.
2. **A2 completo, en orden.** Aquí se arreglan los tiempos verbales y la cantidad.
3. **B1 completo.** Es el salto a hablar de verdad: narración, condicionales,
   pasiva, phrasal verbs y escritura.
4. **B2 y C1 solo si el trabajo o un examen lo piden.** Son opcionales para tu misión.
5. **Módulos específicos** cuando los necesites: entrevistas, programadores, IA.

## Una sesión típica (35 min)

| Minutos | Qué haces |
|---:|---|
| 0–5 | Diagnóstico de la clase, sin mirar la explicación. |
| 5–15 | Lees la explicación y los ejemplos. Subrayas lo que te sorprende. |
| 15–25 | Práctica guiada A, B y C. Corriges con las respuestas. |
| 25–32 | Autoevaluación de 8 preguntas. Anotas tus fallos. |
| 32–35 | Producción libre: escribes o te grabas. |

Al terminar, cambia `Estado: pendiente` por `Estado: completada` en el README de
la clase y anota en el mismo archivo (sección **Mis notas**) la fecha y qué te costó.

## Repaso espaciado

Cada clase trae su plan de repaso. Además, una regla simple:

- **Cada día:** 10 minutos de repaso del día anterior (solo diagnóstico y autoevaluación).
- **Cada semana:** repasa las clases marcadas como difíciles.
- **Cada mes:** vuelve a la autoevaluación de las clases del mes anterior.

Si fallas una pregunta de repaso, vuelve a la clase y rehaz la práctica. No
avances con un tema a medias: se acumula.

## Cómo usar un tutor IA

Cada clase termina con cinco prompts listos. Úsalos así:

1. Pídele que te haga preguntas en inglés sobre el tema (no que te explique).
2. Escríbele tu respuesta y pídele corrección con la regla, no solo la corrección.
3. Pídele tres ejemplos nuevos y tradúcelos tú antes de ver la respuesta.
4. Pídele que te ponga un ejercicio que no esté en la guía.
5. Al final, pídele un resumen de tus errores y guárdalo.

Regla de oro: **el tutor no estudia por ti**. Si el tutor escribe más que tú,
estás leyendo, no practicando.

## Cómo saber que estás listo para el siguiente nivel

- Puedes escribir de memoria, sin mirar, la estructura central del nivel
  (por ejemplo, en A1: presentarte, rutina, preguntas con do/does).
- Aciertas 7 de 8 en las autoevaluaciones del último curso del nivel.
- Puedes sostener 2 minutos de conversación sobre los temas del nivel sin cambiar
  al español.

## Progreso

El avance se mide en clases completadas, no en clases leídas. Para verlo:

```bash
grep -rl "Estado: completada" --include=README.md . | wc -l
```

## Módulos opcionales

- `04-b2-intermedio-alto` y `05-c1-avanzado`: para fluidez fina y escritura compleja.
- `06-propositos-especificos`: trabajo técnico y exámenes.
- `07-negocios`: comunicación profesional, ventas y búsqueda de empleo.
