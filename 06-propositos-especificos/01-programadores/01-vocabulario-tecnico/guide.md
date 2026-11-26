# Vocabulario técnico esencial para developers · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para programadores
- **Clase:** 1 de 8
- **Estado:** escrita
- **Prerrequisitos:** [Entrevista de trabajo básica (B1)](../../../03-b1-intermedio/10-conversacion/10-entrevista-basica/README.md) · [Sugerir, proponer y negociar (B1)](../../../03-b1-intermedio/10-conversacion/07-hacer-sugerencias/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** nombrar conceptos de software con precisión.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

En una reunión técnica no basta con decir "the thing" o "the problem". Cada artefacto tiene su nombre y su estado: un *bug* no es un *issue*, y un *deploy* no es un *release*. Además, *software*, *code* y *feedback* son incontables: nunca llevan plural.

## 2. Explicación

### 2.1 Los artefactos del trabajo diario

Cada pieza de trabajo tiene su nombre. Guardas el *code* en un *repository*, trabajas en una *branch* y guardas tus cambios en un *commit*. Cuando terminas, abres un *pull request* para que otro revise el *code*. Si dos ramas cambian lo mismo, haces un *merge*.

| Palabra | Qué es |
|---|---|
| repository | la carpeta del proyecto con su historial. |
| branch | una línea de trabajo paralela. |
| commit | un cambio guardado con mensaje. |
| merge | unir dos ramas. |

### 2.2 El camino hasta producción

El *code* pasa por etapas con nombres distintos. Un *build* compila el código en un ejecutable. Un *deploy* lo instala en un servidor. Un *release* lo publica para los usuarios. Muchos equipos tienen varios *environments*: *development*, *staging* y *production*.

> The build passed, but the deploy failed in staging. We will not release today.

### 2.3 Bug, issue, feature y ticket

Un *bug* es un defecto: el software hace algo incorrecto. Un *feature* es una capacidad nueva. Un *issue* es cualquier trabajo registrado, sea bug o feature. Un *ticket* es la entrada concreta en el sistema de seguimiento. Un *bug* puede ser un *issue*, y un *feature* también.

### 2.4 Incontables y falsos amigos

*Software*, *code*, *feedback*, *information* y *documentation* son incontables. No digas *softwares* ni *codes*. Si necesitas contar, usa *a piece of code* o *two items of feedback*.

Cuidado con los falsos amigos: *library* es una biblioteca de código, no una librería; *actual* significa real o vigente, no actual; *support* es dar soporte, no aguantar.

### Contraste con el español

El español pluraliza lo que el inglés no: "códigos", "softwares", "informaciones". En inglés esas palabras son masa. También el español dice "subir a producción"; el inglés separa *deploy* (instalar) de *release* (publicar). Y "arreglar un bug" es *fix a bug*, no *repair*.

## 3. Ejemplos

1. **The build is green; the deploy to staging is pending.** — *La compilación pasa; el despliegue a staging está pendiente.* — build frente a deploy.
2. **I opened a pull request on the feature branch.** — *Abrí un pull request en la rama de la funcionalidad.* — branch y pull request.
3. **This ticket is a bug, not a feature request.** — *Este ticket es un bug, no una petición de funcionalidad.* — bug frente a feature.
4. **We merged develop into main and released version 2.1.** — *Fusionamos develop en main y publicamos la versión 2.1.* — merge y release.
5. **Can you review my code before I commit?** — *¿Puedes revisar mi código antes de que haga commit?* — review y commit.
6. **The issue is still open in the tracker.** — *El issue sigue abierto en el gestor.* — issue como trabajo registrado.
7. **We need more feedback from the QA team.** — *Necesitamos más feedback del equipo de QA.* — feedback incontable.
8. **I found a bug in the login flow.** — *Encontré un bug en el flujo de login.* — bug más flow.
9. **The staging environment uses a separate database.** — *El entorno de staging usa otra base de datos.* — environment.
10. **fix: handle null user in login (#142)** — *fix: manejar usuario nulo en el login (#142).* — mensaje de commit real.

**Guion modelo (60 s).** *Yesterday I pushed three commits to the feature branch. The build is green, but the deploy to staging is blocked by a database issue. I opened a pull request, and I am waiting for one code review. No release today.*

## 4. Errores típicos de hispanohablantes

1. ✗ *We need more softwares.* · ✓ **We need more software.** — *software* es incontable.
2. ✗ *Please repair this bug.* · ✓ **Please fix this bug.** — se arregla un bug con *fix*.
3. ✗ *The actual version is 2.1.* · ✓ **The current version is 2.1.** — *actual* significa real, no vigente.
4. ✗ *This codes are hard to read.* · ✓ **This code is hard to read.** — *code* es incontable y singular.
5. ✗ *We deployed the app in production.* · ✓ **We deployed the app to production.** — *deploy to* un entorno.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| repository | /rɪˈpɒzətri/ | repositorio | el proyecto y su historial. |
| branch | /brɑːntʃ/ | rama | línea de trabajo paralela. |
| commit | /kəˈmɪt/ | commit | cambio guardado. |
| merge | /mɜːdʒ/ | fusión | unir dos ramas. |
| deploy | /dɪˈplɔɪ/ | desplegar | instalar en un servidor. |
| release | /rɪˈliːs/ | publicación | versión para usuarios. |
| build | /bɪld/ | compilación | código convertido en ejecutable. |
| issue | /ˈɪʃuː/ | incidencia | trabajo registrado. |
| bug | /bʌɡ/ | fallo | defecto del software. |
| feature | /ˈfiːtʃə/ | funcionalidad | capacidad nueva. |
| environment | /ɪnˈvaɪrənmənt/ | entorno | development, staging, production. |
| codebase | /ˈkəʊdbeɪs/ | base de código | todo el código del proyecto. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA y uso de *software*, *code* y *feedback*.
- [English Grammar Today (Cambridge)](https://dictionary.cambridge.org/grammar/british-grammar/) — sustantivos contables e incontables.
- [YouGlish](https://youglish.com/) — escucha *deploy*, *merge* y *commit* en charlas reales.
- [Longman Communication 3000](https://www.ldoceonline.com/) — frecuencia de las palabras técnicas más comunes.
