# Políticas y procedimientos de seguridad · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para ciberseguridad
- **Clase:** 4 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Cifrado: conceptos y aplicaciones](../03-cifrado/README.md) · [Registro formal e informal (B2)](../../../04-b2-intermedio-alto/05-lexico-avanzado/06-registro/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** leer una regla de seguridad y escribirla sin ambigüedad.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Una **policy** dice qué se exige y quién responde; un **procedure** dice cómo se hace, paso a paso. La política se escribe con modales: *must* para obligar, *must not* para prohibir, *should* para recomendar y *may* para permitir. El sujeto es siempre un rol, nunca una persona.

## 2. Explicación

### 2.1 Política frente a procedimiento

La política responde a *what* y *who*: qué está permitido y quién es responsable. El procedimiento responde a *how*: los pasos, en orden, con su responsable. Una política de acceso remoto dice que se exige VPN y MFA; el procedimiento dice cómo se solicita el alta y quién la aprueba.

### 2.2 La escala de obligación

| Modal | Fuerza | Ejemplo |
|---|---|---|
| must | obligación sin excepción | Staff must report incidents. |
| must not | prohibición | Contractors must not share credentials. |
| should | recomendación | Managers should review access quarterly. |
| may | permiso | Only the owner may approve access. |

*Shall* aparece en contratos y normas formales; en una política interna suena rígido y se sustituye por *must*. *Can* habla de capacidad o posibilidad; en una política, el permiso se escribe con *may*: *you can reset it* no autoriza a nadie.

### 2.3 El sujeto es un rol

Una regla útil nombra el rol que actúa: *the asset owner*, *the CISO*, *all staff*, *the service desk*. Nunca *John from IT*. Si el rol no existe en el organigrama, la política no se puede aplicar.

### 2.4 Anatomía de una política

Un documento estándar abre con *purpose* y *scope*, sigue con las reglas y los roles, y cierra con *enforcement* y fecha de revisión. Cada regla ocupa una frase: sujeto, modal, acción y condición. *All staff must report a suspected incident within one hour.*

### 2.5 Leer sin equivocarse

Antes de obedecer una política, busca dos cosas: el alcance (*applies to all employees, contractors and interns*) y las excepciones (*except where the data owner approves*). Sin esas dos frases, la regla se lee como absoluta cuando no lo es.

### Contraste con el español

El español usa el futuro para obligar: «todo el personal deberá notificar». El inglés no: *will* anuncia un hecho futuro, así que la obligación se escribe con *must*. «Podrá» cubre permiso y posibilidad; en inglés se separan *may* (permiso) y *might* (posibilidad). Y cuidado con el falso amigo: *policy* es norma, *politics* es la política como actividad.

## 3. Ejemplos

1. **All staff must report a suspected incident within one hour.** — *Todo el personal debe notificar un incidente sospechoso en una hora.* — obligación general.
2. **Contractors must not store customer data on personal devices.** — *Los contratistas no deben guardar datos de clientes en dispositivos personales.* — prohibición.
3. **Only the asset owner may approve access to the finance share.** — *Solo el propietario del activo puede aprobar el acceso a la carpeta compartida de finanzas.* — permiso limitado.
4. **Managers should review permissions every quarter.** — *Los responsables deberían revisar los permisos cada trimestre.* — recomendación.
5. **This policy applies to all employees, contractors and interns.** — *Esta política se aplica a todo el personal, contratistas y becarios.* — alcance.
6. **The CISO is responsible for the annual review.** — *El CISO es responsable de la revisión anual.* — rol.
7. **Requests that bypass the procedure are rejected at the service desk.** — *Las solicitudes que saltan el procedimiento se rechazan en el service desk.* — enforcement.
8. **Step 3: the reviewer confirms the ticket and closes the request.** — *Paso 3: el revisor confirma el ticket y cierra la solicitud.* — procedimiento.
9. **Exceptions require written approval from the data owner.** — *Las excepciones requieren aprobación escrita del propietario de los datos.* — excepción.
10. **This policy will be reviewed in January 2027.** — *Esta política se revisará en enero de 2027.* — vigencia.

**Guion modelo (60 s).** *The policy applies to all staff and contractors. It requires the corporate VPN and MFA for remote access, and only the asset owner may approve exceptions. Managers should review permissions every quarter. The procedure has four steps, and the service desk rejects any request that skips them.*

## 4. Errores típicos de hispanohablantes

1. ✗ *All staff will report incidents within one hour.* · ✓ **All staff must report incidents within one hour.** — *will* no obliga.
2. ✗ *All staff must reports the incident.* · ✓ **All staff must report the incident.** — *must* + infinitivo sin *to* ni *-s*.
3. ✗ *Passwords must to be changed every ninety days.* · ✓ **Passwords must be changed every ninety days.** — *must* no lleva *to*.
4. ✗ *Only authorized people can to access the room.* · ✓ **Only authorized staff may access the room.** — permiso con *may*, sin *to*.
5. ✗ *The politics of the company requires MFA.* · ✓ **The company policy requires MFA.** — *politics* es la actividad política.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| policy | /ˈpɒləsi/ | política, norma | qué se exige. |
| procedure | /prəˈsiːdʒə/ | procedimiento | cómo se hace. |
| scope | /skəʊp/ | alcance | a quién y a qué aplica. |
| requirement | /rɪˈkwaɪəmənt/ | requisito | obligación concreta. |
| compliance | /kəmˈplaɪəns/ | cumplimiento | seguir la norma. |
| enforcement | /ɪnˈfɔːsmənt/ | aplicación de la norma | qué pasa si se incumple. |
| exception | /ɪkˈsepʃn/ | excepción | salida autorizada. |
| approval | /əˈpruːvl/ | aprobación | permiso formal. |
| role | /rəʊl/ | rol | sujeto de la regla. |
| mandatory | /ˈmændətəri/ | obligatorio | sin excepción. |
| prohibited | /prəˈhɪbɪtɪd/ | prohibido | *must not*. |
| review | /rɪˈvjuː/ | revisión | vigencia del documento. |

## Fuentes

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework) — estructura de políticas y responsabilidades.
- [ISO/IEC 27001](https://www.iso.org/standard/27001) — modelo de políticas de seguridad.
- [Cambridge Dictionary](https://dictionary.cambridge.org/) — modales de obligación y permiso.
- [English Grammar Today (Cambridge)](https://dictionary.cambridge.org/grammar/british-grammar/) — *must*, *should* y *may*.
