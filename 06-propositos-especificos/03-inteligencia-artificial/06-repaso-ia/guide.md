# Repaso: explica un sistema de IA · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para inteligencia artificial
- **Clase:** 6 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Roles profesionales en IA](../05-roles-en-ia/README.md) · [Escribir prompts en inglés](../04-prompts-en-ingles/README.md)
- **Tiempo estimado:** 45 min

> **Al terminar esta clase deberías poder:** presentar un sistema en 2 minutos.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Una explicación de dos minutos tiene cinco movimientos: problema, sistema, evidencia, limitación y siguiente paso. Cada afirmación lleva un número o un ejemplo. La estructura sirve para una entrevista, una demo y la lectura de un paper.

## 2. Explicación

### 2.1 Los cinco movimientos

Empieza por el *problem* y el usuario: a quién ayuda y qué duele. Sigue con el *system*: las etapas del *pipeline*. Después la *evidence*: una métrica y un *baseline*. Reconoce una *limitation* real. Cierra con el *next step*. El orden no es decorativo: sin problema, el sistema no significa nada; sin evidencia, no es creíble.

| Movimiento | Tiempo | Frase |
|---|---|---|
| problem | 20 s | Let me start with the problem. |
| system | 40 s | Our system has three stages. |
| evidence | 30 s | To give you one number... |
| limitation | 15 s | One limitation is... |
| next step | 15 s | Next, we plan to... |

### 2.2 Señales de recorrido

El oyente necesita saber dónde está. Usa *First*, *Then*, *After that*, *Finally*. Para pasar a un dato: *To give you one number*. Para comparar: *compared with the baseline*. Para cerrar: *To sum up*. Estas frases compran tiempo y ordenan la charla; no las traduzcas literalmente del español.

### 2.3 Un número por afirmación

"Es muy preciso" no dice nada. "Alcanza un 92 % de accuracy en el test set, frente a un 85 % del baseline" sí. Cada afirmación fuerte necesita una cifra, un conjunto de datos y una comparación. Si no tienes el número, di *I don't have the exact figure here*; nunca inventes.

### 2.4 Cerrar y responder

Cierra con *To sum up* y una frase de impacto. Después abre preguntas: *Any questions?* Si no sabes, di *That's a good question. Let me check and get back to you.* Evita *revolutionary*, *100% accurate* y *perfect*: los sistemas reales tienen límites, y reconocerlos da credibilidad.

> To sum up, the system resolves 40% of tickets, compared with 25% for the baseline.

### Contraste con el español

El español encadena "en primer lugar, en segundo lugar, por último"; el inglés prefiere *First, Then, Finally*. "Por otro lado" no es *on the other side* sino *on the other hand*. "Actualmente" es *currently*, no *actually* (que significa "en realidad"). "Explicar a alguien" es *explain to someone*, y "funciona bien" es *it works well*, no *it works good*.

## 3. Ejemplos

1. **Let me start with the problem: support teams answer the same questions every day.** — *Empiezo por el problema: los equipos de soporte responden las mismas preguntas cada día.* — problema.
2. **Our system has three stages: ingestion, retrieval and generation.** — *Nuestro sistema tiene tres etapas: ingesta, recuperación y generación.* — sistema.
3. **To give you one number, it resolves 40% of tickets without a human.** — *Un dato: resuelve el 40 % de los tickets sin intervención humana.* — evidencia.
4. **The baseline resolves 25%, so the gain is 15 points.** — *La referencia resuelve el 25 %, así que la mejora es de 15 puntos.* — comparación.
5. **The main trade-off is latency versus accuracy.** — *El principal compromiso es latencia frente a precisión.* — trade-off.
6. **One limitation is that the model only covers English tickets.** — *Una limitación es que el modelo solo cubre tickets en inglés.* — limitación.
7. **Next, we plan to add multilingual support.** — *Después, planeamos añadir soporte multilingüe.* — siguiente paso.
8. **To sum up, the system is faster, cheaper and easier to monitor.** — *En resumen, el sistema es más rápido, más barato y más fácil de monitorizar.* — cierre.
9. **That's a good question. Let me check the exact figure.** — *Buena pregunta. Déjame comprobar la cifra exacta.* — responder sin inventar.
10. **Any questions before I show the demo?** — *¿Alguna pregunta antes de que muestre la demo?* — abrir preguntas.

**Guion modelo (2 min).** *Let me start with the problem: support teams answer the same questions every day. Our system has three stages: ingestion, retrieval and generation. To give you one number, it resolves 40% of tickets without a human, compared with 25% for the baseline. The main trade-off is latency versus accuracy. One limitation is that it only covers English tickets. Next, we plan to add multilingual support. To sum up, the system is faster, cheaper and easier to monitor. Any questions?*

## 4. Errores típicos de hispanohablantes

1. ✗ *First of all, I will explain you the system.* · ✓ **First, let me explain the system.** — *explain* no lleva objeto indirecto sin *to*.
2. ✗ *It works good.* · ✓ **It works well.** — *well* es el adverbio.
3. ✗ *In a first moment, we used a baseline.* · ✓ **At first, we used a baseline.** — *at first*.
4. ✗ *It depends of the data.* · ✓ **It depends on the data.** — *depend on*.
5. ✗ *Finally, I want to say that it is very good.* · ✓ **To sum up, it performs well on real tickets.** — cierre concreto, sin relleno.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| overview | /ˈəʊvəvjuː/ | visión general | empieza la charla. |
| pipeline | /ˈpaɪplaɪn/ | flujo del sistema | etapas encadenadas. |
| trade-off | /ˈtreɪd ɒf/ | compromiso | ganar una cosa y perder otra. |
| limitation | /ˌlɪmɪˈteɪʃn/ | limitación | límite honesto. |
| impact | /ˈɪmpækt/ | impacto | efecto en el usuario. |
| latency | /ˈleɪtənsi/ | latencia | tiempo de respuesta. |
| baseline | /ˈbeɪslaɪn/ | referencia | resultado que superas. |
| metric | /ˈmetrɪk/ | métrica | número que mide. |
| deployment | /dɪˈplɔɪmənt/ | despliegue | puesta en producción. |
| stakeholder | /ˈsteɪkhəʊldə/ | parte interesada | quien decide o usa. |
| evidence | /ˈevɪdəns/ | evidencia | dato que sostiene una afirmación. |
| next step | /ˌnekst ˈstep/ | siguiente paso | qué viene después. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA y uso de *latency*, *trade-off* e *impact*.
- [YouGlish](https://youglish.com/) — escucha *to sum up* y *one limitation* en demos reales.
- [BBC Learning English](https://www.bbc.co.uk/learningenglish/) — presentar y cerrar una exposición breve.
- [Purdue OWL](https://owl.purdue.edu/) — estructura y claridad en presentaciones técnicas.
