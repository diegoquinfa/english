# Documentación técnica: leer y escribir · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para programadores
- **Clase:** 5 de 8
- **Estado:** escrita
- **Prerrequisitos:** [Code review: pedir y recibir feedback (programadores)](../04-code-review/README.md) · [Pedir aclaración (B1)](../../../03-b1-intermedio/10-conversacion/04-pedir-aclaracion/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** entender READMEs y escribir los tuyos.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Un README responde cinco preguntas en orden: qué es, cómo se instala, cómo se usa, cómo se configura y cómo se contribuye. Las instrucciones van en imperativo: *Run the command*, no *you should run*. Si sabes leer esas cinco secciones, puedes usar cualquier librería; si sabes escribirlas, tu proyecto se entiende solo.

## 2. Explicación

### 2.1 Las cinco preguntas

Un buen README sigue un orden predecible. Primero *overview*: qué hace el proyecto. Después *installation*: qué instalar. Luego *usage*: cómo se usa. Sigue *configuration*: qué variables necesita. Y cierra con *contributing*: cómo se colabora.

| Sección | Pregunta que responde |
|---|---|
| Overview | ¿Qué es? |
| Installation | ¿Cómo lo instalo? |
| Usage | ¿Cómo lo uso? |
| Configuration | ¿Qué configuro? |
| Contributing | ¿Cómo colaboro? |

### 2.2 Instrucciones en imperativo

Las instrucciones se escriben con el verbo base al inicio: *Run the tests*, *Set the variable*, *Copy the file*. No uses *you should* ni el impersonal español "se ejecuta". El imperativo es más corto y más claro.

> Install the dependencies with `npm install`.

Si necesitas explicar el propósito, usa *To install, run…*.

### 2.3 Leer un README con preguntas

Antes de leer todo, busca los encabezados. Pregúntate: *What does it do? How do I install it? Which version do I need?* Los bloques de código y las palabras *Note* y *Warning* contienen lo importante. Si el README no responde una de las cinco preguntas, el proyecto está mal documentado.

### 2.4 Palabras de aviso

*Note* añade información. *Tip* da un consejo. *Warning* avisa de un riesgo. *Prerequisite* es lo que necesitas antes de empezar. *Deprecated* significa obsoleto: sigue funcionando, pero se eliminará. Ignorar un *Warning* o un *Deprecated* cuesta horas de depuración.

### Contraste con el español

El español técnico abusa del impersonal: "se ejecuta", "se debe configurar". El inglés prefiere el imperativo: *Run*, *Configure*. También "requisitos" se traduce como *requirements* o *prerequisites*, no *requisites*. Y "fichero" es *file*; "carpeta" es *folder* o *directory*.

## 3. Ejemplos

1. **## Installation** — *## Instalación* — *encabezado estándar de un README.*
2. **Run `npm install` to install the dependencies.** — *Ejecuta `npm install` para instalar las dependencias.* — *imperativo.*
3. **You need Node.js 18 or later.** — *Necesitas Node.js 18 o posterior.* — *prerequisite.*
4. **Note: this package is deprecated; use `new-client` instead.** — *Nota: este paquete está obsoleto; usa `new-client` en su lugar.* — *aviso.*
5. **Set the `API_KEY` environment variable before you start.** — *Configura la variable de entorno `API_KEY` antes de empezar.* — *configuración.*
6. **This library provides a simple client for the payment API.** — *Esta librería ofrece un cliente simple para la API de pagos.* — *overview.*
7. **To use the client, import it and call `createPayment`.** — *Para usar el cliente, impórtalo y llama a `createPayment`.* — *usage.*
8. **Warning: never commit your `.env` file.** — *Advertencia: nunca hagas commit de tu archivo `.env`.* — *riesgo.*
9. **See the contributing guide for the pull request process.** — *Consulta la guía de contribución para el proceso de pull request.* — *contributing.*
10. **For more examples, see the `examples` folder.** — *Para más ejemplos, consulta la carpeta `examples`.* — *enlace.*

**Guion modelo (60 s).** *This library provides a simple client for the payment API. To install it, run `npm install`. You need Node.js 18 or later. Set the `API_KEY` variable before you start, and see the examples folder for usage.*

## 4. Errores típicos de hispanohablantes

1. ✗ *You should run the command `npm install`.* · ✓ **Run `npm install`.** — imperativo, no *you should*.
2. ✗ *It is necessary to configure the variable.* · ✓ **Set the environment variable.** — directo y concreto.
3. ✗ *The requisites are in the file.* · ✓ **The requirements are in the README.** — *requirements*.
4. ✗ *For to install, execute the command.* · ✓ **To install, run the command.** — *To install*, sin *for to*.
5. ✗ *The documentation explains about the API.* · ✓ **The documentation explains the API.** — *explain* sin *about*.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| install | /ɪnˈstɔːl/ | instalar | poner en marcha. |
| dependency | /dɪˈpendənsi/ | dependencia | librería que necesitas. |
| configure | /kənˈfɪɡə/ | configurar | ajustar variables. |
| usage | /ˈjuːsɪdʒ/ | uso | cómo se emplea. |
| requirement | /rɪˈkwaɪəmənt/ | requisito | condición necesaria. |
| prerequisite | /ˌpriːˈrekwɪzɪt/ | prerrequisito | antes de empezar. |
| example | /ɪɡˈzɑːmpl/ | ejemplo | caso de uso. |
| warning | /ˈwɔːnɪŋ/ | advertencia | riesgo o peligro. |
| deprecated | /ˈdeprəkeɪtɪd/ | obsoleto | se eliminará. |
| maintainer | /meɪnˈteɪnə/ | mantenedor | quien cuida el proyecto. |
| contribute | /kənˈtrɪbjuːt/ | contribuir | aportar cambios. |
| repository | /rɪˈpɒzətri/ | repositorio | proyecto y su historial. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA de *prerequisite*, *deprecated* y *maintainer*.
- [English Grammar Today (Cambridge)](https://dictionary.cambridge.org/grammar/british-grammar/) — imperativo y verbos de instrucción.
- [YouGlish](https://youglish.com/) — escucha *deprecated* y *usage* en videos técnicos.
- [Purdue OWL](https://owl.purdue.edu/) — claridad, orden y párrafos en documentación.
