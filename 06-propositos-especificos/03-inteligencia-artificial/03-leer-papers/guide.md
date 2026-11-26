# Cómo leer un paper en inglés · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para inteligencia artificial
- **Clase:** 3 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Machine learning, deep learning y NLP](../02-ml-dl-nlp/README.md) · [Documentación técnica: leer y escribir (programadores)](../../01-programadores/05-documentacion-tecnica/README.md)
- **Tiempo estimado:** 45 min

> **Al terminar esta clase deberías poder:** extraer problema, método y resultados.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Un abstract tiene cuatro casillas: problema, método, resultados e implicación. No lo leas entero: lee el abstract, las contribuciones de la introducción y las tablas. Si puedes llenar las cuatro casillas, entendiste lo esencial.

## 2. Explicación

### 2.1 Las cuatro casillas del abstract

Casi todo abstract responde cuatro preguntas en orden. ¿Qué problema o hueco existe? ¿Qué propone el autor? ¿Qué resultados obtuvo? ¿Por qué importa? Las palabras que marcan cada casilla son estables: *however* o *remains a challenge* abren el problema; *we propose* o *we introduce* abren el método; *we show* o *results* abren los resultados; *these results suggest* abre la implicación.

| Casilla | Pregunta | Señal |
|---|---|---|
| problema | ¿Qué falta? | however, remains a challenge |
| método | ¿Qué hicieron? | we propose, we introduce |
| resultados | ¿Qué obtuvieron? | we show, achieves, outperforms |
| implicación | ¿Por qué importa? | these results suggest |

### 2.2 El mapa del paper

Las secciones se repiten: *Abstract*, *Introduction*, *Related Work*, *Method*, *Experiments*, *Results*, *Discussion* y *Conclusion*. Si tienes quince minutos, lee el abstract, el último párrafo de la introducción (donde están las *contributions*) y la conclusión. Las figuras y tablas suelen contener el resultado principal. *Related Work* se puede saltar en la primera lectura.

### 2.3 Verbos y señales de la comunidad

El inglés académico usa fórmulas fijas. *We propose* presenta una idea nueva; *we show that* presenta evidencia; *our method outperforms the baseline* compara. Un *ablation study* comprueba cuánto aporta cada componente. *State of the art* significa el mejor resultado conocido. Para no exagerar, los autores usan *hedging*: *the results suggest*, *may improve*, *to the best of our knowledge*.

> We show that the proposed method outperforms the baseline by 3.2 points.

### 2.4 Leer resultados sin perderse

Un resultado útil siempre trae tres datos: el *dataset*, la *metric* y el *baseline*. Si falta uno, el número no significa nada. Busca frases como *on the test set*, *compared with* y *an improvement of*. Distingue el resultado principal de los secundarios en las tablas.

### Contraste con el español

El español académico abusa de la pasiva impersonal: "se propone", "se demuestra". El inglés prefiere *we propose* y *we show*, con sujeto explícito. "El artículo trata sobre" es *the paper is about*, no *treats about*. "Estado del arte" es *state of the art*, sin guiones cuando funciona como sustantivo. Y "limitación" del estudio es *limitation*, no *limitation of the study* traducido palabra por palabra.

## 3. Ejemplos

1. **The dominant sequence transduction models are based on complex recurrent or convolutional neural networks.** — *Los modelos dominantes de transducción de secuencias se basan en redes neuronales recurrentes o convolucionales complejas.* — problema, abstract real.
2. **We propose a new simple network architecture, the Transformer, based solely on attention mechanisms.** — *Proponemos una arquitectura de red nueva y simple, el Transformer, basada solo en mecanismos de atención.* — método.
3. **We show that the Transformer generalizes well to other tasks.** — *Mostramos que el Transformer generaliza bien a otras tareas.* — resultados.
4. **We introduce a new language representation model called BERT.** — *Presentamos un nuevo modelo de representación del lenguaje llamado BERT.* — método, abstract real.
5. **Our model outperforms the baseline by 3.2 points on the test set.** — *Nuestro modelo supera la referencia en 3,2 puntos en el conjunto de prueba.* — comparación.
6. **Ablation studies show that each component contributes to the final score.** — *Los estudios de ablación muestran que cada componente aporta a la puntuación final.* — ablación.
7. **The results suggest that the model generalizes to unseen domains.** — *Los resultados sugieren que el modelo generaliza a dominios no vistos.* — hedging.
8. **To the best of our knowledge, this is the first study on low-resource translation.** — *Hasta donde sabemos, este es el primer estudio sobre traducción de bajos recursos.* — novedad.
9. **One limitation is that the dataset contains only English news articles.** — *Una limitación es que el conjunto solo contiene noticias en inglés.* — limitación.
10. **We release the code and the pre-trained weights.** — *Publicamos el código y los pesos preentrenados.* — reproducibilidad.

**Guion modelo (60 s).** *The paper addresses slow sequence models. The authors propose the Transformer, an architecture based only on attention. On two translation benchmarks, it outperforms the baseline by more than two points. The results suggest that attention alone is enough for sequence tasks.*

## 4. Errores típicos de hispanohablantes

1. ✗ *The paper treats about transformers.* · ✓ **The paper is about transformers.** — *is about*, no *treats about*.
2. ✗ *We propose a method for to classify texts.* · ✓ **We propose a method to classify texts.** — *for to* no existe.
3. ✗ *The results are goods.* · ✓ **The results are good.** — el adjetivo no lleva *-s*.
4. ✗ *It is demonstrated that our model is better.* · ✓ **We show that our model outperforms the baseline.** — más directo y natural.
5. ✗ *The state-of-the-art of this field is old.* · ✓ **The state of the art in this field is old.** — sin guiones y con *in*.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| abstract | /ˈæbstrækt/ | resumen | las cuatro casillas. |
| paper | /ˈpeɪpə/ | artículo científico | en informática, *paper*. |
| claim | /kleɪm/ | afirmación | lo que el autor defiende. |
| gap | /ɡæp/ | hueco | lo que falta investigar. |
| baseline | /ˈbeɪslaɪn/ | referencia | resultado que se supera. |
| benchmark | /ˈbentʃmɑːk/ | prueba estándar | conjunto de evaluación. |
| ablation | /əˈbleɪʃn/ | ablación | mide el aporte de cada parte. |
| state of the art | /ˌsteɪt əv ði ˈɑːt/ | estado del arte | el mejor resultado conocido. |
| contribution | /ˌkɒntrɪˈbjuːʃn/ | contribución | lo nuevo que aporta. |
| limitation | /ˌlɪmɪˈteɪʃn/ | limitación | lo que el estudio no cubre. |
| outperform | /ˌaʊtpəˈfɔːm/ | superar | *outperform the baseline*. |
| reproduce | /ˌriːprəˈdjuːs/ | reproducir | obtener el mismo resultado. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA y uso de *abstract*, *ablation* y *outperform*.
- [YouGlish](https://youglish.com/) — escucha *state of the art* y *outperforms* en charlas.
- [Academic Word List (Coxhead)](https://www.wgtn.ac.nz/lals/resources/academicwordlist) — vocabulario académico de *contribution*, *limitation* y *reproduce*.
- [Purdue OWL](https://owl.purdue.edu/) — resumir fuentes y citar sin copiar.
