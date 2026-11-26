# Hablar de system design · práctica

- **Nivel:** Propósitos específicos
- **Curso:** Entrevistas técnicas en inglés
- **Clase:** 3 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Método STAR](../02-metodo-star/README.md) · [Entrevista técnica (programadores)](../../01-programadores/06-entrevista-tecnica/README.md)
- **Tiempo estimado:** 45 min

> **Al terminar esta clase deberías poder:** estructurar una respuesta técnica.

> Ejercicios y autoevaluación. La explicación está en [guide.md](guide.md) y la lección en [lesson.html](lesson.html).

## 0. Diagnóstico: ¿ya lo sabes?

1. ¿Cuáles son los cinco pasos de una respuesta de diseño?
2. ¿Qué diferencia hay entre *latency* y *throughput*?
3. ¿Qué dices al cerrar una respuesta de diseño?

<details><summary>Respuestas del diagnóstico</summary>

1. Requisitos, escala, alto nivel, profundización y cierre.
2. *Latency* es el tiempo de una petición; *throughput* es cuántas peticiones por segundo.
3. Los cuellos de botella y los *trade-offs* del diseño.

</details>

## 6. Práctica guiada

**A. Completa con la palabra correcta: requirements, throughput, latency, cache, bottleneck.**

1. Let me clarify the ___ first.
2. We need to estimate the ___ before choosing a database.
3. Read ___ matters more than average speed.
4. A ___ in front of the database reduces hot reads.
5. The single writer is the ___.

**B. Corrige la frase.**

1. *I would to add a cache.*
2. *It depends of the traffic.*
3. *We can to shard the database.*
4. *Actually, the system has one database.*
5. *The system is very fast and very robust.*

**C. Elige la opción correcta.**

1. "It depends ___ the read/write ratio." — a) of · b) on · c) in · d) at
2. "I would ___ a queue for writes." — a) to add · b) adding · c) add · d) added
3. "We can ___ by user ID." — a) to shard · b) sharding · c) shard · d) sharded
4. "___ the system has one database." — a) Actually · b) Currently · c) Actual · d) Current
5. "The trade-off is consistency ___ availability." — a) with · b) of · c) to · d) for

<details><summary>Respuestas</summary>

A1. requirements · A2. throughput · A3. latency · A4. cache · A5. bottleneck
B1. I would add a cache. · B2. It depends on the traffic. · B3. We can shard the database. · B4. Currently, the system has one database. · B5. The system handles ten thousand writes per second.
C1. b · C2. c · C3. c · C4. b · C5. d

</details>

## 7. Autoevaluación

1. ¿Cuál es el primer paso? — a) Draw boxes. · b) Choose a database. · c) Clarify requirements. · d) Estimate the cost.
2. "It depends ___ the traffic." — a) on · b) of · c) in · d) at
3. "I would ___ a cache." — a) to add · b) adding · c) added · d) add
4. ¿Qué significa *throughput*? — a) latencia · b) rendimiento · c) disponibilidad · d) consistencia
5. "We can ___ the database by user ID." — a) to shard · b) sharding · c) shard · d) sharded
6. "___, the system has one database." — a) Currently · b) Actual · c) Actually · d) Current
7. ¿Qué cierra una respuesta de diseño? — a) más cajas · b) trade-offs y cuellos de botella · c) el código completo · d) el precio
8. "The trade-off is consistency ___ availability." — a) with · b) of · c) to · d) for

<details><summary>Respuestas y por qué</summary>

1. c) Clarify requirements — sin requisitos no hay diseño.
2. a) on — *depend on*.
3. d) add — *would* más verbo base.
4. b) rendimiento — trabajo por unidad de tiempo.
5. c) shard — modal más verbo base.
6. a) Currently — *actualmente*, no *actually*.
7. b) trade-offs y cuellos de botella — cierre técnico.
8. d) for — *consistency for availability*.

</details>

## 8. Producción libre

- **Escritura (100–140 palabras):** esquema de cinco pasos para diseñar un acortador de URLs. Incluye una estimación y un *trade-off*.
- **Oral (5 min):** presenta el diseño en voz alta. Cronometra cada paso.
- **Checklist:** ¿aclaré requisitos? · ¿di cifras? · ¿profundicé en un solo componente? · ¿nombré el cuello de botella?

## 9. Preguntas para tu tutor IA

1. "Ask me to design a URL shortener and evaluate my five-step structure."
2. "Check my assumptions and estimates in this design: [paste it]"
3. "Give me ten phrases to describe trade-offs and bottlenecks."
4. "Where did I speak too long without a question or a number? [paste transcript]"
5. "Play a senior interviewer and challenge my database choice."

## 10. Repaso espaciado

- **Mañana:** explica los cinco pasos sin mirar la guía.
- **En una semana:** diseña un sistema pequeño en cinco minutos y grábalo.
- **En un mes:** repite el mismo diseño con otra escala y compara decisiones.
