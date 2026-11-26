# Revisión pedagógica — Propósitos específicos (5 cursos, 35 clases)

Revisión de docente distinto del autor sobre `06-propositos-especificos`:
`01-programadores` (8), `02-ciberseguridad` (6), `03-inteligencia-artificial` (6),
`04-entrevistas-tecnicas` (6) y `05-examenes` (9). Se leyeron `guide.md`,
`practice.md` y `lesson.html` de las 35 clases y se aplicó solo lo que afecta al
aprendizaje: IPA incorrecta, claves equivocadas o dobles, ejemplos que no
resuelven su propio enunciado, datos de examen falsos y explicaciones que no
sostienen la práctica. No se reescribió por estilo ni se tocó `notes.md`,
índices, otros niveles ni `reference/`.

**Balance:** 25 clases `ok`, 10 `ajustar`, 0 `dividir`, 0 `fusionar`.

**Estado previo:** las 35 lecciones estaban sincronizadas con su guía y su
práctica (render en un directorio temporal y `diff -r`: 35/35 idénticas).

**Criterio aplicado a la ambigüedad** (misma regla que en las revisiones de A1,
A2, B1, B2 y C1): un MCQ se califica solo, así que no puede admitir dos
respuestas. Cuando una opción distinta de la clave producía inglés correcto en
el mismo contexto, se acotó el enunciado o se sustituyó el distractor. Los
bloques A/B/C, que revisa un tutor, conservan más margen.

**Criterio aplicado al formato de examen:** el curso 05 describe el TOEFL iBT
posterior al 21 de enero de 2026 y el IELTS actual. Los números se contrastaron
con la tabla oficial de ETS (Reading 50 ítems/30 min; Listening 47/29; Writing
12/23; Speaking 11/8; *Build a Sentence* ×10, email 7 min, discusión 10 min;
*Listen and Repeat* ×7 y entrevista de 4 preguntas de 45 s) y con el formato
IELTS (Reading 40/60 min; Listening 4 partes/40 ítems, 10 min de traslado en
papel y 2 en ordenador; Task 1 150 palabras/20 min; Task 2 250/40; Speaking
11–14 min). Todo coincide salvo el detalle de acentos del Listening, que estaba
incompleto.

## Resumen

| Curso | Clase | Veredicto | Problema principal | Acción |
|---|---|---|---|---|
| 01-programadores | 01-vocabulario-tecnico | ok | — | sin cambios |
| 01-programadores | 02-leer-codigo-en-voz-alta | ajustar | acento de *underscore* | corregido |
| 01-programadores | 03-daily-standup | ok | — | sin cambios |
| 01-programadores | 04-code-review | ok | — | sin cambios |
| 01-programadores | 05-documentacion-tecnica | ajustar | IPA de *prerequisite* | corregido |
| 01-programadores | 06-entrevista-tecnica | ok | — | sin cambios |
| 01-programadores | 07-acronimos-tech | ok | — | sin cambios |
| 01-programadores | 08-repaso-programadores | ajustar | MCQ con tres respuestas válidas | corregido |
| 02-ciberseguridad | 01-terminos-esenciales | ok | — | sin cambios |
| 02-ciberseguridad | 02-siglas-clave | ok | — | sin cambios |
| 02-ciberseguridad | 03-cifrado | ok | — | sin cambios |
| 02-ciberseguridad | 04-politicas-y-procedimientos | ajustar | *should* era válido en el MCQ 1 | corregido |
| 02-ciberseguridad | 05-reporte-de-incidente | ajustar | MCQ 2 admitía *was*; la clave citaba un contexto ausente | corregido |
| 02-ciberseguridad | 06-mitigacion | ajustar | la clave C4 apuntaba a la opción equivocada | corregido |
| 03-inteligencia-artificial | 01-vocabulario-ia | ok | — | sin cambios |
| 03-inteligencia-artificial | 02-ml-dl-nlp | ok | — | sin cambios |
| 03-inteligencia-artificial | 03-leer-papers | ok | — | sin cambios |
| 03-inteligencia-artificial | 04-prompts-en-ingles | ajustar | *reply/answer/say* eran tres verbos válidos | corregido |
| 03-inteligencia-artificial | 05-roles-en-ia | ok | — | sin cambios |
| 03-inteligencia-artificial | 06-repaso-ia | ok | — | sin cambios |
| 04-entrevistas-tecnicas | 01-tell-me-about-yourself | ajustar | *strongest in/at* y IPA de *end-to-end* | corregido |
| 04-entrevistas-tecnicas | 02-metodo-star | ok | — | sin cambios |
| 04-entrevistas-tecnicas | 03-system-design-talk | ok | — | sin cambios |
| 04-entrevistas-tecnicas | 04-preguntas-al-entrevistador | ok | — | sin cambios |
| 04-entrevistas-tecnicas | 05-salary-expectations | ok | — | sin cambios |
| 04-entrevistas-tecnicas | 06-repaso-entrevista | ok | — | sin cambios |
| 05-examenes | 01-toefl-reading | ok | — | sin cambios |
| 05-examenes | 02-toefl-listening | ajustar | faltaba el acento neozelandés | corregido |
| 05-examenes | 03-toefl-writing | ok | — | sin cambios |
| 05-examenes | 04-toefl-speaking | ajustar | el modelo respondía «Yes, I do» a una pregunta con *what* | corregido |
| 05-examenes | 05-ielts-reading | ok | — | sin cambios |
| 05-examenes | 06-ielts-listening | ok | — | sin cambios |
| 05-examenes | 07-ielts-writing-task1 | ok | — | sin cambios |
| 05-examenes | 08-ielts-writing-task2 | ok | — | sin cambios |
| 05-examenes | 09-ielts-speaking | ok | — | sin cambios |

