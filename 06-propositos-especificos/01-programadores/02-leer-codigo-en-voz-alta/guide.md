# Leer código en voz alta · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para programadores
- **Clase:** 2 de 8
- **Estado:** escrita
- **Prerrequisitos:** [Vocabulario técnico esencial (programadores)](../01-vocabulario-tecnico/README.md) · [Pedir aclaración (B1)](../../../03-b1-intermedio/10-conversacion/04-pedir-aclaracion/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** describir código con precisión.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Leer código en voz alta es traducir símbolos a palabras y una línea a una frase. Para eso necesitas dos cosas: el nombre exacto de cada signo (dot, slash, underscore) y la estructura "this function takes X and returns Y". Con esas dos piezas describes cualquier fragmento en una reunión.

## 2. Explicación

### 2.1 Del símbolo a la palabra

Cada signo tiene un nombre fijo. Memoriza estos ocho y podrás leer casi cualquier línea.

| Símbolo | Se dice | Ejemplo |
|---|---|---|
| `.` | dot | `user.name` → user dot name |
| `/` | slash | `src/utils` → src slash utils |
| `_` | underscore | `user_id` → user underscore id |
| `-` | hyphen | `read-only` → read hyphen only |
| `->` | arrow | `user -> name` → user arrow name |
| `()` | parentheses | `login()` → login parentheses |
| `[]` | brackets | `items[0]` → items bracket zero bracket |
| `{}` | braces | `{ id }` → braces id braces |

### 2.2 Leer identificadores

No deletrees un identificador normal. Separa por mayúsculas o guiones y di cada parte como palabra. `getUserById` se lee "get user by id". `is_valid_email` se lee "is valid email". La excepción son las siglas: `HTTPResponse` se lee "H-T-T-P response".

Los dos estilos tienen nombre: *camelCase* y *snake_case*. Saberlos te permite hablar del estilo en una revisión.

### 2.3 La frase de una función

La fórmula mínima es: **subject + takes + object + and returns + result**. *This function takes two parameters and returns a boolean.* No digas *receives* ni *gives back*: en código se usa *takes* y *returns*.

Distingue *parameter* de *argument*. El *parameter* es el nombre en la definición; el *argument* es el valor que pasas al llamar. *The first parameter is a string; we pass the user id as the first argument.*

### 2.4 El flujo en voz alta

Para describir varias líneas, usa marcadores de orden: *first*, *then*, *next*, *finally*. *First, it checks if the user is null. Then it loops over the orders. Finally, it returns the total.* Una frase por paso; no leas toda la función de golpe.

### Contraste con el español

El español dice "la función recibe y devuelve"; el inglés técnico prefiere *takes* y *returns*. También nombramos los signos distinto: "guion bajo" es *underscore*, "corchetes" son *brackets*, "llaves" son *braces* y "paréntesis" son *parentheses*. Y el orden cambia: *the first argument*, no *the argument first*.

## 3. Ejemplos

1. `const userName = user.name;` → **"const user name equals user dot name"** — *declaración con dot.*
2. `if (items.length === 0) return null;` → **"if items dot length triple equals zero, return null"** — *condición y retorno.*
3. `array.map(item => item.id)` → **"array dot map, item arrow item dot id"** — *arrow function.*
4. `def get_user(user_id):` → **"def get user, user underscore id"** — *snake_case en Python.*
5. `// TODO: handle the error` → **"comment, TODO, handle the error"** — *comentario.*
6. `SELECT * FROM users WHERE id = 1;` → **"select star from users where id equals one"** — *SQL en voz alta.*
7. `git checkout -b feature/login` → **"git checkout hyphen b feature slash login"** — *comando de terminal.*
8. `npm install --save-dev jest` → **"npm install hyphen hyphen save hyphen dev jest"** — *flags.*
9. `try { run(); } catch (error) { log(error); }` → **"try, braces run parentheses, catch, parentheses error, braces log error"** — *bloques.*
10. `https://api.example.com/v1/users` → **"H-T-T-P-S colon slash slash A-P-I dot example dot com slash v one slash users"** — *una URL.*

**Guion modelo (60 s).** *This function takes a user id as its only argument. First, it checks if the user is null. Then it loops over the orders and adds each total. Finally, it returns the sum as a number.*

## 4. Errores típicos de hispanohablantes

1. ✗ *This function receives two arguments.* · ✓ **This function takes two arguments.** — en código se usa *takes*.
2. ✗ *Read `userName` as "user en ay em ee".* · ✓ **Read it as "user name".** — camelCase se lee por palabras.
3. ✗ *`_` is "low dash".* · ✓ **`_` is "underscore".** — nombre estándar del signo.
4. ✗ *`[]` are "parentheses".* · ✓ **`[]` are "brackets".** — paréntesis son `()`.
5. ✗ *The argument is the name in the definition.* · ✓ **The parameter is the name; the argument is the value.** — distinción precisa.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| dot | /dɒt/ | punto | separa propiedades. |
| slash | /slæʃ/ | barra | rutas y divisiones. |
| underscore | /ˌʌndəˈskɔː/ | guion bajo | snake_case. |
| hyphen | /ˈhaɪfn/ | guion | palabras compuestas y flags. |
| arrow | /ˈærəʊ/ | flecha | `->` y `=>`. |
| bracket | /ˈbrækɪt/ | corchete | índices de listas. |
| brace | /breɪs/ | llave | bloques y objetos. |
| function | /ˈfʌŋkʃn/ | función | unidad de código. |
| argument | /ˈɑːɡjumənt/ | argumento | valor que se pasa. |
| parameter | /pəˈræmɪtə/ | parámetro | nombre en la definición. |
| return | /rɪˈtɜːn/ | devolver | valor de salida. |
| loop | /luːp/ | bucle | repetir sobre una lista. |

## Fuentes

- [Cambridge Dictionary](https://dictionary.cambridge.org/) — IPA de *parameter*, *argument* y *arrow*.
- [YouGlish](https://youglish.com/) — escucha "dot", "slash" y "underscore" en charlas de código.
- [BBC Learning English](https://www.bbc.co.uk/learningenglish/) — ritmo y pausas al explicar pasos.
- [English Grammar Today (Cambridge)](https://dictionary.cambridge.org/grammar/british-grammar/) — orden de palabras y verbos de proceso.
