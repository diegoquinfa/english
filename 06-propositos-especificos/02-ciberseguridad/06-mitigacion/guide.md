# Mitigación y protección de datos · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para ciberseguridad
- **Clase:** 6 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Reporte de incidente](../05-reporte-de-incidente/README.md) · [Collocations (B2)](../../../04-b2-intermedio-alto/05-lexico-avanzado/01-collocations/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** proponer medidas de seguridad con verbos y estructuras correctas.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

**Mitigate** es reducir la probabilidad o el impacto; **remediate** es corregir la falla. Una propuesta técnica usa *recommend* o *suggest* + gerundio, nombra la medida, el riesgo que baja y el **residual risk** que queda.

## 2. Explicación

### 2.1 Mitigar, remediar, contener

**Mitigate** baja el riesgo: más control, menos probabilidad o menos daño. **Remediate** corrige la causa: aplicas el parche, cambias la configuración. Contain limita la extensión mientras investigas. Una medida puede mitigar sin remediar: el cortafuegos frena el ataque, pero la vulnerabilidad sigue ahí.

### 2.2 Cómo se propone

*Recommend* y *suggest* van seguidos de gerundio: *we recommend enforcing MFA*, *we suggest rotating the keys*. Nunca *recommend to enforce*. Para una propuesta directa, *we should* + infinitivo: *we should segment the network*. *Consider* también pide gerundio: *consider disabling the legacy portal*. En un informe, cada propuesta empieza por el verbo y sigue con el objeto: *restrict outbound traffic*, no *it would be good to restrict*.

### 2.3 Tres capas de control

Las medidas se agrupan en tres capas. Prevenir: MFA, parches, **least privilege**. Detectar: IDS, registros, monitoring. Responder y recuperar: playbooks y copias de seguridad. Una capa sola no basta: el IDS avisa, pero sin un playbook nadie responde. La **defense in depth** combina capas para que una falla no abra todo.

### 2.4 Menos privilegio, más segmentación

**Least privilege** da el acceso mínimo: un becario lee, no escribe. La **segmentation** separa redes para que un equipo comprometido no llegue a la base de datos. Ambas reducen el impacto sin tocar la aplicación. La clasificación de datos decide qué controles aplican: los datos sensibles exigen cifrado y acceso restringido; los públicos, no.

### 2.5 Priorizar y cerrar

Cada propuesta lleva dueño, plazo y coste. Empieza por el quick win, la medida barata que baja mucho riesgo, y deja para después la que exige rediseño. Al final, di el **residual risk**: lo que queda tras aplicar los controles. Sin esa frase, la propuesta parece una promesa.

### Contraste con el español

«Recomendamos implementar» se traduce con gerundio: *we recommend implementing*, no *to implement*. «Datos sensibles» es *sensitive data*; *sensible* significa sensato. «A nivel de red» es *at network level*, no *at level of network*. Y «parchear» un sistema es *patch a system*, nunca *repair*.

## 3. Ejemplos

1. **We recommend enforcing MFA on every remote session.** — *Recomendamos aplicar MFA en cada sesión remota.* — recommend + gerundio.
2. **The quickest win is to disable the legacy portal.** — *La medida más rápida es desactivar el portal antiguo.* — prioridad.
3. **Segment the network so one host cannot reach the database.** — *Segmenta la red para que un equipo no llegue a la base de datos.* — segmentación.
4. **Apply least privilege: interns get read-only access.** — *Aplica mínimo privilegio: los becarios tienen acceso de solo lectura.* — permisos.
5. **Patch management reduced the exposure window to seven days.** — *La gestión de parches redujo la ventana de exposición a siete días.* — proceso.
6. **Backups are the last line of defence against ransomware.** — *Las copias son la última línea de defensa contra el ransomware.* — recuperación.
7. **This control mitigates the risk but does not remove it.** — *Este control mitiga el riesgo pero no lo elimina.* — límite.
8. **Residual risk is low after segmentation and monitoring.** — *El riesgo residual es bajo tras la segmentación y la monitorización.* — cierre.
9. **We suggest rotating the keys and reviewing access monthly.** — *Sugerimos rotar las claves y revisar los accesos cada mes.* — suggest + gerundio.
10. **Action owner: the platform team; due 30 June.** — *Responsable: el equipo de plataforma; fecha límite: 30 de junio.* — seguimiento.

**Guion modelo (60 s).** *We recommend enforcing MFA first: it is the quickest win. Then we should segment the network and apply least privilege, so one compromised host cannot reach the database. Monitoring covers detection, and backups cover recovery. Residual risk is low, and the platform team owns the rollout by 30 June.*

## 4. Errores típicos de hispanohablantes

1. ✗ *We recommend to implement MFA.* · ✓ **We recommend implementing MFA.** — *recommend* + gerundio.
2. ✗ *We suggest to rotate the keys.* · ✓ **We suggest rotating the keys.** — igual con *suggest*.
3. ✗ *This measure mitigates the vulnerability.* · ✓ **This measure mitigates the risk; the vulnerability still needs a patch.** — se mitiga el riesgo, se remedia la falla.
4. ✗ *Sensible data must be encrypted.* · ✓ **Sensitive data must be encrypted.** — *sensible* es sensato.
5. ✗ *We should to segment the network.* · ✓ **We should segment the network.** — *should* + infinitivo sin *to*.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| mitigate | /ˈmɪtɪɡeɪt/ | mitigar | bajar probabilidad o impacto. |
| remediate | /rɪˈmiːdieɪt/ | remediar | corregir la causa. |
| harden | /ˈhɑːdn/ | endurecer | reducir la superficie de ataque. |
| least privilege | /ˌliːst ˈprɪvəlɪdʒ/ | mínimo privilegio | acceso justo. |
| segmentation | /ˌseɡmenˈteɪʃn/ | segmentación | separar redes. |
| defense in depth | /dɪˈfens ɪn ˈdepθ/ | defensa en profundidad | término NIST; en británico, *defence*. |
| residual risk | /rɪˈzɪdjuəl rɪsk/ | riesgo residual | lo que queda. |
| patch management | /ˈpætʃ ˈmænɪdʒmənt/ | gestión de parches | ciclo de actualización. |
| backup | /ˈbækʌp/ | copia de seguridad | recuperación. |
| access control | /ˈækses kənˈtrəʊl/ | control de acceso | quién entra y a qué. |
| sensitive data | /ˈsensətɪv ˈdeɪtə/ | datos sensibles | no *sensible*. |
| monitoring | /ˈmɒnɪtərɪŋ/ | monitorización | vigilancia continua. |

## Fuentes

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework) — funciones de identificar, proteger, detectar y responder.
- [CIS Controls](https://www.cisecurity.org/controls) — medidas concretas y priorizadas.
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — controles prácticos por tema.
- [Cambridge Dictionary](https://dictionary.cambridge.org/) — *recommend* y *suggest* + gerundio.
