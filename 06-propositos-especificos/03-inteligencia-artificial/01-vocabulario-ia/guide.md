# Vocabulario de IA · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para inteligencia artificial
- **Clase:** 1 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Vocabulario técnico esencial para developers (programadores)](../../01-programadores/01-vocabulario-tecnico/README.md) · [Leer código en voz alta (programadores)](../../01-programadores/02-leer-codigo-en-voz-alta/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** nombrar modelos, datos y métricas.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Casi toda frase sobre un sistema de IA nombra tres cosas: un *model*, unos *data* y una *metric*. El modelo aprende de un dataset y se mide con una métrica sobre un test set. Si identificas esos tres sustantivos, entiendes la mitad de cualquier documentación o abstract.

## 2. Explicación

### 2.1 Modelo, datos y métrica

Un sistema de IA se describe en tres capas. El *model* es la función que transforma una entrada en una salida. Los *data* son los ejemplos con los que se entrena y se evalúa. La *metric* es el número que dice si funciona. Una frase típica de documentación: *The model is trained on a large dataset and evaluated on a test set.*

| Capa | Pregunta que responde |
|---|---|
| model | ¿Qué transforma la entrada? |
| data | ¿Con qué ejemplos aprende? |
| metric | ¿Cómo sabemos si acierta? |

### 2.2 El modelo y sus verbos

*Model* es contable: *a model*, *two models*. Los verbos que lo acompañan son fijos: *train a model*, *fine-tune a model*, *evaluate a model*, *deploy a model*. *Training* es incontable: *Training takes three hours*, nunca *trainings*. Un *pre-trained model* ya aprendió antes; *fine-tuning* lo adapta a una tarea concreta. *Inference* es usar el modelo ya entrenado para responder.

### 2.3 Los datos

*Dataset* es el conjunto completo. Dentro hay un *training set*, un *validation set* y un *test set*. Cada fila es un *example*; cada ejemplo tiene *features* (las variables de entrada) y, si es supervisado, una *label* (la respuesta correcta). *Data* es plural en escritura académica (*the data are*) y masa en habla común (*the data is*). Nunca lleva *-s*: no existe *datas*.

### 2.4 Las métricas

*Accuracy* es la proporción de aciertos sobre el total. *Precision* responde otra pregunta: de todo lo que el modelo marcó como positivo, ¿cuánto era positivo de verdad? En español ambas se llaman "precisión", pero en inglés son métricas distintas. *Recall* mide cuántos positivos reales encontró. Un *benchmark* es un conjunto estándar de pruebas; un *baseline* es el resultado de referencia que intentas superar. *Loss* es el error durante el entrenamiento.

> The model achieves 92% accuracy on the test set and outperforms the baseline.

### Contraste con el español

El español usa "precisión" para *accuracy* y para *precision*; en inglés son números distintos y confundirlos invalida un resultado. "Datos" es plural y "data" también en papers, pero en conversación se oye *data is*. "Entrenamiento" se traduce como *training*, no *entrainment*; "entrenar" es *train*, no *entraine*. Y "conjunto de datos" es *dataset*, una sola palabra.

## 3. Ejemplos

1. **We train the model on a large dataset of labeled examples.** — *Entrenamos el modelo con un gran conjunto de ejemplos etiquetados.* — train on.
2. **The dataset contains 50,000 images with one label each.** — *El conjunto contiene 50.000 imágenes con una etiqueta cada una.* — dataset y label.
3. **Training takes three hours on a single GPU.** — *El entrenamiento tarda tres horas en una sola GPU.* — training incontable.
4. **We evaluate the model on a held-out test set.** — *Evaluamos el modelo en un conjunto de prueba reservado.* — evaluate on.
5. **The model achieves 92% accuracy on the benchmark.** — *El modelo alcanza un 92 % de aciertos en el benchmark.* — accuracy.
6. **Precision is high, but recall is low.** — *La precisión es alta, pero la exhaustividad es baja.* — dos métricas distintas.
7. **Our baseline is a logistic regression classifier.** — *Nuestra referencia es un clasificador de regresión logística.* — baseline.
8. **Fine-tuning adapts a pre-trained model to a new task.** — *El ajuste fino adapta un modelo preentrenado a una tarea nueva.* — fine-tuning.
9. **Inference takes 20 milliseconds per request.** — *La inferencia tarda 20 milisegundos por petición.* — inference.
10. **The loss decreases after each epoch of training.** — *La pérdida baja tras cada época de entrenamiento.* — loss y epoch.

**Guion modelo (60 s).** *We trained a model on a dataset of 50,000 labeled examples. Training took three hours. On the test set, the model achieves 92% accuracy and beats our baseline. Inference takes 20 milliseconds, so we can deploy it behind the API.*

## 4. Errores típicos de hispanohablantes

1. ✗ *The model has a good precision.* · ✓ **The model has good accuracy.** — si hablas de aciertos, es *accuracy*; *precision* es otra métrica.
2. ✗ *We trained the model with 50,000 datas.* · ✓ **We trained the model on 50,000 examples.** — *data* no lleva *-s*; cuenta *examples*.
3. ✗ *The training are slow.* · ✓ **Training is slow.** — *training* es incontable y singular.
4. ✗ *We evaluated the model in the test set.* · ✓ **We evaluated the model on the test set.** — *evaluate on* un conjunto o benchmark.
5. ✗ *It has a 92% of accuracy.* · ✓ **It achieves 92% accuracy.** — *achieve accuracy*, sin *of*.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| model | /ˈmɒdl/ | modelo | contable: a model, two models. |
| dataset | /ˈdeɪtəset/ | conjunto de datos | una sola palabra. |
| training | /ˈtreɪnɪŋ/ | entrenamiento | incontable. |
| inference | /ˈɪnfərəns/ | inferencia | usar el modelo ya entrenado. |
| parameter | /pəˈræmɪtə/ | parámetro | valor que el modelo aprende. |
| benchmark | /ˈbentʃmɑːk/ | prueba de referencia | conjunto estándar de pruebas. |
| accuracy | /ˈækjərəsi/ | exactitud | proporción de aciertos. |
| precision | /prɪˈsɪʒn/ | precisión | positivos correctos entre los predichos. |
| baseline | /ˈbeɪslaɪn/ | referencia | resultado que intentas superar. |
| label | /ˈleɪbl/ | etiqueta | respuesta correcta de un ejemplo. |
| feature | /ˈfiːtʃə/ | variable de entrada | dato que usa el modelo. |
| metric | /ˈmetrɪk/ | métrica | número que mide el rendimiento. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA y uso de *model*, *data* y *inference*.
- [YouGlish](https://youglish.com/) — escucha *dataset*, *accuracy* y *baseline* en charlas técnicas.
- [Academic Word List (Coxhead)](https://www.wgtn.ac.nz/lals/resources/academicwordlist) — vocabulario académico de *evaluate*, *parameter* y *metric*.
- [Purdue OWL](https://owl.purdue.edu/) — definir términos con precisión en un texto técnico.