## Detalle

### 01/02-leer-codigo-en-voz-alta — ajustar
- **Objetivo único:** sí; pasar de símbolo a palabra y de línea a frase hablada.
- **Teoría suficiente:** sí; ocho signos con ejemplo, lectura de identificadores, fórmula *takes/returns*, *parameter* frente a *argument* y marcadores de orden.
- **Práctica suficiente:** sí; A/B/C, 8 MCQ y producción grabada.
- **Carga cognitiva:** 897 palabras de guía y 737 de lección; una destreza con dos piezas, 40 min.
- **Ejemplos:** naturales; el 6 y el 7 cambian de lenguaje (SQL, terminal) sin salir del objetivo.
- **Errores que anticipa:** *receives*, camelCase letra a letra, *low dash*, corchetes por paréntesis, argumento por parámetro.
- **Cambios concretos:**
  1. IPA de *underscore*: /ˈʌndəskɔː/ ponía el acento en la primera sílaba; el británico es /ˌʌndəˈskɔː/. Corregido.
  2. Lección regenerada.

### 01/05-documentacion-tecnica — ajustar
- **Objetivo único:** sí; leer y escribir READMEs en cinco secciones con imperativo.
- **Teoría suficiente:** sí; cinco preguntas, imperativo, palabras de aviso y contraste con el impersonal español.
- **Práctica suficiente:** sí; A/B/C, 8 MCQ y producción de tres secciones.
- **Carga cognitiva:** 872 palabras de guía y 709 de lección; un molde de cinco secciones, 40 min.
- **Ejemplos:** naturales; el 4 y el 8 cubren *deprecated* y *Warning*.
- **Errores que anticipa:** *you should*, *for to*, *requisites*, *explains about*, *it is necessary to*.
- **Cambios concretos:**
  1. IPA de *prerequisite*: /ˌpriːˈrekwəzɪt/ daba una vocal equivocada en la tercera sílaba; pasa a /ˌpriːˈrekwɪzɪt/.
  2. Lección regenerada.

### 01/08-repaso-programadores — ajustar
- **Objetivo único:** sí; sostener los cinco turnos de una reunión técnica.
- **Teoría suficiente:** sí; cinco turnos, fórmulas para pedir la palabra, aparcar, decidir y cerrar con *action items*.
- **Práctica suficiente:** sí; A/B/C, 8 MCQ y producción de *recap*.
- **Carga cognitiva:** 916 palabras de guía y 755 de lección; cinco fórmulas fijas, 45 min.
- **Ejemplos:** naturales; el 7 y el 9 fijan *action item* y *recap*.
- **Errores que anticipa:** *see me screen*, *the responsible*, *do a summary*, *agree in*, *we will see it later*.
- **Cambios concretos:**
  1. MCQ 2 («Can everyone see my ___?»): a) *display* y b) *monitor* producían inglés correcto y competían con *screen*. El ítem pasa a «Can everyone ___ my screen?» (see · look · watch · regard), con una sola respuesta.
  2. Clave y explicación del MCQ 2 actualizadas; lección regenerada.

