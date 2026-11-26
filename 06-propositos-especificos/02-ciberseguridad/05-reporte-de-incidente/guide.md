# Reporte de incidente · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para ciberseguridad
- **Clase:** 5 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Políticas y procedimientos de seguridad](../04-politicas-y-procedimientos/README.md) · [La pasiva avanzada (B2)](../../../04-b2-intermedio-alto/03-pasiva-avanzada/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** escribir una línea de tiempo de incidente clara y ordenada.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Un informe de incidente se lee de arriba abajo: **summary**, **timeline**, **root cause**, acciones. La línea de tiempo usa pasado simple en orden, pasado perfecto para lo anterior y pasiva cuando no sabes quién actuó. Cada línea lleva hora, hecho y evidencia.

## 2. Explicación

### 2.1 El orden del documento

El **summary** responde en tres frases a qué pasó, cuándo y con qué impacto. La **timeline** ordena los hechos. Después vienen la **root cause** y las acciones. Quien lee busca primero el impacto; si lo esconde al final, el informe falla.

### 2.2 La línea de tiempo

Cada entrada empieza por la hora y sigue con sujeto y verbo en pasado simple: *09:14 — The IDS flagged a login from an unusual location.* Los hechos van en orden cronológico, sin saltos. Si dos ocurren a la vez, dilo: *At 09:30 the account was locked and the session was terminated.*

### 2.3 El pasado perfecto para lo anterior

Cuando un hecho previo explica lo que estás contando, usa pasado perfecto: *The account had been compromised two days earlier.* Marca la causa antes de la detección. No lo uses para toda la secuencia: solo para lo que ocurrió antes del punto que narras.

### 2.4 La pasiva cuando no hay actor

Si desconoces quién actuó, la pasiva evita inventar: *The credentials were used from an unknown IP.* Si lo sabes, nombra al actor: *The attacker reused a leaked password.* La pasiva también fija el foco en el sistema dañado: *The mailbox was accessed at 09:22.*

### 2.5 Precisión y huecos

Distingue *detected*, *contained*, *eradicated* y *recovered*: son cuatro momentos, no uno. Escribe *no evidence of* cuando no encontraste pruebas, y *approximately* cuando la hora es estimada. Un informe honesto dice también lo que no se sabe.

### Contraste con el español

El español usa «se detectó» para ocultar el agente; el inglés prefiere *was detected* o un sujeto claro. Las fechas inglesas no llevan artículo: *on 14 March*, no *the 14th of March* en registro técnico. «Dos días antes» exige *two days earlier* con pasado perfecto, no *before* suelto. Y *evidence* es incontable: *no evidence*, nunca *no evidences*.

## 3. Ejemplos

1. **09:14 — The IDS flagged a login from an unusual location.** — *09:14 — El IDS marcó un inicio de sesión desde una ubicación inusual.* — primera línea.
2. **09:18 — The SOC analyst confirmed the alert and opened INC-2291.** — *09:18 — El analista del SOC confirmó la alerta y abrió INC-2291.* — ticket.
3. **09:30 — The account was locked and the session was terminated.** — *09:30 — Se bloqueó la cuenta y se terminó la sesión.* — contención.
4. **The account had been compromised two days earlier.** — *La cuenta había sido comprometida dos días antes.* — pasado perfecto.
5. **No evidence of data exfiltration was found.** — *No se encontraron pruebas de exfiltración de datos.* — límite honesto.
6. **The vulnerability was patched by 11:40.** — *La vulnerabilidad se parcheó antes de las 11:40.* — cierre técnico.
7. **Impact: two mailboxes, no customer data.** — *Impacto: dos buzones, sin datos de clientes.* — impacto en una línea.
8. **Root cause: an expired MFA bypass rule on the legacy portal.** — *Causa raíz: una regla de omisión de MFA caducada en el portal antiguo.* — causa.
9. **The incident was contained within twenty minutes of detection.** — *El incidente se contuvo en veinte minutos desde la detección.* — métrica.
10. **Action: retire the legacy portal and rotate all session tokens.** — *Acción: retirar el portal antiguo y rotar todos los tokens de sesión.* — medida.

**Guion modelo (60 s).** *At 09:14 the IDS flagged a login from an unusual location. The SOC confirmed the alert four minutes later and opened INC-2291. We locked the account at 09:30 and found no evidence of exfiltration. The account had been compromised two days earlier through a leaked password. The incident was contained within twenty minutes.*

## 4. Errores típicos de hispanohablantes

1. ✗ *The incident was detected the 14th of March at the 09:14.* · ✓ **The incident was detected on 14 March at 09:14.** — sin artículo y con *at* para la hora.
2. ✗ *The account was compromised two days ago from the detection.* · ✓ **The account had been compromised two days before detection.** — anterioridad con pasado perfecto.
3. ✗ *We detected the alert and after we locked the account.* · ✓ **We detected the alert; then we locked the account.** — *after* no une frases así.
4. ✗ *The attacker accessed to the mailbox.* · ✓ **The attacker accessed the mailbox.** — *access* es transitivo.
5. ✗ *There are no evidences of exfiltration.* · ✓ **There is no evidence of exfiltration.** — *evidence* es incontable.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| incident report | /ˈɪnsɪdənt rɪˈpɔːt/ | informe de incidente | documento completo. |
| timeline | /ˈtaɪmlaɪn/ | línea de tiempo | hechos en orden. |
| detection | /dɪˈtekʃn/ | detección | primer aviso. |
| containment | /kənˈteɪnmənt/ | contención | limitar el daño. |
| root cause | /ˌruːt ˈkɔːz/ | causa raíz | origen técnico. |
| impact | /ˈɪmpækt/ | impacto | qué se vio afectado. |
| evidence | /ˈevɪdəns/ | pruebas | incontable. |
| exfiltration | /ˌeksfɪlˈtreɪʃn/ | exfiltración | salida de datos. |
| credentials | /krəˈdenʃlz/ | credenciales | usuario y contraseña. |
| escalate | /ˈeskəleɪt/ | escalar | subir a otro nivel. |
| affected | /əˈfektɪd/ | afectado | sistemas o cuentas. |
| postmortem | /ˌpəʊstˈmɔːtəm/ | análisis posterior | revisión sin culpa. |

## Fuentes

- [NIST SP 800-61](https://csrc.nist.gov/pubs/sp/800/61/r2/final) — guía de respuesta a incidentes y su informe.
- [SANS Incident Handler's Handbook](https://www.sans.org/white-papers/33901/) — modelo de línea de tiempo.
- [Cambridge Dictionary](https://dictionary.cambridge.org/) — pasado perfecto y pasiva.
- [English Grammar Today (Cambridge)](https://dictionary.cambridge.org/grammar/british-grammar/) — tiempos verbales en narración.
