# Entrevista técnica en inglés · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para programadores
- **Clase:** 6 de 8
- **Estado:** escrita
- **Prerrequisitos:** [Documentación técnica (programadores)](../05-documentacion-tecnica/README.md) · [Entrevista de trabajo básica (B1)](../../../03-b1-intermedio/10-conversacion/10-entrevista-basica/README.md)
- **Tiempo estimado:** 45 min

> **Al terminar esta clase deberías poder:** explicar tu experiencia y resolver en voz alta.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

En una entrevista técnica no evalúan solo tu solución: evalúan cómo piensas. Resuelve en voz alta con cuatro movimientos: reformula, propón, implementa y comprueba. Y cuando expliques tu experiencia, usa un caso concreto con números y una decisión técnica.

## 2. Explicación

### 2.1 Los cuatro movimientos

Un live coding tiene un orden que puedes ensayar. Primero *restate* el problema con tus palabras. Después propón un *approach*. Luego *implement* mientras narras. Al final *test* y di la *complexity*.

> Let me restate the problem. One approach would be a hash map. Let me walk you through the code. The runtime is O(n).

Si te quedas en silencio, el entrevistador no sabe si estás pensando o perdido. Habla.

### 2.2 Clarificar antes de codificar

No empieces a escribir sin preguntar. Reformula y pide los límites: *Are there duplicate values? How large can the input be? Should I handle an empty list?* Una pregunta buena demuestra criterio; una suposición silenciosa demuestra prisa.

### 2.3 Complejidad y trade-offs

Nombra el coste con la notación estándar: *The time complexity is O(n²)*, *This uses O(1) extra space*. Y explica la decisión: *The trade-off is extra memory for a faster lookup.* No digas *the complexity is very big*: di el orden exacto.

### 2.4 Experiencia con evidencia

Para describir tu experiencia, usa un proyecto, una cifra y una razón. *In my last project, I built a REST API that handled ten thousand requests per day. I chose Postgres because the data was relational and we needed transactions.* Eso es más fuerte que *I am good at backend*.

Para el *tell me about yourself* y el método STAR, usa el curso [Entrevistas técnicas](../../04-entrevistas-tecnicas/README.md); aquí el foco es resolver en voz alta.

### Contraste con el español

El español dice "yo haría" y "más o menos funciona". El inglés técnico pide *I would* y un resultado concreto. "Soy bueno en" es *I'm good at* más sustantivo o verbo en *-ing*, nunca *good in*. Y "te explico" se dice *let me walk you through*, no *I explain you*.

## 3. Ejemplos

1. **Let me restate the problem: given a list of numbers, return the two that add up to the target.** — *Déjame reformular el problema: dada una lista de números, devuelve los dos que suman el objetivo.* — reformular.
2. **Are there duplicate values in the input?** — *¿Hay valores duplicados en la entrada?* — clarificar.
3. **One approach would be a brute-force search with two loops.** — *Un enfoque sería una búsqueda de fuerza bruta con dos bucles.* — proponer.
4. **That gives O(n²) time; can we do better?** — *Eso da tiempo O(n²); ¿podemos mejorarlo?* — complejidad.
5. **We can use a hash map to store seen values, so the runtime is O(n).** — *Podemos usar un mapa hash para guardar los valores vistos, así el tiempo de ejecución es O(n).* — optimizar.
6. **Let me walk you through the code.** — *Déjame guiarte por el código.* — narrar.
7. **This edge case is an empty list; the function should return null.** — *Este caso límite es una lista vacía; la función debería devolver null.* — caso límite.
8. **The trade-off is extra memory for a faster lookup.** — *La compensación es memoria extra por una búsqueda más rápida.* — compensación.
9. **In my last project, I built a REST API that handled ten thousand requests per day.** — *En mi último proyecto, construí una API REST que manejaba diez mil peticiones al día.* — experiencia con cifras.
10. **I chose Postgres because the data was relational and we needed transactions.** — *Elegí Postgres porque los datos eran relacionales y necesitábamos transacciones.* — decisión con razón.

**Guion modelo (60 s).** *Let me restate the problem. One approach is a hash map: for each number, we check whether the target minus that number is already in the map. That gives O(n) time and O(n) space. The trade-off is memory for speed. Let me walk you through the code.*

## 4. Errores típicos de hispanohablantes

1. ✗ *I am good in backend.* · ✓ **I'm good at backend development.** — *good at* más sustantivo.
2. ✗ *I would to use a hash map.* · ✓ **I would use a hash map.** — *would* más verbo base.
3. ✗ *The complexity is very big.* · ✓ **The time complexity is O(n²).** — di el orden exacto.
4. ✗ *I explain you my solution.* · ✓ **Let me walk you through my solution.** — *walk through*.
5. ✗ *More or less, it works.* · ✓ **It works for the main cases, but not for empty input.** — concreción.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| approach | /əˈprəʊtʃ/ | enfoque | plan para resolver. |
| brute force | /ˌbruːt ˈfɔːs/ | fuerza bruta | probar todo. |
| optimize | /ˈɒptɪmaɪz/ | optimizar | mejorar el coste. |
| complexity | /kəmˈpleksəti/ | complejidad | orden del coste. |
| edge case | /ˈedʒ keɪs/ | caso límite | entrada extrema. |
| trade-off | /ˈtreɪdɒf/ | compensación | ganar algo perdiendo otro. |
| implement | /ˈɪmplɪment/ | implementar | escribir la solución. |
| traverse | /trəˈvɜːs/ | recorrer | pasar por cada elemento. |
| runtime | /ˈrʌntaɪm/ | tiempo de ejecución | coste al ejecutar. |
| constraint | /kənˈstreɪnt/ | restricción | límite del problema. |
| clarify | /ˈklærəfaɪ/ | aclarar | pedir detalles. |
| solution | /səˈluːʃn/ | solución | respuesta al problema. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA de *approach*, *complexity* y *constraint*.
- [YouGlish](https://youglish.com/) — escucha *trade-off* y *edge case* en charlas técnicas.
- [BBC Learning English](https://www.bbc.co.uk/learningenglish/) — describir procesos y decisiones.
- [English Grammar Today (Cambridge)](https://dictionary.cambridge.org/grammar/british-grammar/) — modales *would* y *could* para proponer.
