# Code review: pedir y recibir feedback · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para programadores
- **Clase:** 4 de 8
- **Estado:** escrita
- **Prerrequisitos:** [Daily standup en inglés (programadores)](../03-daily-standup/README.md) · [Dar opinión (B1)](../../../03-b1-intermedio/10-conversacion/01-dar-opinion/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** escribir comentarios claros y amables.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Un buen comentario de revisión tiene tres partes: qué ves, por qué importa y qué propones. La cortesía va en la forma (preguntas y modales), no en esconder el problema. Etiqueta la severidad para que el autor sepa qué es obligatorio y qué es un detalle.

## 2. Explicación

### 2.1 Observación, razón y acción

Un comentario útil no dice "this is wrong". Dice qué pasa, qué consecuencia tiene y qué hacer.

> This could throw a null pointer if `user` is undefined. Should we add a guard?

La observación es el fallo, la razón es el null pointer y la acción es la pregunta final. Si falta una de las tres, el autor tiene que adivinar.

### 2.2 Etiquetas de severidad

Los equipos usan prefijos para ordenar la revisión. *Nit* es un detalle de estilo. *Suggestion* es una mejora opcional. *Question* pide información. *Blocking* debe resolverse antes del merge. *Praise* reconoce algo bien hecho.

| Etiqueta | Uso |
|---|---|
| nit | estilo menor, no bloquea. |
| suggestion | mejora posible. |
| question | falta contexto. |
| blocking | obligatorio antes del merge. |
| praise | refuerzo positivo. |

### 2.3 Cortesía sin ambigüedad

Suaviza con modales y preguntas: *could*, *would*, *should we*, *what do you think*. Pero no difumines el problema: *This query runs inside a loop, so it may be slow* es cortés y concreto. *Maybe it is bad* no ayuda a nadie.

Evita acusar a la persona. Habla del código o del equipo: *this duplicates the logic*, no *you duplicated the logic*.

### 2.4 Pedir y recibir

Para pedir revisión: *Could you review my PR when you have a moment?* Para agradecer: *Good catch, fixed.* Para discutir: *I see your point, but this changes the public API. Can we discuss it offline?* Y para cerrar: *Approved, thanks for the quick fix.*

### Contraste con el español

El español técnico tiende al imperativo directo: "cambia esto", "está mal". El inglés de revisión usa pregunta y modal: *Could we change this?* También el español dice "subir el cambio"; el inglés dice *push the change*. "Aprobar el PR" es *approve the PR*, y "pedir cambios" es *request changes*.

## 3. Ejemplos

1. **nit: we can rename `data` to `userData` for clarity.** — *nit: podemos renombrar `data` a `userData` por claridad.* — detalle de estilo.
2. **This could throw a null pointer if `user` is undefined. Should we add a guard?** — *Esto podría lanzar un null pointer si `user` no está definido. ¿Añadimos una comprobación?* — observación, razón y acción.
3. **Question: is this endpoint public or behind auth?** — *Pregunta: ¿este endpoint es público o requiere autenticación?* — pide contexto.
4. **Blocking: this query runs inside a loop, so it is O(n²). Can we batch it?** — *Bloqueante: esta consulta corre dentro de un bucle, así que es O(n²). ¿Podemos agruparla?* — obligatorio.
5. **Nice catch on the edge case — the test covers it well.** — *Buen hallazgo con el caso límite; la prueba lo cubre bien.* — elogio concreto.
6. **Suggestion: we could extract this into a helper. What do you think?** — *Sugerencia: podríamos extraer esto a un helper. ¿Qué opinas?* — mejora opcional.
7. **Could you add a test for the empty list?** — *¿Podrías añadir una prueba para la lista vacía?* — petición cortés.
8. **I see your point, but this changes the public API. Let's discuss offline.** — *Entiendo tu punto, pero esto cambia la API pública. Hablemos fuera del hilo.* — desacuerdo respetuoso.
9. **Good catch, I'll push a fix in a minute.** — *Buen hallazgo, subo un arreglo en un minuto.* — respuesta a feedback.
10. **Approved — thanks for the quick fix.** — *Aprobado, gracias por el arreglo rápido.* — cierre de revisión.

**Guion modelo (60 s).** *I left three comments on your PR. One is a nit about naming. One is a suggestion to extract a helper. One is blocking: the query runs inside a loop and may be slow. Could you batch it? Everything else looks good.*

## 4. Errores típicos de hispanohablantes

1. ✗ *This is wrong.* · ✓ **This could fail when the list is empty. Can we add a check?** — observación, razón y acción.
2. ✗ *You don't understand the requirement.* · ✓ **I think this misses the requirement; could we check the ticket together?** — sin atacar a la persona.
3. ✗ *Maybe it is bad.* · ✓ **This query runs inside a loop, so it may be slow.** — concreto, no vago.
4. ✗ *I request changes because the code is ugly.* · ✓ **Blocking: this duplicates the validation logic; can we reuse the helper?** — motivo técnico.
5. ✗ *Please do a fix of this.* · ✓ **Could you fix this before we merge?** — petición directa y cortés.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| review | /rɪˈvjuː/ | revisión | leer código de otro. |
| comment | /ˈkɒment/ | comentario | observación en el PR. |
| approve | /əˈpruːv/ | aprobar | dar el visto bueno. |
| request changes | /rɪˈkwest ˈtʃeɪndʒɪz/ | pedir cambios | bloquea el merge. |
| nit | /nɪt/ | detalle menor | estilo, no bloquea. |
| suggestion | /səˈdʒestʃən/ | sugerencia | mejora opcional. |
| blocking | /ˈblɒkɪŋ/ | bloqueante | obligatorio antes del merge. |
| praise | /preɪz/ | elogio | reconoce lo bien hecho. |
| refactor | /ˌriːˈfæktə/ | refactorizar | mejorar sin cambiar comportamiento. |
| edge case | /ˈedʒ keɪs/ | caso límite | entrada extrema. |
| test coverage | /ˈtest ˌkʌvərɪdʒ/ | cobertura de pruebas | qué código se prueba. |
| merge | /mɜːdʒ/ | fusionar | unir el PR a main. |
| pull request | /ˌpʊl rɪˈkwest/ | solicitud de fusión | propuesta de cambio. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA de *approve*, *suggestion* y *praise*.
- [English Grammar Today (Cambridge)](https://dictionary.cambridge.org/grammar/british-grammar/) — modales para suavizar peticiones.
- [YouGlish](https://youglish.com/) — escucha *blocking* y *nit* en revisiones reales.
- [BBC Learning English](https://www.bbc.co.uk/learningenglish/) — cortesía y turnos de palabra.
