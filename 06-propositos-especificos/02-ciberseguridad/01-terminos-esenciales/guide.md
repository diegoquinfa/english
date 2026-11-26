# Términos esenciales de ciberseguridad · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para ciberseguridad
- **Clase:** 1 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Vocabulario técnico para developers](../../01-programadores/01-vocabulario-tecnico/README.md) · [Falsos amigos (B2)](../../../04-b2-intermedio-alto/05-lexico-avanzado/04-false-friends/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** separar amenaza, vulnerabilidad, exploit y riesgo al describir un caso.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Una **threat** es quien puede hacer daño; una **vulnerability** es la debilidad que lo permite; un **exploit** es la técnica que la aprovecha; y el **risk** es la probabilidad de daño por su impacto. Quien mezcla estas cuatro palabras escribe informes que nadie puede priorizar.

## 2. Explicación

### 2.1 Cuatro palabras que no son sinónimos

Una **threat** es la persona, el grupo o el evento que puede causar daño. Una **vulnerability** es la debilidad concreta del sistema. Un **exploit** es la técnica o el código que aprovecha esa debilidad. El **risk** combina la probabilidad de que ocurra con el impacto que tendría.

| Término | Qué es | Ejemplo |
|---|---|---|
| threat | quien o qué puede hacer daño | a phishing campaign |
| vulnerability | la debilidad que lo permite | an unpatched plugin |
| exploit | la técnica que la aprovecha | a public proof of concept |
| risk | probabilidad por impacto | high risk of data loss |

### 2.2 Del activo al control

Un asset es lo que merece protección: datos, servidores, cuentas. Un control es la medida que reduce el riesgo: MFA, copias de seguridad, un cortafuegos. Los controles se interponen entre la amenaza y el activo. Si no puedes nombrar el activo, no puedes justificar el control.

### 2.3 Incidente, brecha y superficie

Un **incident** es cualquier evento que rompe una política de seguridad, aunque no haya daño. Una **breach** es la exposición confirmada de datos. Toda brecha es un incidente, pero no todo incidente es una brecha. La attack surface es el conjunto de puntos de entrada del sistema.

### 2.4 Cómo suena en un ticket

> Alert: repeated failed logins on the VPN gateway.
> Analyst note: no evidence of a breach; the account had MFA enabled.

El ticket describe el hecho y separa la conclusión. *No evidence of a breach* es más honesto que *no breach*, porque afirma lo que se comprobó, no lo que se supone.

### Contraste con el español

El español usa «riesgo» para la amenaza, el peligro y la probabilidad; el inglés los separa. «Amenaza» es *threat*, y «explotar» como sustantivo es *exploit*, con acento en la primera sílaba. *Malware* es incontable: *a piece of malware*, nunca *a malware*. «Brecha» también es un hueco físico en español; en inglés *breach* vale para datos, contratos o confianza.

## 3. Ejemplos

1. **The threat is a phishing campaign aimed at the finance team.** — *La amenaza es una campaña de phishing dirigida al equipo financiero.* — threat es el actor o la campaña.
2. **The vulnerability is an unpatched plugin on the public site.** — *La vulnerabilidad es un plugin sin parchear en el sitio público.* — debilidad concreta.
3. **Attackers used a public exploit two days after the patch.** — *Los atacantes usaron un exploit público dos días después del parche.* — exploit como técnica.
4. **The risk is high because the server holds customer records.** — *El riesgo es alto porque el servidor guarda datos de clientes.* — probabilidad más impacto.
5. **This asset needs a stronger control than a password.** — *Este activo necesita un control más fuerte que una contraseña.* — asset y control.
6. **Exposure dropped after we closed port 3389.** — *La exposición bajó tras cerrar el puerto 3389.* — exposure, lo alcanzable.
7. **The incident was contained in twenty minutes.** — *El incidente se contuvo en veinte minutos.* — incident sin brecha.
8. **No breach was confirmed; only two accounts were locked.** — *No se confirmó ninguna brecha; solo se bloquearon dos cuentas.* — breach confirmada.
9. **Every new API increases the attack surface.** — *Cada API nueva aumenta la superficie de ataque.* — attack surface.
10. **Their report calls the flaw critical but the risk low.** — *Su informe llama crítica a la falla pero bajo al riesgo.* — gravedad frente a riesgo.

**Guion modelo (60 s).** *The threat was a phishing campaign against finance. The vulnerability was an old plugin with no updates. Attackers had a public exploit, so the risk was high: the server holds customer data. We patched within 24 hours. There was no breach, only two locked accounts.*

## 4. Errores típicos de hispanohablantes

1. ✗ *The risk was a phishing email.* · ✓ **The threat was a phishing campaign; the risk was account takeover.** — el riesgo no es el atacante.
2. ✗ *We found a vulnerability of phishing.* · ✓ **We found a vulnerability that phishing can exploit.** — *vulnerability of* no describe la debilidad.
3. ✗ *The attacker installed a malware.* · ✓ **The attacker installed a piece of malware.** — *malware* es incontable.
4. ✗ *There is a high risk to lose the data.* · ✓ **There is a high risk of data loss.** — *risk of* + sustantivo o gerundio.
5. ✗ *The incident was a big explotation.* · ✓ **The incident involved a known exploit.** — el término técnico es *exploit*.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| threat | /θret/ | amenaza | quien o qué puede dañar. |
| vulnerability | /ˌvʌlnərəˈbɪləti/ | vulnerabilidad | la debilidad concreta. |
| exploit | /ˈeksplɔɪt/ | exploit | sustantivo; el verbo suena /ɪkˈsplɔɪt/. |
| risk | /rɪsk/ | riesgo | probabilidad por impacto. |
| asset | /ˈæset/ | activo | lo que se protege. |
| control | /kənˈtrəʊl/ | control | medida que reduce el riesgo. |
| exposure | /ɪkˈspəʊʒə/ | exposición | lo alcanzable desde fuera. |
| breach | /briːtʃ/ | brecha | exposición confirmada de datos. |
| incident | /ˈɪnsɪdənt/ | incidente | evento que rompe la política. |
| attack surface | /əˈtæk ˈsɜːfɪs/ | superficie de ataque | puntos de entrada. |
| threat actor | /ˈθret ˈæktə/ | actor de amenaza | el grupo que ataca. |
| patch | /pætʃ/ | parche | corrección de una falla. |

## Fuentes

- [NIST Glossary](https://csrc.nist.gov/glossary) — definiciones oficiales de *threat*, *vulnerability* y *risk*.
- [CISA](https://www.cisa.gov/) — avisos reales en inglés para leer vocabulario en contexto.
- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA y colocaciones de *risk* y *exploit*.
- [OWASP](https://owasp.org/) — glosario práctico de seguridad de aplicaciones.
