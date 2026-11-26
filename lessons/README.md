# Lecciones interactivas

Cada clase del temario tiene su propia lección HTML con quiz de corrección
inmediata. No hay que buscarlas a mano: abre el índice.

- [Índice navegable y filtrable de las 428 lecciones](index.html)

## Cómo funciona

- Cada `lesson.html` es autocontenido y usa `../assets/lesson.css` y
  `../assets/quiz.js`.
- El quiz se corrige al instante: marca la correcta, explica por qué y suma el
  marcador. Sin JavaScript, la lección sigue siendo legible.
- La lección se genera desde `guide.md` y `practice.md` con
  `python3 tools/render_lesson.py <carpeta>`. No se edita a mano.

## Qué hay en una lección

1. Objetivo de la clase.
2. La idea en 60 segundos.
3. La explicación (recortada a la sesión; el detalle vive en la guía).
4. Cinco ejemplos.
5. Ocho palabras de vocabulario.
6. Ocho preguntas de autoevaluación.
7. Fuente principal y enlace a la práctica completa.

## Prueba

`python3 tools/test_quiz.py` verifica en Chromium que un clic corrige y que el
marcador avanza.
