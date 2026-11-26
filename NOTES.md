# Notas de trabajo

Preferencias y decisiones que gobiernan cómo se escribe esta guía.

## Cómo quiero estudiar

- Explicaciones en español; ejemplos, vocabulario y ejercicios en inglés.
- Cada clase debe poder completarse en 30–45 minutos.
- Nada de clases vacías: si una clase no da para contenido real, se fusiona o se elimina.
- Una cosa por clase: un tema, una habilidad, una victoria tangible.
- Los contrastes con el español son obligatorios (his/her, in/on/at, do/does, ser/estar).

## Carga cognitiva (lo que manda sobre todo lo demás)

- **Una idea nueva a la vez.** Si la clase necesita dos objetivos, son dos clases.
- **Máximo 10–12 palabras nuevas activas** por sesión; el resto va a referencia.
- **Primero intentar, después leer.** El diagnóstico y el quiz van antes de la guía.
- **Teoría suficiente para practicar sin adivinar; práctica suficiente para fijar.**
  Si la práctica ocupa menos de la mitad que la teoría, la clase está desequilibrada.
- **La lección no es la guía.** `lesson.html` se estudia una vez; `guide.md` se
  consulta toda la vida. Si la lección pesa más de 900 palabras, algo sobra.
- **Dividir antes que comprimir.** Si no cabe en 45 minutos, se parte la clase;
  no se recorta la explicación ni la práctica.
- Umbrales concretos y su justificación: `tools/PEDAGOGY.md`.
- Toda clase se valida con `python3 tools/qa.py --batch <id>` antes de darla por escrita.


## Formato

- Markdown para el temario; HTML solo para lecciones interactivas y hojas de referencia.
- Las respuestas siempre dentro de `<details>` para no spoilear.
- IPA en el vocabulario (RP británico por defecto, con nota si la variante americana difiere).
- Cada clase termina con preguntas listas para pegarle a un tutor IA.

## Orden de estudio

- Empezar por A1 aunque el nivel percibido sea B1: es un repaso con huecos incluidos.
- Si una clase resulta trivial, hacer el diagnóstico y saltar solo si sale perfecto.
- Repaso espaciado: 1 día, 1 semana, 1 mes (indicado en cada clase).

## Reglas para agentes

- No inventar reglas ni excepciones: si hay duda, consultar `RESOURCES.md`.
- No duplicar temas entre clases: referenciar la clase canónica.
- Los ejercicios deben poder resolverse con lo explicado en esa misma clase.
- Mantener el encabezado de la clase (`Nivel`, `Curso`, `Clase`, `Estado`).
