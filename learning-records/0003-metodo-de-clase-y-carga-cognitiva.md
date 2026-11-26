# Cada clase son cinco archivos y una sola idea

Decisión: separar conocimiento (`guide.md`), habilidad (`practice.md`), lección
(`lesson.html` generada) y notas del estudiante (`notes.md`), con un `README.md`
como índice. La lección se genera para garantizar que el quiz funcione y que la
sesión no pase de 900 palabras. Los umbrales (vocabulario, ejemplos, ratio
práctica/teoría) están en `tools/PEDAGOGY.md`.
Implicación: un cambio de práctica exige re-renderizar; el QA bloquea si la
lección queda desincronizada.
