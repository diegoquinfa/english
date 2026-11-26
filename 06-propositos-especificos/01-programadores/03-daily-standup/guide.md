# Daily standup en inglés · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para programadores
- **Clase:** 3 de 8
- **Estado:** escrita
- **Prerrequisitos:** [Leer código en voz alta (programadores)](../02-leer-codigo-en-voz-alta/README.md) · [Sugerir, proponer y negociar (B1)](../../../03-b1-intermedio/10-conversacion/07-hacer-sugerencias/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** dar tu update en 60 segundos.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Un standup no es un informe: son sesenta segundos con tres bloques. Qué terminaste ayer, qué empiezas hoy y qué te bloquea. El orden es fijo y el vocabulario es técnico: *finished*, *working on*, *blocked on*. Si no tienes bloqueos, lo dices en una frase y callas.

## 2. Explicación

### 2.1 Los tres bloques

La estructura estándar es *yesterday / today / blockers*. Empieza por lo hecho, sigue con lo próximo y termina con el obstáculo.

> Yesterday I finished the login ticket. Today I'm working on the payment API. I'm blocked on the staging deploy.

Si no hay bloqueo, di *No blockers from my side* y para. No añadas detalles que nadie preguntó.

### 2.2 Verbos de estado

Cada tarea tiene un estado y un verbo. *Finished* y *done* cierran el trabajo. *Working on* y *in progress* lo describen. *In review* espera aprobación. *Blocked on* espera a otra persona. *Picked up* significa que empezaste el ticket.

| Estado | Frase típica |
|---|---|
| terminado | I finished the ticket. |
| en curso | I'm working on the API. |
| en revisión | The PR is in review. |
| bloqueado | I'm blocked on the migration. |
| esperando | I'm waiting for a review. |

### 2.3 El tiempo correcto

Para lo terminado con un tiempo cerrado, usa pasado simple: *Yesterday I fixed the bug*. No uses presente perfecto: *Yesterday I have fixed* es incorrecto. Para lo de hoy, presente continuo: *Today I'm working on the API*. Para el plan, *I'll* o *I'm going to*.

### 2.4 Bloqueos con causa y ayuda

Un bloqueo útil dice qué falla y qué necesitas. *I'm blocked on the staging database because the migration failed. I need a review from the DBA.* Sin la causa, el equipo no puede ayudarte. Sin la petición, tampoco.

### Contraste con el español

El español dice "avancé con el ticket" y "estoy trabado". El inglés prefiere *I made progress on the ticket* y *I'm blocked on*. También usamos pasado simple donde el español usaría "he terminado": *I finished*, no *I have finished*, cuando dices *yesterday*. Y "quedé pendiente" es *I'm waiting for*, no *I stayed pending*.

## 3. Ejemplos

1. **Yesterday I finished the login ticket and opened a pull request.** — *Ayer terminé el ticket de login y abrí un pull request.* — cierre con evidencia.
2. **Today I'm working on the payment API.** — *Hoy trabajo en la API de pagos.* — presente continuo.
3. **I'm blocked on the staging deploy because the migration failed.** — *Estoy bloqueado con el despliegue a staging porque falló la migración.* — bloqueo con causa.
4. **No blockers from my side.** — *Sin bloqueos por mi parte.* — cierre limpio.
5. **I'm waiting for a code review from Ana.** — *Espero una revisión de código de Ana.* — espera concreta.
6. **I picked up ticket #231 this morning.** — *Empecé el ticket #231 esta mañana.* — inicio de tarea.
7. **The feature is in review; I'll merge it after lunch.** — *La funcionalidad está en revisión; la fusionaré después de comer.* — siguiente paso.
8. **I'm pair-programming with Sam on the bug.** — *Estoy programando en pareja con Sam en el bug.* — colaboración.
9. **I'll need help with the database index later today.** — *Necesitaré ayuda con el índice de la base de datos hoy más tarde.* — petición futura.
10. **That's it from me. Any questions?** — *Eso es todo por mi parte. ¿Preguntas?* — cierre de turno.

**Guion modelo (60 s).** *Yesterday I finished the login ticket and opened a pull request. Today I'm working on the payment API and I'll review Ana's PR. I'm blocked on the staging deploy because the migration failed. I need a review from the DBA. No other blockers.*

## 4. Errores típicos de hispanohablantes

1. ✗ *Yesterday I have finished the ticket.* · ✓ **Yesterday I finished the ticket.** — pasado simple con tiempo cerrado.
2. ✗ *I am working in the payment API.* · ✓ **I am working on the payment API.** — *work on* un proyecto.
3. ✗ *I am blocked for the database.* · ✓ **I am blocked on the database.** — *blocked on* un obstáculo.
4. ✗ *Today I will do the review of the PR.* · ✓ **Today I'll review the PR.** — verbo directo, sin *do the review of*.
5. ✗ *I advanced with the ticket.* · ✓ **I made progress on the ticket.** — *make progress on*.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| standup | /ˈstændʌp/ | reunión diaria | quince minutos de pie. |
| blocker | /ˈblɒkə/ | bloqueo | impide avanzar. |
| ticket | /ˈtɪkɪt/ | ticket | unidad de trabajo. |
| sprint | /sprɪnt/ | sprint | ciclo corto de trabajo. |
| backlog | /ˈbæklɒɡ/ | lista de pendientes | trabajo priorizado. |
| code review | /ˌkəʊd rɪˈvjuː/ | revisión de código | feedback antes del merge. |
| pull request | /ˌpʊl rɪˈkwest/ | solicitud de fusión | propuesta de cambio. |
| pair programming | /ˌpeə ˈprəʊɡræmɪŋ/ | programación en pareja | dos personas, una pantalla. |
| deploy | /dɪˈplɔɪ/ | despliegue | instalar en un entorno. |
| scope | /skəʊp/ | alcance | qué entra en la tarea. |
| deadline | /ˈdedlaɪn/ | fecha límite | cuándo debe estar. |
| progress | /ˈprəʊɡres/ | avance | *make progress on*. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA y colocaciones de *blocked*, *progress* y *deadline*.
- [YouGlish](https://youglish.com/) — escucha *standup* y *blocker* en videos de equipos reales.
- [English Grammar Today (Cambridge)](https://dictionary.cambridge.org/grammar/british-grammar/) — pasado simple frente a presente perfecto.
- [BBC Learning English](https://www.bbc.co.uk/learningenglish/) — updates breves y ritmo de conversación.
