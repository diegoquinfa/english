# Hablar de system design · guía

- **Nivel:** Propósitos específicos
- **Curso:** Entrevistas técnicas en inglés
- **Clase:** 3 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Método STAR](../02-metodo-star/README.md) · [Entrevista técnica (programadores)](../../01-programadores/06-entrevista-tecnica/README.md)
- **Tiempo estimado:** 45 min

> **Al terminar esta clase deberías poder:** estructurar una respuesta técnica.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Un *system design* hablado no se gana dibujando cajas: se gana con orden. Cinco pasos: aclarar requisitos, estimar escala, proponer un diseño de alto nivel, profundizar en un componente y cerrar con cuellos de botella y *trade-offs*. Habla mientras piensas; el silencio no demuestra nada.

## 2. Explicación

### 2.1 Los cinco pasos

| Paso | Tiempo | Qué haces |
|---|---:|---|
| Requisitos | 5 min | Preguntas y supuestos. |
| Escala | 5 min | Cifras de tráfico y almacenamiento. |
| Alto nivel | 10 min | Cliente, API, servicio y datos. |
| Profundización | 15 min | Un componente a fondo. |
| Cierre | 10 min | Cuellos de botella y *trade-offs*. |

El orden importa. Si empiezas por la base de datos, defiendes una solución antes de entender el problema.

### 2.2 Aclarar antes de dibujar

Pregunta por el uso real: *How many daily users? Is the workload read-heavy or write-heavy? Do we need strong consistency?* Y declara tus supuestos en voz alta: *I'll assume a read-heavy workload, about ten to one.* Un supuesto explícito se puede corregir; uno silencioso se convierte en error.

### 2.3 Estimar en voz alta

Una cifra aproximada vale más que un adjetivo. *At ten thousand requests per second, one database is not enough.* Di la unidad: peticiones por segundo, gigabytes al día, milisegundos de latencia. No necesitas precisión: necesitas orden de magnitud.

### 2.4 Alto nivel y una profundización

Dibuja o nombra los bloques mínimos: *client*, *load balancer*, *API service*, *database*. Luego elige un componente y profundiza: *Let me deep-dive into the write path.* Ahí demuestras conocimiento técnico sin perder la estructura.

### 2.5 Cerrar con trade-offs

Todo diseño tiene un coste. Nómbralo: *The trade-off is consistency for availability*, *a cache speeds up reads but adds staleness*. Y señala el cuello de botella: *The bottleneck is the single writer; we could shard by user ID.*

### Contraste con el español

*Depende de* es *it depends on*, no *of*. *Actualmente* es *currently*; *actually* significa "en realidad". *Asumir* en el sentido de dar por cierto es *assume*, y conviene decirlo: *I'll assume*. *Yo haría* es *I would do*, con verbo base: *I would add*, nunca *I would to add*.

## 3. Ejemplos

1. **Let me clarify the requirements first.** — *Déjame aclarar los requisitos primero.* — abre con orden.
2. **How many daily active users should we support?** — *¿Cuántos usuarios activos diarios debemos soportar?* — requisito.
3. **I'll assume a read-heavy workload, around ten to one.** — *Supongo una carga con más lecturas, alrededor de diez a uno.* — supuesto explícito.
4. **At ten thousand requests per second, one database is not enough.** — *Con diez mil peticiones por segundo, una base de datos no basta.* — estimación.
5. **I'd start with a load balancer, an API service and a database.** — *Empezaría con un balanceador, un servicio de API y una base de datos.* — alto nivel.
6. **We can add a cache in front of the database for hot reads.** — *Podemos añadir una caché delante de la base de datos para lecturas frecuentes.* — componente.
7. **Let me deep-dive into the write path.** — *Déjame profundizar en la ruta de escritura.* — profundización.
8. **The trade-off is consistency for availability.** — *La compensación es consistencia por disponibilidad.* — coste.
9. **The bottleneck is the single writer; we could shard by user ID.** — *El cuello de botella es el escritor único; podríamos fragmentar por ID de usuario.* — mejora.
10. **To sum up: a cache for reads and a queue for writes.** — *En resumen: caché para lecturas y cola para escrituras.* — cierre.

**Guion modelo (60 s).** *Let me clarify the requirements first. I'll assume a read-heavy workload, about ten to one. At ten thousand requests per second, one database is not enough. I'd start with a load balancer, an API service and a database. We can add a cache for hot reads. The trade-off is freshness for speed, and the bottleneck is the single writer.*

## 4. Errores típicos de hispanohablantes

1. ✗ *I would to add a cache.* · ✓ **I would add a cache.** — *would* más verbo base.
2. ✗ *It depends of the traffic.* · ✓ **It depends on the traffic.** — *depend on*.
3. ✗ *We can to shard the database.* · ✓ **We can shard the database.** — modal más verbo base.
4. ✗ *Actually, the system has one database.* · ✓ **Currently, the system has one database.** — *actualmente* es *currently*.
5. ✗ *The system is very fast and very robust.* · ✓ **The system handles ten thousand writes per second.** — cifra en vez de adjetivo.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| requirements | /rɪˈkwaɪəmənts/ | requisitos | qué debe cumplir. |
| throughput | /ˈθruːpʊt/ | rendimiento | trabajo por unidad de tiempo. |
| latency | /ˈleɪtənsi/ | latencia | tiempo de respuesta. |
| cache | /kæʃ/ | caché | copia rápida de datos. |
| queue | /kjuː/ | cola | trabajo pendiente ordenado. |
| bottleneck | /ˈbɒtlnek/ | cuello de botella | límite del sistema. |
| trade-off | /ˈtreɪdɒf/ | compensación | ganar algo perdiendo otro. |
| assume | /əˈsjuːm/ | suponer | dar por cierto. |
| estimate | /ˈestɪmeɪt/ | estimar | calcular a ojo. |
| availability | /əˌveɪləˈbɪləti/ | disponibilidad | tiempo en servicio. |
| consistency | /kənˈsɪstənsi/ | consistencia | datos coherentes. |
| shard | /ʃɑːd/ | fragmentar | repartir datos. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA y colocaciones de *throughput*, *latency* y *trade-off*.
- [YouGlish](https://youglish.com/) — escucha *system design* en charlas técnicas reales.
- [English Grammar Today (Cambridge)](https://dictionary.cambridge.org/grammar/british-grammar/) — modales seguidos de verbo base.
- [BBC Learning English](https://www.bbc.co.uk/learningenglish/) — expresar supuestos y consecuencias.