### 02/04-politicas-y-procedimientos — ajustar
- **Objetivo único:** sí; leer y redactar una regla con modal y rol.
- **Teoría suficiente:** sí; política frente a procedimiento, escala *must/must not/should/may*, sujeto de rol, anatomía y alcance.
- **Práctica suficiente:** sí; A/B/C, 8 MCQ y tres reglas propias.
- **Carga cognitiva:** 1018 palabras de guía y 833 de lección; una escala de cuatro modales, 40 min.
- **Ejemplos:** naturales; el 1, el 3 y el 4 recorren obligación, permiso y recomendación.
- **Errores que anticipa:** *will* por obligación, *must reports*, *must to*, *can to*, *politics* por *policy*.
- **Cambios concretos:**
  1. MCQ 1 («All staff ___ report a suspected incident within one hour»): b) *should* era inglés correcto y una recomendación defendible en la misma frase. El distractor pasa a *would*, que no expresa obligación ni recomendación de política.
  2. Lección regenerada.

### 02/05-reporte-de-incidente — ajustar
- **Objetivo único:** sí; ordenar una línea de tiempo de incidente.
- **Teoría suficiente:** sí; orden del documento, pasado simple en secuencia, pasado perfecto para lo anterior, pasiva sin actor y precisión (*detected/contained/eradicated/recovered*).
- **Práctica suficiente:** sí; A/B/C, 8 MCQ y un informe breve.
- **Carga cognitiva:** 1022 palabras de guía y 847 de lección; una línea de tiempo con dos tiempos verbales, 40 min.
- **Ejemplos:** naturales; el 4 y el 6 cubren anterioridad y cierre pasivo.
- **Errores que anticipa:** *in 14 March*, *two days ago from detection*, *after* como conector, *access to*, *evidences*.
- **Cambios concretos:**
  1. MCQ 2 («The account ___ compromised two days earlier»): a) *was* era correcto como pasado simple suelto, y la explicación («anterior a la detección») aludía a un contexto que el enunciado no daba. Ahora «By the time the SOC opened the ticket, the account ___ compromised two days earlier», donde solo *had been* marca la anterioridad.
  2. Lección regenerada.

### 02/06-mitigacion — ajustar
- **Objetivo único:** sí; proponer medidas con verbo y estructura correctos.
- **Teoría suficiente:** sí; mitigar/remediar/contener, *recommend* + gerundio, tres capas de control, mínimo privilegio y riesgo residual.
- **Práctica suficiente:** sí; A/B/C, 8 MCQ y un plan con dueño y fecha.
- **Carga cognitiva:** 1014 palabras de guía y 828 de lección; una propuesta con tres capas, 40 min.
- **Ejemplos:** naturales; el 7 y el 8 separan mitigar de eliminar y cierran con riesgo residual.
- **Errores que anticipa:** *recommend to*, *mitigates the vulnerability*, *sensible data*, *should to segment*, *repair a system*.
- **Cambios concretos:**
  1. La clave del bloque C decía «C4. a» (*Harden*) cuando el enunciado «___: read-only access for interns» pide *Least privilege* (opción b). Corregida a «C4. b». Era el único error de clave del lote.
  2. Lección regenerada.

### 03/04-prompts-en-ingles — ajustar
- **Objetivo único:** sí; convertir una petición en instrucción verificable.
- **Teoría suficiente:** sí; seis piezas del prompt, imperativo, verificable frente a vago, anclaje y división de tareas.
- **Práctica suficiente:** sí; A/B/C, 8 MCQ y un prompt completo.
- **Carga cognitiva:** 1010 palabras de guía y 878 de lección; un molde de seis piezas, 40 min.
- **Ejemplos:** naturales; el 1 y el 4 combinan rol, formato y regla de verificación.
- **Errores que anticipa:** *please to*, *explain me about*, *make a summary*, *in a clear way*, *write about AI*.
- **Cambios concretos:**
  1. MCQ 6 («If the answer is missing, ___ 'not found'»): *reply*, *answer* y *say* producían inglés correcto. Pasa a preguntar por la pieza del modelo: «If the fact is missing, reply 'not found'» es una regla de verificación.
  2. C4 conserva el hueco, pero los distractores *answer* y *say* pasan a *speak* y *talk*, que no aceptan el estilo directo.
  3. Clave y explicación del MCQ 6 actualizadas; lección regenerada.

