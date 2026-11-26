# Machine learning, deep learning y NLP · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para inteligencia artificial
- **Clase:** 2 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Vocabulario de IA](../01-vocabulario-ia/README.md) · [Leer código en voz alta (programadores)](../../01-programadores/02-leer-codigo-en-voz-alta/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** explicar las diferencias.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Son círculos dentro de círculos, no columnas paralelas. *AI* es el campo; *machine learning* es la parte que aprende de datos; *deep learning* es la parte del ML con redes profundas. *NLP* es el campo del lenguaje, que hoy usa deep learning.

## 2. Explicación

### 2.1 Tres círculos, no tres columnas

La fórmula es *X is a type of Y*. *Machine learning is a type of AI.* *Deep learning is a type of machine learning.* La relación es de inclusión: todo deep learning es machine learning, pero no al revés. *NLP* no está dentro de DL: es un área de aplicación que estudia el lenguaje y que hoy se resuelve con modelos profundos.

| Término | Definición mínima |
|---|---|
| AI | el campo que construye sistemas que realizan tareas inteligentes. |
| ML | una parte de la IA que aprende reglas a partir de datos. |
| DL | una parte del ML basada en redes neuronales con muchas capas. |
| NLP | el campo que procesa y genera lenguaje humano. |

### 2.2 Machine learning: aprender de ejemplos

En ML no escribes la regla: das ejemplos y el algoritmo la deduce. Hay tres regímenes. *Supervised learning* usa datos con *labels*. *Unsupervised learning* busca patrones sin etiquetas. *Reinforcement learning* aprende de recompensas, no de respuestas correctas. Dentro del supervisado, *classification* predice una categoría y *regression* predice un número.

> Supervised learning uses labeled data, whereas unsupervised learning finds patterns in unlabeled data.

### 2.3 Deep learning: muchas capas

Una *neural network* encadena capas de operaciones. Es *deep* cuando tiene muchas. Cada capa transforma la representación anterior, y el modelo ajusta millones de *parameters* al entrenar. La arquitectura *transformer* domina el campo desde 2017 y sostiene a los *large language models*. *Fine-tuning* adapta un modelo ya entrenado a una tarea concreta.

### 2.4 NLP: el campo del lenguaje

*Natural language processing* cubre tareas como traducción, resumen, clasificación de textos y generación. Un modelo parte el texto en *tokens* y aprende a predecir el siguiente. Un *large language model* es un modelo de lenguaje con muchos parámetros, entrenado con grandes cantidades de texto. NLP usa DL, pero no es sinónimo: también incluye reglas y evaluación.

### Contraste con el español

"Red neuronal" se dice *neural network*, no *neuronal network*: *neural* es el adjetivo inglés. "Procesamiento de lenguaje natural" invierte el orden: *natural language processing*. "Consiste en" casi siempre es *consists of*, no *consists in*. Y "está basado en" es *is based on*, con *on*, no *in*.

## 3. Ejemplos

1. **Machine learning is a type of AI that learns patterns from data.** — *El machine learning es un tipo de IA que aprende patrones de los datos.* — definición con type of.
2. **Deep learning is a type of machine learning based on neural networks.** — *El deep learning es un tipo de machine learning basado en redes neuronales.* — inclusión.
3. **Natural language processing helps computers understand and generate human language.** — *El procesamiento de lenguaje natural ayuda a los ordenadores a entender y generar lenguaje humano.* — definición de NLP.
4. **Supervised learning uses labeled data, whereas unsupervised learning does not.** — *El aprendizaje supervisado usa datos etiquetados, mientras que el no supervisado no.* — whereas.
5. **Classification predicts a category; regression predicts a number.** — *La clasificación predice una categoría; la regresión, un número.* — dos tareas.
6. **Reinforcement learning learns from rewards rather than labels.** — *El aprendizaje por refuerzo aprende de recompensas en vez de etiquetas.* — rather than.
7. **Transformers are the architecture behind most large language models.** — *Los transformers son la arquitectura detrás de la mayoría de los grandes modelos de lenguaje.* — arquitectura.
8. **BERT is an encoder-only model; GPT is a decoder-only model.** — *BERT es un modelo solo de codificador; GPT es solo de decodificador.* — dos familias.
9. **Fine-tuning adapts a pre-trained model to a specific task.** — *El ajuste fino adapta un modelo preentrenado a una tarea concreta.* — fine-tuning.
10. **A language model predicts the next token in a sequence.** — *Un modelo de lenguaje predice el siguiente token de una secuencia.* — objetivo del entrenamiento.

**Guion modelo (60 s).** *Machine learning is a type of AI that learns from data. Deep learning is a type of machine learning based on neural networks with many layers. NLP is the field of human language, and today it uses transformers and large language models. Classification predicts a category, whereas regression predicts a number.*

## 4. Errores típicos de hispanohablantes

1. ✗ *Deep learning is a machine learning.* · ✓ **Deep learning is a type of machine learning.** — falta *a type of*.
2. ✗ *It is a neuronal network.* · ✓ **It is a neural network.** — *neural*, no *neuronal*.
3. ✗ *NLP studies the language.* · ✓ **NLP studies human language.** — el artículo genérico no se usa.
4. ✗ *The method consists in training a model.* · ✓ **The method consists of training a model.** — *consist of*.
5. ✗ *Machine learning is based in data.* · ✓ **Machine learning is based on data.** — *based on*.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| machine learning | /məˈʃiːn ˈlɜːnɪŋ/ | aprendizaje automático | aprende de datos. |
| deep learning | /diːp ˈlɜːnɪŋ/ | aprendizaje profundo | ML con muchas capas. |
| neural network | /ˈnjʊərəl ˈnetwɜːk/ | red neuronal | *neural*, no *neuronal*. |
| supervised | /ˈsuːpəvaɪzd/ | supervisado | con etiquetas. |
| unsupervised | /ˌʌnˈsuːpəvaɪzd/ | no supervisado | sin etiquetas. |
| reinforcement | /ˌriːɪnˈfɔːsmənt/ | refuerzo | aprende de recompensas. |
| classification | /ˌklæsɪfɪˈkeɪʃn/ | clasificación | predice una categoría. |
| regression | /rɪˈɡreʃn/ | regresión | predice un número. |
| natural language processing | /ˌnætʃrəl ˈlæŋɡwɪdʒ ˈprəʊsesɪŋ/ | procesamiento de lenguaje natural | campo del lenguaje. |
| transformer | /trænsˈfɔːmə/ | transformer | arquitectura dominante. |
| large language model | /lɑːdʒ ˈlæŋɡwɪdʒ ˈmɒdl/ | gran modelo de lenguaje | muchos parámetros. |
| fine-tuning | /ˌfaɪn ˈtjuːnɪŋ/ | ajuste fino | adaptar un modelo entrenado. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA y uso de *neural*, *supervised* y *regression*.
- [YouGlish](https://youglish.com/) — escucha *machine learning* y *natural language processing* en charlas.
- [Academic Word List (Coxhead)](https://www.wgtn.ac.nz/lals/resources/academicwordlist) — vocabulario académico para definir y contrastar.
- [Purdue OWL](https://owl.purdue.edu/) — definiciones y contraste con *whereas* en escritura técnica.
