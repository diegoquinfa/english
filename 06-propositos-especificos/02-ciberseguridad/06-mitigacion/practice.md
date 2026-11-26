# Mitigación y protección de datos · práctica

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para ciberseguridad
- **Clase:** 6 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Reporte de incidente](../05-reporte-de-incidente/README.md) · [Collocations (B2)](../../../04-b2-intermedio-alto/05-lexico-avanzado/01-collocations/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** proponer medidas de seguridad con verbos y estructuras correctas.

> Ejercicios y autoevaluación. La explicación está en [guide.md](guide.md) y la lección en [lesson.html](lesson.html).

## 0. Diagnóstico: ¿ya lo sabes?

1. ¿Qué diferencia hay entre mitigar y remediar?
2. ¿Se dice *recommend to enforce* o *recommend enforcing*?
3. ¿Qué es el riesgo residual?

<details><summary>Respuestas del diagnóstico</summary>

1. Mitigar baja el riesgo; remediar corrige la causa.
2. *Recommend enforcing*: *recommend* pide gerundio.
3. El riesgo que queda después de aplicar los controles.

</details>

## 6. Práctica guiada

**A. Completa con mitigate, remediate, harden, residual risk o least privilege.**

1. The patch will ___ the flaw in the login form.
2. MFA will ___ the risk of account takeover.
3. Apply ___: new staff start with read-only access.
4. We accept a small ___ after the controls are in place.
5. ___ the servers by removing unused services.

**B. Reescribe con recommend, suggest o consider + gerundio.**

1. *We recommend that we implement MFA.*
2. *I suggest that you rotate the keys.*
3. *You should consider that you disable the old portal.*
4. *We recommend that the team segments the network.*
5. *I suggest that we review access monthly.*

**C. Elige la opción correcta.**

1. «This control ___ the risk but does not remove it.» — a) remediates · b) mitigates · c) contains · d) monitors
2. «We accept a small ___ after the controls.» — a) residual risk · b) defense in depth · c) patch · d) backup
3. «Playbooks are a control for the ___ phase.» — a) prevent · b) detect · c) respond · d) harden
4. «___ : read-only access for interns.» — a) Harden · b) Least privilege · c) Segmentation · d) Monitoring
5. «One compromised host must not reach the database; use ___.» — a) least privilege · b) monitoring · c) segmentation · d) patch management

<details><summary>Respuestas</summary>

A1. remediate · A2. mitigate · A3. least privilege · A4. residual risk · A5. Harden
B1. We recommend implementing MFA. · B2. I suggest rotating the keys. · B3. Consider disabling the old portal. · B4. We recommend segmenting the network. · B5. I suggest reviewing access monthly.
C1. b · C2. a · C3. c · C4. b · C5. c

</details>

## 7. Autoevaluación

1. «We recommend ___ MFA on every session.» — a) to enforce · b) enforcing · c) enforce · d) enforced
2. Mitigar significa… — a) reducir probabilidad o impacto · b) eliminar la causa · c) detectar el ataque · d) documentar el incidente
3. «Apply ___: interns get read-only access.» — a) defense in depth · b) patch management · c) least privilege · d) residual risk
4. «___ data must be encrypted.» — a) Sensible · b) Sensational · c) Sensed · d) Sensitive
5. «We suggest ___ the keys monthly.» — a) rotating · b) to rotate · c) rotate · d) rotated
6. ¿Qué control detecta? — a) MFA · b) backups · c) IDS · d) least privilege
7. «___ risk is what remains after the controls.» — a) Sensitive · b) Segmented · c) Hardened · d) Residual
8. «We should ___ the network.» — a) to segment · b) segment · c) segmenting · d) segmented

<details><summary>Respuestas y por qué</summary>

1. b) enforcing — *Recommend* pide gerundio.
2. a) reducir probabilidad o impacto — Remediar es corregir la causa.
3. c) least privilege — El acceso mínimo es la definición.
4. d) Sensitive — *Sensible* significa sensato.
5. a) rotating — *Suggest* + gerundio.
6. c) IDS — Detecta tráfico sospechoso; los demás previenen o recuperan.
7. d) Residual — Es lo que queda tras los controles.
8. b) segment — *Should* + infinitivo sin *to*.

</details>

## 8. Producción libre

- **Escritura (80–120 palabras):** propone tres medidas para un incidente reciente. Usa *recommend* + gerundio, una medida de prevención, una de detección y el riesgo residual con dueño y fecha.
- **Oral (60 s):** presenta las medidas a un responsable no técnico y explica qué baja el riesgo y qué no.
- **Checklist:** ¿usé gerundio tras *recommend*? · ¿separé mitigar de remediar? · ¿dije el riesgo residual? · ¿nombré dueño y plazo?

## 9. Preguntas para tu tutor IA

1. "Rewrite these proposals with recommend or suggest + gerund. [paste them]"
2. "Check whether I used mitigate, remediate and contain correctly. [paste it]"
3. "Give me three mitigations for ransomware with one quick win and one long-term control."
4. "Explain residual risk to a non-technical manager in four sentences."
5. "Review my mitigation plan: does each action have an owner and a date?"

## 10. Repaso espaciado

- **Mañana:** escribe cinco medidas con *recommend* + gerundio.
- **En una semana:** toma un aviso de CISA y propone dos mitigaciones con riesgo residual.
- **En un mes:** revisa un plan propio y comprueba dueños, plazos y prioridades.