### 04/01-tell-me-about-yourself — ajustar
- **Objetivo único:** sí; montar un pitch de 90 segundos en cuatro bloques.
- **Teoría suficiente:** sí; bloques con tiempos, tiempo verbal por bloque, prueba con cifra y cierre con el puesto.
- **Práctica suficiente:** sí; A/B/C, 8 MCQ y pitch grabado.
- **Carga cognitiva:** 1097 palabras de guía y 877 de lección; cuatro bloques y un reparto de reloj, 40 min.
- **Ejemplos:** naturales; el 4 y el 5 muestran logro con cifra.
- **Errores que anticipa:** profesión sin artículo, *since* con presente simple, *experience like*, *principally strength*, *grow me*.
- **Cambios concretos:**
  1. MCQ 5 («I'm strongest ___ debugging»): *in* y *at* son ambos idiomáticos. El distractor a) pasa a *of*, y la clave b) *at* queda única.
  2. IPA de *end-to-end*: /ˌend tʊ ˈend/ usaba la forma débil de *to* donde el compuesto lleva /tuː/. Pasa a /ˌend tuː ˈend/.
  3. Lección regenerada.

### 05/02-toefl-listening — ajustar
- **Objetivo único:** sí; tomar notas de esqueleto y elegir por paráfrasis.
- **Teoría suficiente:** sí; cuatro tareas con cifras, sistema de símbolos, palabras señal y ejemplo resuelto.
- **Práctica suficiente:** sí; A/B/C, 8 MCQ y una práctica cronometrada.
- **Carga cognitiva:** 913 palabras de guía y 835 de lección; un sistema de notas, 45 min.
- **Ejemplos:** naturales; el 9 y el 10 resumen los dos esqueletos.
- **Errores que anticipa:** frases completas, traducir mientras se oye, elegir la opción que repite, ignorar *however*, *didn't heard*.
- **Cambios concretos:**
  1. §2.1 decía «acentos americanos, británicos y australianos»; ETS incluye también el neozelandés. Añadido.
  2. Lección regenerada.

### 05/04-toefl-speaking — ajustar
- **Objetivo único:** sí; dos reflejos del speaking: repetir e improvisar con esqueleto.
- **Teoría suficiente:** sí; dos tareas con cifras, troceado y estrés, esqueleto de 45 s y ejemplo resuelto.
- **Práctica suficiente:** sí; A/B/C, 8 MCQ y simulación de 8 minutos.
- **Carga cognitiva:** 968 palabras de guía y 863 de lección; dos tareas, 45 min.
- **Ejemplos:** naturales; el 1 y el 3 sirven para repetir; el 7 y el 10 para el esqueleto.
- **Errores que anticipa:** parafrasear al repetir, traducir antes de hablar, responder con una palabra, memorizar, *I have 25 years*.
- **Cambios concretos:**
  1. §2.4 resolvía una pregunta con *what* («What do you do to manage stress…?») con «Yes, I do», que no contesta a una pregunta abierta. El modelo empieza ahora por la acción: «I usually go for a short run…», y la pieza 1 se etiqueta *respuesta directa*.
  2. §2.3 añade la regla que faltaba: *Yes, I do* solo contesta preguntas de sí o no; con *what* o *how*, se empieza por la acción.
  3. Ejemplo 5 pasa a mostrar la pregunta de sí o no («Do you study in the morning? Yes, I do.»), que era lo que el ejemplo ilustraba sin contexto.
  4. Lección regenerada.

## Clases sin cambios (25)

Todas tienen un objetivo único evaluable, teoría suficiente para practicar sin
adivinar y práctica A/B/C + 8 MCQ + producción. Se revisaron IPA, naturalidad,
claves, errores anticipados, definiciones técnicas y solape con las vecinas.

| Clase | Objetivo | Nota de la revisión |
|---|---|---|
| 01/01-vocabulario-tecnico | nombrar artefactos de software | *bug/issue/ticket* y *deploy/release* separados con criterio; incontables (*software, code, feedback*) bien aislados |
| 01/03-daily-standup | dar el update en 60 s | tres bloques con verbo de estado; el contraste de tiempos (*yesterday* + pasado simple) es el error real |
| 01/04-code-review | escribir comentarios claros y amables | observación-razón-acción con etiquetas *nit/suggestion/question/blocking/praise*; *O(n²)* y *request changes* correctos |
| 01/06-entrevista-tecnica | explicar experiencia y resolver en voz alta | cuatro movimientos, complejidad y *trade-off*; remite a 04 para el pitch, sin duplicar |
| 01/07-acronimos-tech | pronunciar y escribir siglas | *acronym* frente a *initialism*, *a/an* por sonido y plural sin apóstrofo: todo correcto |
| 02/01-terminos-esenciales | separar amenaza, vulnerabilidad, exploit y riesgo | definiciones NIST; *incident* frente a *breach* y *malware* incontable bien resueltos |
| 02/02-siglas-clave | expandir una sigla y usarla | VPN/MFA/IDS/SOC/SIEM bien expandidas; artículo por sonido y *-s* sin apóstrofo |
| 02/03-cifrado | explicar simétrico y asimétrico | par de claves, TLS en tránsito y hash irreversible; la pasiva se practica donde toca |
| 03/01-vocabulario-ia | nombrar modelo, datos y métrica | *accuracy* frente a *precision* bien definidas (el falso amigo «precisión» es el diagnóstico correcto) |
| 03/02-ml-dl-nlp | explicar la inclusión AI ⊃ ML ⊃ DL | tres círculos, no columnas; BERT encoder-only y GPT decoder-only, correctos |
| 03/03-leer-papers | extraer problema, método y resultados | cuatro casillas con señales léxicas; citas reales de los abstracts de Transformer y BERT |
| 03/05-roles-en-ia | leer el mapa de puestos | dos ejes; *research scientist* frente a *ML engineer* sin jerarquía falsa |
| 03/06-repaso-ia | presentar un sistema en 2 min | cinco movimientos con reloj; un número por afirmación |
| 04/02-metodo-star | responder con S-T-A-R | proporción 15/10/45/20 y primera persona; *in the end* frente a *at the end* bien separados |
| 04/03-system-design-talk | estructurar una respuesta de diseño | cinco pasos con tiempos; latencia frente a rendimiento y cierre con cuello de botella |
| 04/04-preguntas-al-entrevistador | evaluar el puesto con preguntas | cuatro categorías, abiertas y sin salario en la primera ronda: realista |
| 04/05-salary-expectations | negociar sin comprometerse | pedir banda, dar rango, compensación total y oferta por escrito con 24 h: realista |
| 04/06-repaso-entrevista | completar una entrevista de 20 min | guion con minutos, transiciones y rúbrica de cuatro criterios |
| 05/01-toefl-reading | resolver las preguntas del reading | 50 ítems/30 min y las tres tareas del formato 2026, con la regla de la evidencia |
| 05/03-toefl-writing | escribir email y discusión | 12 ítems/23 min; email 7 min y discusión 10, con esqueletos distintos |
| 05/05-ielts-reading | matching y completion | 3 textos/40 preguntas/60 min; límite de palabras al pie de la letra |
| 05/06-ielts-listening | mapas y tablas | 4 partes/40 ítems; 10 min de traslado en papel y 2 en ordenador, bien matizado |
| 05/07-ielts-writing-task1 | describir gráficos con estructura | 150 palabras/20 min/un tercio; overview sin cifras y *increase to/by* |
| 05/08-ielts-writing-task2 | escribir un ensayo argumentativo | 250 palabras/40 min/dos tercios; tesis, concesión y conclusión sin ideas nuevas |
| 05/09-ielts-speaking | hablar 2 minutos con estructura | tres partes con duraciones oficiales; cuatro balas y puentes |

## Problemas que requieren decisión de producto

1. **Los bloques C repiten los MCQ.** Hay 49 coincidencias literales entre un
   ítem del bloque C y una pregunta de autoevaluación, repartidas en 19 de las 35
   clases: `01/03` C2 = MCQ 3; `01/04` C1 = MCQ 3 y C3 = MCQ 5; `01/05` C3 = MCQ 4;
   `01/06` C2/C3/C4 = MCQ 3/4/6; `01/07` C3 = MCQ 3 y C4 = MCQ 4; `01/08` C2–C5 =
   MCQ 3–6; `03/02` C1/C3/C4 = MCQ 2/6/8; `03/03` C3/C4/C5 = MCQ 5/8/7;
   `03/04` C1/C2/C3/C5 = MCQ 2/3/5/8; `03/05` C1/C2/C4 = MCQ 3/5/7; `03/06`
   C1/C2/C3/C5 = MCQ 2/4/5/7; `04/01` C3 = MCQ 5; `04/02` C1–C4 = MCQ 3–6;
   `04/03` C4/C5 = MCQ 6/8; `04/04` C1/C3/C5 = MCQ 1/4/7; `04/05` C1/C2/C3 =
   MCQ 3/5/6; `04/06` C1/C2/C4/C5 = MCQ 4/6/7/8; `05/08` C5 = MCQ 5; `05/09`
   C4 = MCQ 6. No es un error de corrección, pero gasta recuperaciones: el alumno
   contesta lo mismo dos veces. Se deja como decisión, igual que en los demás
   niveles: (a) aceptarlo como andamiaje, o (b) fijar que C y MCQ no puedan
   coincidir. Las 16 clases restantes no tienen solape.
2. **Distractores de registro en `01/02`.** Los MCQ 4 y 5 ofrecen *receives* y
   *gives back*, que son inglés correcto pero que la clase declara no técnicos en
   §2.3. Se mantienen porque el ítem mide la convención que la clase enseña; si
   se prefiere un MCQ sin discusión, el arreglo es acotar el enunciado («en una
   descripción técnica del código»).
3. **`02/04` bloque A, ítem 1.** El banco de palabras (*must, must not, should,
   may*) permite *should* en «All staff ___ report a suspected incident within one
   hour». La respuesta de la clase es *must*, que es la frase modelo de la guía, y
   el bloque lo corrige un tutor; se deja, pero conviene que el tutor acepte la
   variante si el alumno la justifica, como en `05/06` de B2.
4. **Formato de examen verificado, no corregido.** Los datos de TOEFL e IELTS del
   curso 05 coinciden con las fuentes oficiales vigentes. El material describe el
   TOEFL posterior al 21 de enero de 2026; el README del curso no lo dice y un
   alumno con material antiguo puede confundirse. No se toca (fuera del alcance),
   pero es una línea que conviene añadir al índice del curso.
5. **Ninguna clase se divide ni se fusiona.** Las candidatas se revisaron y se
   quedan:
   - `05/01` cubre tres tareas de reading, pero el objetivo es uno (resolver
     preguntas localizando evidencia) y cada tarea se practica con el mismo
     movimiento.
   - `05/04` tiene dos tareas opuestas (repetir e improvisar), pero son dos
     reflejos de una misma sesión de speaking de 8 minutos; separarlas dejaría dos
     clases de 20 minutos.
   - `05/09` recorre tres partes del IELTS Speaking, pero la destreza evaluada es
     una: sostener una respuesta con estructura.
   - `02/02` acumula cinco siglas, artículo y plural; una sola regla (el artículo
     va por el sonido) las une.
6. **Recuento del lote.** 35 clases: 8 + 6 + 6 + 6 + 9. Coincide con el brief.

## Verificación

- `python3 tools/render_lesson.py <carpeta>`: ejecutado en las 10 clases con
  cambios (`01/02`, `01/05`, `01/08`, `02/04`, `02/05`, `02/06`, `03/04`, `04/01`,
  `05/02`, `05/04`); ninguna lección se editó a mano.
- `python3 tools/qa.py --dir 06-propositos-especificos/<curso> --errors`: 0 avisos
  y 0 bloqueantes en los cinco cursos (8, 6, 6, 6 y 9 clases).
- `python3 tools/qa.py --level 06 --errors`:

```text
clases escritas: 35 · ok: 35 · con avisos: 0 · bloqueantes: 0 · pendientes: 0
```

- Sincronía práctica/lección: las 35 lecciones se regeneraron en un directorio
  temporal y coinciden byte a byte con la versión del repositorio (`diff -r`); en
  todas, 8/8 `data-correct` coinciden con la clave y los enunciados del quiz con
  los MCQ de `practice.md`.
- Métricas tras las correcciones: lecciones de 709 a 898 palabras (ninguna roza el
  aviso de 900), guías de 833 a 1097, explicaciones de 260 a 440 y
  práctica/teoría de 0.71 a 0.96.
- El árbol de trabajo queda limpio; los cambios de esta revisión viajaron en el
  commit del orquestador `7edc619`, no se prepararon ni confirmaron desde esta
  revisión.
