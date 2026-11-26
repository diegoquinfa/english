# Siglas clave: VPN, MFA, IDS, SOC · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para ciberseguridad
- **Clase:** 2 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Términos esenciales de ciberseguridad](../01-terminos-esenciales/README.md) · [Vocabulario técnico para developers](../../01-programadores/01-vocabulario-tecnico/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** expandir una sigla y usarla bien en una frase.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Una sigla es un sustantivo más: se expande la primera vez, se pronuncia como se dice en el equipo y lleva artículo según su sonido, no según su letra. **VPN** y **IDS** se deletrean; **SOC** se dice como una palabra.

## 2. Explicación

### 2.1 Expandir una vez, después abreviar

La primera vez que aparece una sigla, escribe la forma completa y la sigla entre paréntesis: *virtual private network (VPN)*. A partir de ahí, usa solo la sigla. Repetir la forma completa en cada párrafo cansa al lector y no añade información.

| Sigla | Forma completa | Qué hace |
|---|---|---|
| VPN | virtual private network | cifra el tráfico y da acceso remoto. |
| MFA | multi-factor authentication | exige dos pruebas de identidad. |
| IDS | intrusion detection system | detecta tráfico sospechoso. |
| SOC | security operations centre | vigila y clasifica alertas. |

### 2.2 Cómo se pronuncia

Unas siglas se deletrean y otras se leen como palabra. **VPN** es /ˌviː piː ˈen/ y **IDS** es /ˌaɪ diː ˈes/: letra a letra. **SOC** se lee /sɒk/, como *sock*. **MFA** se deletrea /ˌem ef ˈeɪ/. En una llamada, decir *the VPN* deletreado evita malentendidos.

### 2.3 El artículo va por el sonido

Se elige *a* o *an* por cómo suena la sigla, no por su primera letra: *a VPN* (/v/ consonante), *an IDS* (/aɪ/ vocal), *an MFA policy* (/em/ vocal), *a SOC* (/s/ consonante). En español el género es arbitrario —«la VPN», «el SOC»—; en inglés no hay género, solo sonido.

### 2.4 El plural

El plural añade *-s* a la sigla: *two VPNs*, *three SOCs*. Se pronuncia según la sigla: /ˌviː piː ˈenz/. No cambies la sigla por el plural ni escribas *VPN's*: el apóstrofo marca posesión, no plural.

### 2.5 En un ticket

> SOC triaged the alert at 09:14. The IDS sensor flagged traffic to port 4444. The user was on the VPN with MFA enabled.

Cada sigla aparece sin expandir porque el equipo ya la conoce. La expansión va en el documento para lectores externos, no en el chat interno.

### Contraste con el español

«Siglas» cubre dos cosas que el inglés separa: *acronym* si se lee como palabra (*SOC*) y *initialism* si se deletrea (*VPN*). El español dice «la VPN» por costumbre; el inglés decide el artículo por el sonido. Y «poner las siglas» no es *put the acronyms*: es *expand the acronym* o *spell it out*.

## 3. Ejemplos

1. **Users connect to the VPN before they reach the internal wiki.** — *Los usuarios se conectan a la VPN antes de llegar a la wiki interna.* — acceso remoto.
2. **MFA blocked the login even though the password was correct.** — *El MFA bloqueó el inicio de sesión aunque la contraseña era correcta.* — segunda prueba.
3. **The IDS flagged a burst of traffic to an unusual port.** — *El IDS marcó una ráfaga de tráfico a un puerto inusual.* — detección.
4. **The SOC triaged the alert in four minutes.** — *El SOC clasificó la alerta en cuatro minutos.* — triaje.
5. **Expand every acronym the first time you use it.** — *Expande cada sigla la primera vez que la uses.* — regla de estilo.
6. **The SIEM correlates logs from the firewall and the VPN.** — *El SIEM correlaciona registros del cortafuegos y de la VPN.* — lectura de logs.
7. **Our IDS is signature-based, so it misses new variants.** — *Nuestro IDS se basa en firmas, así que no ve las variantes nuevas.* — límite técnico.
8. **The SOC runs three shifts and hands over at 07:00.** — *El SOC trabaja en tres turnos y hace el relevo a las 07:00.* — operación.
9. **A VPN without MFA leaves one factor standing.** — *Una VPN sin MFA deja en pie un solo factor.* — riesgo.
10. **Ticket #4821: VPN latency up 30%; no IDS alerts.** — *Ticket 4821: latencia de VPN un 30% más alta; sin alertas del IDS.* — ticket real.

**Guion modelo (60 s).** *We had an alert this morning. The IDS flagged traffic to an unusual port, and the SOC triaged it in four minutes. The user was connected to the VPN with MFA enabled, so we found no breach. I expanded the acronyms in the report for the client.*

## 4. Errores típicos de hispanohablantes

1. ✗ *We need a MFA for all admins.* · ✓ **We need MFA for all admins.** — *MFA* es masa: no lleva *a*.
2. ✗ *The IDS alerts was ignored.* · ✓ **The IDS alerts were ignored.** — el sujeto es *alerts*, plural.
3. ✗ *I connected to the VPN of the company.* · ✓ **I connected to the company VPN.** — el posesivo va delante, sin *of*.
4. ✗ *The SOC team is in the third floor.* · ✓ **The SOC team is on the third floor.** — plantas con *on*.
5. ✗ *You spell SOC as S-O-C.* · ✓ **SOC is pronounced as one word, /sɒk/.** — SOC no se deletrea.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| VPN | /ˌviː piː ˈen/ | red privada virtual | se deletrea. |
| MFA | /ˌem ef ˈeɪ/ | autenticación multifactor | se deletrea; masa. |
| IDS | /ˌaɪ diː ˈes/ | sistema de detección de intrusiones | se deletrea. |
| SOC | /sɒk/ | centro de operaciones de seguridad | se lee como palabra. |
| SIEM | /ˌes aɪ iː ˈem/ | gestión de eventos e información | suele deletrearse. |
| acronym | /ˈækrənɪm/ | sigla pronunciable | se lee como palabra. |
| initialism | /ɪˈnɪʃəlɪzəm/ | sigla deletreada | letra a letra. |
| expand | /ɪkˈspænd/ | desarrollar | la forma completa. |
| spell out | /ˌspel ˈaʊt/ | deletrear | también: explicar con detalle. |
| alert | /əˈlɜːt/ | alerta | aviso del sistema. |
| sensor | /ˈsensə/ | sensor | punto que observa tráfico. |
| triage | /ˈtriːɑːʒ/ | triaje | clasificar por urgencia. |

## Fuentes

- [NIST Glossary](https://csrc.nist.gov/glossary) — definiciones de *VPN*, *MFA*, *IDS* y *SOC*.
- [CISA](https://www.cisa.gov/) — guías donde las siglas aparecen expandidas una vez.
- [Cambridge Dictionary](https://dictionary.cambridge.org/) — artículos *a/an* y pronunciación.
- [SANS](https://www.sans.org/) — glosario operativo de SOC y detección.
