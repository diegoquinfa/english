# Cifrado: conceptos y aplicaciones · práctica

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para ciberseguridad
- **Clase:** 3 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Siglas clave: VPN, MFA, IDS, SOC](../02-siglas-clave/README.md) · [La pasiva avanzada (B2)](../../../04-b2-intermedio-alto/03-pasiva-avanzada/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** explicar cifrado simétrico y asimétrico sin confundirlos.

> Ejercicios y autoevaluación. La explicación está en [guide.md](guide.md) y la lección en [lesson.html](lesson.html).

## 0. Diagnóstico: ¿ya lo sabes?

1. ¿Cuántas claves usa el cifrado simétrico? ¿Y el asimétrico?
2. ¿Qué protege TLS: los datos en tránsito o en reposo?
3. ¿Se puede descifrar un hash?

<details><summary>Respuestas del diagnóstico</summary>

1. Una compartida en el simétrico; un par público/privado en el asimétrico.
2. En tránsito.
3. No: el hash es irreversible; se compara con otro hash.

</details>

## 6. Práctica guiada

**A. Completa con plaintext, ciphertext, key, hash o certificate.**

1. Without the ___ , the backup cannot be decrypted.
2. The message is readable as ___ before encryption.
3. The ___ shows that the public key belongs to the server.
4. A ___ cannot be reversed, only compared.
5. After encryption, the file is unreadable ___ .

**B. Pasa a pasiva o corrige la preposición.**

1. *TLS encrypts the traffic in transit.* → The traffic ___ .
2. *We store the passwords as hashes.* → The passwords ___ .
3. *The data is encrypted on rest.*
4. *The disk was encrypt last week.*
5. *Someone rotates the key every quarter.* → The key ___ .

**C. Elige la opción correcta.**

1. El cifrado simétrico es rápido porque… — a) usa un par de claves · b) comparte una sola clave · c) no usa clave · d) usa un hash
2. El cifrado asimétrico resuelve… — a) el reparto de la clave · b) la velocidad del disco · c) el tamaño del backup · d) el registro de logs
3. «The password is stored as a ___ .» — a) key · b) certificate · c) hash · d) ciphertext
4. «Data is encrypted ___ rest.» — a) in · b) on · c) at · d) by
5. La clave que se reparte sin miedo es… — a) la privada · b) la de sesión · c) la simétrica · d) la pública

<details><summary>Respuestas</summary>

A1. key · A2. plaintext · A3. certificate · A4. hash · A5. ciphertext
B1. The traffic is encrypted in transit by TLS. · B2. The passwords are stored as hashes. · B3. The data is encrypted at rest. · B4. The disk was encrypted last week. · B5. The key is rotated every quarter.
C1. b · C2. a · C3. c · C4. c · C5. d

</details>

## 7. Autoevaluación

1. ¿Qué convierte texto claro en texto cifrado? — a) la clave · b) el hash · c) el certificado · d) el log
2. El cifrado simétrico usa… — a) dos claves públicas · b) una sola clave compartida · c) un hash · d) un certificado
3. En el cifrado asimétrico, la clave privada… — a) cifra el tráfico web · b) se publica · c) descifra lo que cifró la pública · d) se comparte con el cliente
4. «The password is stored as a ___ , not as ciphertext.» — a) key · b) certificate · c) plaintext · d) hash
5. «TLS protects data ___ transit.» — a) in · b) on · c) at · d) by
6. «An attacker with the key can ___ the backup.» — a) hash · b) decrypt · c) certify · d) patch
7. ¿Qué NO se puede descifrar? — a) el texto cifrado · b) el tráfico TLS · c) un hash · d) un backup cifrado
8. ¿Qué clave se comparte abiertamente? — a) la simétrica · b) la privada · c) la de sesión · d) la pública

<details><summary>Respuestas y por qué</summary>

1. a) la clave — Sin clave, el texto cifrado no se genera ni se revierte.
2. b) una sola clave compartida — Emisor y receptor usan la misma.
3. c) descifra lo que cifró la pública — El par funciona en ese orden.
4. d) hash — El hash se compara, no se descifra.
5. a) in — La expresión fija es *in transit*.
6. b) decrypt — La clave permite revertir el cifrado.
7. c) un hash — Es una huella irreversible.
8. d) la pública — La privada nunca se reparte.

</details>

## 8. Producción libre

- **Escritura (80–120 palabras):** explica a un cliente cómo se protegen sus datos en tránsito y en reposo. Usa *encrypted*, *key*, *at rest* y *in transit*.
- **Oral (60 s):** compara cifrado simétrico y asimétrico con una ventaja y un límite de cada uno.
- **Checklist:** ¿usé la pasiva con participio? · ¿separé hash de cifrado? · ¿puse *at rest* e *in transit*? · ¿nombré la clave y no la contraseña?

## 9. Preguntas para tu tutor IA

1. "Explain symmetric and asymmetric encryption in five sentences, with one use case each."
2. "Correct the passive voice in this paragraph. [paste it]"
3. "Why is a hash not encryption? Give me a password example."
4. "Rewrite this finding as an audit note: 'bucket has no encryption at rest'. [paste it]"
5. "Quiz me on at rest, in transit, key, hash and certificate."

## 10. Repaso espaciado

- **Mañana:** dibuja el par de claves y explica qué hace cada una.
- **En una semana:** revisa la configuración TLS de un sitio y escribe dos frases con la pasiva.
- **En un mes:** audita un backup propio y comprueba si está cifrado en reposo.
