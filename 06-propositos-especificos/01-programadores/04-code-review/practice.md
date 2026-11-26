# Code review: pedir y recibir feedback · práctica

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para programadores
- **Clase:** 4 de 8
- **Estado:** escrita
- **Prerrequisitos:** [Daily standup en inglés (programadores)](../03-daily-standup/README.md) · [Dar opinión (B1)](../../../03-b1-intermedio/10-conversacion/01-dar-opinion/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** escribir comentarios claros y amables.

> Ejercicios y autoevaluación. La explicación está en [guide.md](guide.md) y la lección en [lesson.html](lesson.html).

## 0. Diagnóstico: ¿ya lo sabes?

1. ¿Qué tres partes tiene un comentario útil?
2. ¿Qué etiqueta marca algo obligatorio antes del merge?
3. ¿Cómo se suaviza una petición en inglés?

<details><summary>Respuestas del diagnóstico</summary>

1. Observación, razón y acción.
2. *Blocking*.
3. Con un modal o una pregunta: *Could you…?*, *Should we…?*

</details>

## 6. Práctica guiada

**A. Etiqueta cada comentario: nit, question, blocking, suggestion, praise.**

1. "___: rename `x` to `index`."
2. "___: is this endpoint public or behind auth?"
3. "___: this loop is O(n²); can we batch the query?"
4. "___: we could extract this into a helper."
5. "___: great test for the empty case."

**B. Reescribe el comentario: claro y amable.**

1. *This is wrong.*
2. *You don't understand the requirement.*
3. *Maybe it is bad.*
4. *The code is ugly.*
5. *Do a fix of this.*

**C. Elige la opción correcta.**

1. "___: rename `x` to `index`." — a) Blocking · b) Nit · c) Question · d) Praise
2. "___: this must be fixed before merge." — a) Nit · b) Suggestion · c) Blocking · d) Praise
3. "This ___ throw a null pointer." — a) could · b) can to · c) maybe to · d) will can
4. "___ we add a guard here?" — a) Should · b) Do · c) Are · d) Is
5. "Good ___, I'll push a fix." — a) catch · b) look · c) see · d) find

<details><summary>Respuestas</summary>

A1. nit · A2. question · A3. blocking · A4. suggestion · A5. praise
B1. This could fail when the list is empty. Can we add a check? · B2. I think this misses the requirement; could we check the ticket together? · B3. This query runs inside a loop, so it may be slow. · B4. Blocking: this duplicates the validation logic; can we reuse the helper? · B5. Could you fix this before we merge?
C1. b · C2. c · C3. a · C4. a · C5. a

</details>

## 7. Autoevaluación

1. ¿Qué tres partes tiene un buen comentario? — a) saludo, opinión, despedida · b) observación, razón, acción · c) bug, fix, test · d) autor, fecha, línea
2. ¿Qué etiqueta marca algo obligatorio antes del merge? — a) nit · b) suggestion · c) blocking · d) praise
3. "___: rename `x` to `index`." — a) Nit · b) Blocking · c) Question · d) Praise
4. ¿Cómo se suaviza una petición? — a) con un imperativo seco · b) con una pregunta o un modal · c) con mayúsculas · d) con "you"
5. "This ___ throw a null pointer." — a) could · b) can to · c) maybe to · d) will can
6. "I see your point, ___ this changes the API." — a) and · b) so · c) because · d) but
7. ¿Qué significa *nit*? — a) error grave · b) detalle menor · c) prueba · d) aprobación
8. ¿Cómo respondes a un buen comentario? — a) You are wrong. · b) No comment. · c) Good catch, fixed. · d) I ignore it.

<details><summary>Respuestas y por qué</summary>

1. b) observación, razón, acción — sin las tres, el autor adivina.
2. c) blocking — debe resolverse antes del merge.
3. a) Nit — es un detalle de estilo.
4. b) con una pregunta o un modal — *could*, *should we*.
5. a) could — modal de posibilidad.
6. d) but — contrasta dos ideas.
7. b) detalle menor — no bloquea la fusión.
8. c) Good catch, fixed. — agradece y responde.

</details>

## 8. Producción libre

- **Escritura (80–120 palabras):** escribe tres comentarios reales para un PR: un *nit*, una *suggestion* y un *blocking*. Cada uno con observación, razón y acción.
- **Oral (60 s):** explica a un compañero qué cambiaste tras una revisión y por qué.
- **Checklist:** ¿etiqueté la severidad? · ¿hablé del código y no de la persona? · ¿usé modal o pregunta? · ¿dije qué hacer?

## 9. Preguntas para tu tutor IA

1. "Turn these opinions into polite, specific review comments: [paste them]"
2. "Which label fits: nit, suggestion, question or blocking? [paste comment]"
3. "Is my review comment too direct or too vague? Improve it. [paste it]"
4. "Write a reply to this review comment that agrees and pushes a fix. [paste it]"
5. "Role-play a code review with me: you leave comments, I respond."

## 10. Repaso espaciado

- **Mañana:** deja un comentario real en un PR usando observación, razón y acción.
- **En una semana:** revisa tres comentarios tuyos y etiqueta su severidad.
- **En un mes:** pide una revisión en inglés y responde a cada comentario con *good catch* o *I see your point*.
