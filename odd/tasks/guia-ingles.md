# Guía de inglés: auditoría, reconstrucción y contenido

Rama: `main` (repo local) · Entrega: commits por unidad de trabajo · Runner: `python3 tools/build.py`, `python3 tools/batch.py`

## Specs

- **S1 — Auditoría.** Revisar los 79 cursos y las 948 clases: decidir si el nombre y el tema dan para contenido real de estudio (30–45 min) o si son demasiado básicos, fragmentarios o duplicados.
- **S2 — Poda.** Eliminar los cursos y clases descartados; fusionar duplicados; conservar un tema canónico por concepto.
- **S3 — Contenido.** Cada clase resultante debe tener contenido real: explicación, ejemplos bilingües, errores típicos de hispanohablantes, vocabulario con IPA, práctica con respuestas, autoevaluación, producción libre y prompts para tutor IA.
- **S4 — Método teach.** Workspace con `MISSION.md`, `PLAN.md`, `NOTES.md`, `RESOURCES.md`, `GLOSSARY.md`, `reference/` (hojas de referencia), `lessons/` (lecciones HTML interactivas), `learning-records/` y `assets/` reutilizables.
- **S5 — Orquestación.** El trabajo se delega a subagentes por lotes; el orquestador audita, planifica, integra y verifica.
- **S6 — Evidencia.** Auditoría documentada con números y motivos; estado verificable por comando (`tools/batch.py --list`, conteos, grep).

## Tasks

| ID | Spec | Ruta | Estado | Evidencia |
|---|---|---|---|---|
| T1 | S1, S2 | inline | hecho | `AUDITORIA.md`, `curriculum.json` (428 clases) |
| T2 | S4 | inline | hecho | `MISSION.md`, `PLAN.md`, `RESOURCES.md`, `GLOSSARY.md`, `assets/` |
| T3 | S3 | delegado | hecho | 428/428 clases, `qa.py` limpio |
| T4 | S3 | delegado | hecho | lotes `02-*` |
| T5 | S3 | delegado | hecho | lotes `03-*` |
| T6 | S3 | delegado | hecho | lotes `04-*`, `05-*` |
| T7 | S3 | delegado | hecho | lotes `06-*`, `07-*` |
| T8 | S3, S4 | delegado | hecho | `reference/*.html` |
| T9 | S3, S4 | delegado | hecho | `lessons/*.html` |
| T10 | S6 | delegado | hecho | QA de contenido por nivel |
| T11 | S6 | inline | hecho | informe final con conteos |

## Log

### L1 — Solicitud original (verbatim)

> Eres un orquestador de subagentes, tu trabajo es ordenar y guiar subagentes, no haras otra cosa, todo lo delegas.
>
> Estoy construyendo una guia de ingles para yo aprender, utiliza la skill @teach para ordenar este proyecto para aprender.
>
> Ahora tengo un nivel cercano a B1 de ingles, pero quiero iniciar desde las bases.
>
> Necesito que hagas:
>
> 1. Se haga una revision de cada curso y clase, donde evalues si el nombre o el contenido que tiene cada clase es suficiente para crear contenido o si es muy basico demasiado, por ejemplo, "Como deletrear tu nombre en ingles" o "los numeros del 1 al 30" o cosas que no pueda llenar, la idea no es que no sea yo el que llena el tema o los apuntes, sino crear un temario con contenido que estudiar de verdad.
>
> 2. Una vez revisado si tiene sentido la clase o curso, elimina los que se descarten.
>
> 3. Genera el contenido para poder yo como persona aprender con lo que esta ahi, y poder apoyarme de cualquier agente para que me ayude a estudiar.
>
> 4. Haz que se itere y pula cada clase, que tenga contenido para aprender y poder hacer preguntas y todo lo que la skill teach ayude.
>
> Te voy a dejar trabajar toda la noche, ire a dormir, por la mañana revisare.

### L2 — Decisiones de auditoría

948 clases vacías (plantilla idéntica) → 428 clases diseñadas. Se conserva el
tema cuando da para una sesión; se amplía cuando era un fragmento ("números del
1 al 30" → números, edad, teléfonos y precios); se fusiona cuando era un corte
del mismo tema (5 clases de to be → 2); se elimina cuando era duplicado,
taxonomía o tarea disfrazada. Detalle en `AUDITORIA.md`.

### L3 — Método de trabajo

Lotes de 4–10 clases por subagente, un curso por lote, superficies disjuntas.
El brief se genera con `python3 tools/batch.py <id>` e incluye rutas, foco,
vecinos y reglas. El contenido sigue `tools/CONTENT-SPEC.md`. Los índices se
regeneran con `python3 tools/build.py --indexes`.

### L4 — Ajuste del usuario: estructura y validación pedagógica (verbatim)

> Haz que las clases de los cursos, o sea las carpetas, tambien esten enumeradas, ademas, creo que sale mejor que sigas la estructura recomendada de @teach y no solo un readme.md con todo

> Siento dificil de seguir un solo archivo markdown, organiza mejor las clases

> Haz que en cada validacion valide si es demasiado contenido en un solo archivo, si es realmente valido separar contenido, hay suficiente teoria, ejemplos o vale la pena agregar, analisa mas alla de que tiene contenido, sino desde un enfoque de docencia y educacion y capacidad cognitiva de la persona que va a aprender.

Decisiones: carpetas `NN-slug`; cinco archivos por clase (`README.md`, `lesson.html`,
`guide.md`, `practice.md`, `notes.md`); QA con severidad y umbrales cognitivos
(`tools/PEDAGOGY.md`); revisión docente por subagente (`tools/REVIEW-SPEC.md`)
con veredictos `ok / ajustar / dividir / fusionar`.

### L5 — Cierre

428/428 clases escritas, `qa.py` sin avisos ni bloqueantes, 0 enlaces rotos en
2245 archivos, quiz probado en Chromium. 10 hojas de referencia, índice de
lecciones, learning records e informe. Revisión docente de las 428 clases: 277 ok,
151 ajustadas (claves imposibles, MCQ con dos respuestas, reglas falsas, IPA).
