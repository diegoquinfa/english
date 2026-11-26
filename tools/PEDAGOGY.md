# Criterios pedagógicos y de carga cognitiva

Este documento explica **por qué** el QA marca lo que marca. No son reglas de
estilo: son consecuencias de cómo aprende una persona.

## Principios que gobiernan el diseño

1. **Memoria de trabajo limitada (Sweller, Cowan).** Una persona sostiene unas
   4±1 unidades nuevas a la vez. Una clase que presenta 20 palabras nuevas no
   enseña 20: enseña 0. De ahí el límite de 8–12 ítems de vocabulario activo por
   clase y de una sola regla central.
2. **Carga extrínseca.** Todo lo que no sea el objetivo (tablas gigantes, adornos,
   terminología innecesaria, ejemplos que introducen palabras nuevas) consume
   memoria y resta aprendizaje. Se elimina.
3. **Recuperación antes que exposición (testing effect, Roediger & Karpicke).**
   El diagnóstico va antes de la explicación; el quiz, antes de repasar la guía.
   Fallar primero y luego leer produce más retención que leer y reconocer.
4. **Práctica espaciada y intercalada.** El repaso a 1 día / 1 semana / 1 mes y
   la mezcla de ítems en la práctica son deliberados: la sensación de fluidez
   engaña; la retención duradera necesita dificultad deseable.
5. **Una victoria tangible por sesión (zona de desarrollo próximo, Vygotsky).**
   Si la clase tiene dos objetivos, el estudiante no sabe cuál ganó. Si no cabe
   en 30–45 minutos, no es una clase: es un capítulo.
6. **Un solo canal de detalle.** La lección (`lesson.html`) es para estudiar; la
   guía (`guide.md`) es para consultar; la práctica es para producir. Si la
   lección repite la guía entera, ninguna de las dos cumple su función.

## Umbrales y su justificación

| Métrica | Límite | Por qué |
|---|---:|---|
| Palabras de la lección (`lesson.html`) | 900 (aviso) / 1150 (bloqueante) | 900 palabras de prosa son ~7–9 minutos de lectura atenta; con el quiz, la sesión queda en 30–45 min. Más es un capítulo, no una lección. |
| Palabras de la guía (`guide.md`) | 1400 / 1750 | Es referencia, no lectura lineal. Si crece, el detalle pertenece a `reference/`. |
| Palabras de la explicación (sección 2) | 700 | Una explicación de más de 700 palabras introduce varias ideas y rompe el chunking. |
| Vocabulario en la **lección** | 8–10 (aviso >10) / 12 (bloqueante) | La lección es la sesión: la memoria de trabajo no sostiene más de 8–10 ítems nuevos. |
| Vocabulario en la **guía** | hasta 20 | La guía es referencia: puede listar más, pero solo 8–10 son de la sesión; el resto es reconocimiento. |
| Ejemplos | 8–12 | Menos de 8 no cubre variación; más de 12 diluye la atención y desplaza la práctica. |
| Ítems de práctica A/B/C | 5 cada bloque | 15 recuperaciones es suficiente para una sesión; más cansa sin añadir retención. |
| Frase media | 26 palabras | Por encima, la sintaxis consume memoria que debería ir al contenido. |
| Densidad de negritas | 1 por 45 palabras | Si todo está destacado, nada lo está. |
| Práctica / teoría | ≥ 0.45 | Menos práctica que la mitad de la teoría indica una clase expositiva, no una clase de idioma. |
| Posición de la respuesta correcta | ≤ 4 de 8 en la misma letra | Si el patrón se repite, el estudiante acierta sin saber. |
| Longitud de opciones | ≤ 3x **dentro de cada pregunta** | La opción más larga suele ser la correcta: es una pista involuntaria. Comparar preguntas distintas no mide nada. |

## Cuándo dividir una clase (y cuándo no)

**Divide** cuando se cumple cualquiera de estas:

- Hay dos objetivos que se evaluarían por separado (p. ej. "formar el pasado" y
  "contar una anécdota").
- La explicación supera 700 palabras y no se puede comprimir sin perder precisión.
- El vocabulario nuevo pasa de 15 ítems.
- El estudiante necesitaría más de 45 minutos para completarla con provecho.

**No dividas** solo porque el archivo sea largo: una tabla de conjugación o una
lista de IPA puede ser larga y aun así ser una sola unidad. La pregunta es
*cognitive*: ¿cuántas ideas nuevas tiene que sostener el estudiante a la vez?

**Fusiona** cuando la clase no llega a 30 minutos de trabajo real o cuando dos
clases comparten la misma regla y solo cambian los ejemplos.

## Cómo revisa un docente (revisión por subagente)

El QA automático mide; la revisión docente juzga. Un revisor lee la clase completa
y responde:

1. ¿Cuál es el único objetivo? ¿Se cumple?
2. ¿El diagnóstico predice el error real de un hispanohablante?
3. ¿La explicación avanza en pasos pequeños, o salta?
4. ¿Los ejemplos son naturales y variados, o son la misma frase cinco veces?
5. ¿La práctica exige recuperar, o solo reconocer?
6. ¿La autoevaluación mide el objetivo o cosas laterales?
7. ¿Hay suficiente teoría para hacer la práctica sin adivinar?
8. ¿Hay suficiente práctica para fijar la teoría?
9. ¿Qué sobra? ¿Qué falta? ¿Se divide, se fusiona o se queda?
10. ¿Un adulto con nivel cercano a B1 partiría de cero entendería esto sin tutor?

Veredicto posible: `ok`, `ajustar` (con lista de cambios concretos), `dividir`
(con el corte propuesto) o `fusionar` (con la clase destino).
