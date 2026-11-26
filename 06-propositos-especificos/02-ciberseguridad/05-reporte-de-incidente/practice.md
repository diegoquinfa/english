# Reporte de incidente · práctica

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para ciberseguridad
- **Clase:** 5 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Políticas y procedimientos de seguridad](../04-politicas-y-procedimientos/README.md) · [La pasiva avanzada (B2)](../../../04-b2-intermedio-alto/03-pasiva-avanzada/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** escribir una línea de tiempo de incidente clara y ordenada.

> Ejercicios y autoevaluación. La explicación está en [guide.md](guide.md) y la lección en [lesson.html](lesson.html).

## 0. Diagnóstico: ¿ya lo sabes?

1. ¿Qué cuatro partes tiene un informe de incidente?
2. ¿Qué tiempo usas para un hecho anterior a la detección?
3. ¿Cuándo conviene la pasiva en un informe?

<details><summary>Respuestas del diagnóstico</summary>

1. Resumen, línea de tiempo, causa raíz y acciones.
2. Pasado perfecto: *had been compromised*.
3. Cuando no sabes quién actuó o el foco es el sistema dañado.

</details>

## 6. Práctica guiada

**A. Completa con el tiempo correcto: pasado simple o pasado perfecto.**

1. 09:14 — The IDS ___ (flag) a login from an unusual location.
2. The account ___ (be) compromised two days earlier.
3. 09:30 — The account ___ (lock) and the session ___ (terminate).
4. The analyst ___ (confirm) the alert before the account was locked.
5. No evidence of exfiltration ___ (find).

**B. Ordena y une la cronología en una sola frase por línea.**

1. 09:18 / the SOC / confirm the alert / open INC-2291
2. 10:05 / the team / patch the vulnerability / before 11:40
3. the password / leak / two weeks earlier / the login
4. 09:30 / lock the account / terminate the session
5. the mailbox / access / at 09:22 / by an unknown IP

**C. Elige la opción correcta.**

1. «The mailbox was accessed ___ 09:22.» — a) in · b) on · c) at · d) by
2. «The account had been compromised two days ___.» — a) ago · b) earlier · c) since · d) later
3. «The session ___ at 09:30.» — a) terminated · b) was terminated · c) terminates · d) terminating
4. «We need ___ before we close the ticket.» — a) evidences · b) an evidence · c) evidence · d) some evidences
5. «The IDS ___ the first alert.» — a) raise · b) raised · c) raising · d) raises

<details><summary>Respuestas</summary>

A1. flagged · A2. had been · A3. was locked / was terminated · A4. had confirmed · A5. was found
B1. 09:18 — The SOC confirmed the alert and opened INC-2291. · B2. 10:05 — The team patched the vulnerability before 11:40. · B3. The password had leaked two weeks before the login. · B4. 09:30 — The account was locked and the session was terminated. · B5. The mailbox was accessed at 09:22 from an unknown IP.
C1. c · C2. b · C3. b · C4. c · C5. b

</details>

## 7. Autoevaluación

1. ¿Qué va primero en un informe de incidente? — a) la causa raíz · b) la línea de tiempo · c) las acciones · d) el resumen
2. «By the time the SOC opened the ticket, the account ___ compromised two days earlier.» — a) was · b) had been · c) has been · d) is
3. «The incident was detected ___ 14 March ___ 09:14.» — a) on / at · b) in / on · c) at / in · d) on / on
4. ¿Qué tiempo usas para la secuencia principal? — a) presente · b) futuro · c) pasado simple · d) condicional
5. «No evidence of exfiltration ___ found.» — a) were · b) are · c) have · d) was
6. «The credentials ___ from an unknown IP.» — a) were used · b) used · c) were using · d) use
7. «The attacker ___ the mailbox.» — a) accessed to · b) accessed · c) accessed at · d) accessed in
8. ¿Qué palabra es incontable? — a) credential · b) timeline · c) evidence · d) report

<details><summary>Respuestas y por qué</summary>

1. d) el resumen — El lector necesita impacto y alcance antes del detalle.
2. b) had been — El hecho es anterior a la detección.
3. a) on / at — Fecha con *on*, hora con *at*.
4. c) pasado simple — Ordena los hechos de la línea de tiempo.
5. d) was — *Evidence* es incontable y el sujeto es singular.
6. a) were used — Pasiva: no sabemos quién las usó.
7. b) accessed — *Access* es transitivo, sin *to*.
8. c) evidence — No lleva plural ni artículo indefinido.

</details>

## 8. Producción libre

- **Escritura (80–120 palabras):** escribe un informe breve con resumen, cuatro líneas de tiempo con hora, causa raíz y una acción. Usa pasado simple, un pasado perfecto y una pasiva.
- **Oral (60 s):** cuenta el incidente en orden, de la detección a la contención.
- **Checklist:** ¿hay hora en cada línea? · ¿usé *had* solo para lo anterior? · ¿evité inventar al actor? · ¿distinguí detección de contención?

## 9. Preguntas para tu tutor IA

1. "Review my incident timeline for tense errors. [paste it]"
2. "Rewrite these lines in the passive where the actor is unknown. [paste them]"
3. "Give me a five-line timeline with one past perfect and one passive."
4. "Check my summary: does it state what, when and impact in three sentences?"
5. "Explain detected, contained, eradicated and recovered with one example each."

## 10. Repaso espaciado

- **Mañana:** escribe de memoria el orden del informe y dos verbos de contención.
- **En una semana:** toma un incidente real de las noticias y redacta cinco líneas de tiempo.
- **En un mes:** revisa tu informe y marca cada hecho que no tenga evidencia.
