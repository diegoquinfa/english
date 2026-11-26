# Escribir prompts en inglés · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para inteligencia artificial
- **Clase:** 4 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Vocabulario de IA](../01-vocabulario-ia/README.md) · [Documentación técnica: leer y escribir (programadores)](../../01-programadores/05-documentacion-tecnica/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** formular instrucciones claras y verificables.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Un prompt útil tiene seis piezas: rol, tarea, contexto, restricciones, formato de salida y una regla de verificación. La prueba es simple: otra persona podría comprobar si el resultado cumple cada instrucción. Si una frase no se puede verificar, no es una instrucción: es un deseo.

## 2. Explicación

### 2.1 Las seis piezas

Empieza por el *role*: *You are a senior data analyst.* Después la *task*, con un verbo en imperativo: *Summarize the report.* Añade *context*: el texto o los datos de referencia. Fija *constraints*: longitud, idioma, fuentes permitidas. Define el *output format*: viñetas, tabla o JSON. Y cierra con una regla de verificación: qué hacer si falta un dato.

| Pieza | Ejemplo |
|---|---|
| role | You are a senior data analyst. |
| task | Summarize the report below. |
| context | Use the reference text between tags. |
| constraint | Keep it under 100 words. |
| format | Return five bullet points. |
| verification | If a fact is missing, reply "not found". |

### 2.2 Imperativo, no ruego

El inglés de instrucciones usa el verbo base: *Summarize*, *Extract*, *Classify*, *Rewrite*. No necesitas *Could you please*. El imperativo es más corto y elimina la ambigüedad de si pides un favor o das una orden. Para suavizar, añade contexto, no fórmulas de cortesía: *Summarize this for a non-technical reader.*

### 2.3 Verificable frente a vago

*Be clear* no se puede comprobar. *Use three bullet points, one sentence each* sí. *Write a good summary* es un deseo; *Summarize the text in five bullet points and include one number per bullet* es una instrucción. Cada adjetivo debe convertirse en una cantidad, un formato o una condición. Si no puedes imaginar el resultado correcto, el modelo tampoco.

### 2.4 Anclar y limitar

Los modelos inventan cuando no tienen contexto. Ancla la respuesta: *Use only the information in the text below.* Limita lo que no quieres: *Do not invent citations.* Da ejemplos si el formato es nuevo: *Here are two examples of the output I expect.* Y pide incertidumbre: *If the task is ambiguous, ask one clarifying question.* Para tareas complejas, divide: primero extrae, después clasifica, después resume.

> Write clear instructions: state the task, the format and the limit.

### Contraste con el español

El español pide con rodeos ("¿podrías hacerme un resumen?"); el inglés de prompts prefiere el imperativo: *Summarize*. "Explica sobre el modelo" se traduce como *explain the model*, sin *about*, y con *to me* si hace falta. "Realiza un resumen" es *summarize*, no *make a summary*. Y "de forma clara" no es una instrucción: es un adjetivo que hay que convertir en un formato.

## 3. Ejemplos

1. **You are a senior data analyst. Summarize the report below in five bullet points.** — *Eres analista de datos sénior. Resume el informe de abajo en cinco viñetas.* — rol, tarea y formato.
2. **Extract every company name from the text and return them as a JSON list.** — *Extrae cada nombre de empresa del texto y devuélvelos como una lista JSON.* — extracción y formato.
3. **Use only the information in the reference text below.** — *Usa solo la información del texto de referencia de abajo.* — anclaje.
4. **If the text does not contain the answer, reply "not found".** — *Si el texto no contiene la respuesta, responde "not found".* — verificación.
5. **Keep the answer under 100 words.** — *Mantén la respuesta por debajo de 100 palabras.* — restricción.
6. **Think step by step before you answer.** — *Piensa paso a paso antes de responder.* — razonamiento.
7. **Here are two examples of the output I expect: ...** — *Aquí tienes dos ejemplos del resultado que espero: ...* — few-shot.
8. **Do not invent citations.** — *No inventes citas.* — prohibición.
9. **Ask me one clarifying question if the task is ambiguous.** — *Hazme una pregunta aclaratoria si la tarea es ambigua.* — aclaración.
10. **Classify each review as positive, negative or neutral.** — *Clasifica cada reseña como positiva, negativa o neutra.* — etiquetas cerradas.

**Guion modelo (60 s).** *You are a support analyst. Summarize each ticket in two sentences. Use only the ticket text. Return a table with three columns: issue, product and urgency. If the product is missing, write "unknown".*

## 4. Errores típicos de hispanohablantes

1. ✗ *Could you please to summarize this text?* · ✓ **Summarize this text.** — *please to* no existe; usa imperativo.
2. ✗ *Explain me about the model.* · ✓ **Explain the model to me.** — *explain* sin *about*.
3. ✗ *Make a summary of the article.* · ✓ **Summarize the article.** — un solo verbo.
4. ✗ *Answer in a clear way.* · ✓ **Answer in three bullet points.** — concreto y verificable.
5. ✗ *Write about AI.* · ✓ **Explain what a transformer is in two sentences.** — tarea acotada.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| prompt | /prɒmpt/ | instrucción | el texto que le das al modelo. |
| instruction | /ɪnˈstrʌkʃn/ | instrucción | una orden concreta. |
| constraint | /kənˈstreɪnt/ | restricción | límite de longitud o fuente. |
| output | /ˈaʊtpʊt/ | salida | lo que devuelve el modelo. |
| input | /ˈɪnpʊt/ | entrada | lo que recibe el modelo. |
| context | /ˈkɒntekst/ | contexto | texto o datos de referencia. |
| role | /rəʊl/ | rol | *You are a...* |
| format | /ˈfɔːmæt/ | formato | viñetas, tabla o JSON. |
| summarize | /ˈsʌməraɪz/ | resumir | un verbo, no *make a summary*. |
| classify | /ˈklæsɪfaɪ/ | clasificar | asignar una etiqueta. |
| verify | /ˈverɪfaɪ/ | verificar | comprobar contra una fuente. |
| example | /ɪɡˈzɑːmpl/ | ejemplo | few-shot: dos o tres. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA y uso de *prompt*, *constraint* y *verify*.
- [YouGlish](https://youglish.com/) — escucha *summarize* y *classify* en tutoriales técnicos.
- [Purdue OWL](https://owl.purdue.edu/) — instrucciones claras y párrafos directos.
- [English Grammar Today (Cambridge)](https://dictionary.cambridge.org/grammar/british-grammar/) — imperativo y verbos de instrucción.
