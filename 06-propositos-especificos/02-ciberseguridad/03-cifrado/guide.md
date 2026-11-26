# Cifrado: conceptos y aplicaciones · guía

- **Nivel:** Propósitos específicos
- **Curso:** Inglés para ciberseguridad
- **Clase:** 3 de 6
- **Estado:** escrita
- **Prerrequisitos:** [Siglas clave: VPN, MFA, IDS, SOC](../02-siglas-clave/README.md) · [La pasiva avanzada (B2)](../../../04-b2-intermedio-alto/03-pasiva-avanzada/README.md)
- **Tiempo estimado:** 40 min

> **Al terminar esta clase deberías poder:** explicar cifrado simétrico y asimétrico sin confundirlos.

> Referencia comprimida de la clase. Para estudiar, abre [lesson.html](lesson.html); para practicar, [practice.md](practice.md).

## 1. La idea en 60 segundos

Cifrar es convertir **plaintext** en **ciphertext** con una **key**. En el cifrado simétrico hay una sola clave compartida; en el asimétrico hay dos, una pública y una privada. El primero es rápido; el segundo resuelve el problema de compartir la clave.

## 2. Explicación

### 2.1 Las tres palabras del proceso

*Plaintext* es el mensaje legible; *ciphertext*, el resultado ilegible; la *key* es el dato que permite cifrar y descifrar. El verbo es *encrypt* (*encrypt data with a key*) y su opuesto, *decrypt*. Sin clave no hay descifrado: eso distingue cifrar de esconder.

### 2.2 Simétrico: una sola clave

En el cifrado simétrico (**symmetric**), emisor y receptor usan la misma clave. Es rápido y sirve para volúmenes grandes: discos, backups, bases de datos. Su punto débil es el reparto: si la clave viaja por el mismo canal que los datos, cualquiera que escuche la obtiene.

### 2.3 Asimétrico: dos claves

En el cifrado asimétrico (**asymmetric**) hay un par de claves. La pública se reparte sin miedo y cifra; la privada se guarda y descifra. Es más lento, así que se usa para intercambiar una clave de sesión y luego trabajar en simétrico. Un **certificate** demuestra que una clave pública pertenece a un dominio.

### 2.4 En tránsito y en reposo

*In transit* es lo que viaja por la red; *at rest*, lo que está guardado. TLS protege lo primero, el cifrado de disco protege lo segundo. En inglés técnico domina la pasiva: *data is encrypted at rest*, *traffic is encrypted in transit*.

### 2.5 Un hash no es cifrado

Un **hash** transforma datos en una huella de longitud fija y no se puede revertir: no se descifra, se compara. Por eso las contraseñas se guardan como hash y nunca como ciphertext. Si alguien te pide «descifrar el hash», está mezclando dos herramientas.

### Contraste con el español

«Encriptar» circula en español técnico, pero el verbo inglés es *encrypt* y el sustantivo es *encryption*, nunca *ciphering*. «Clave» cubre *key* y *password*: en un informe distingue *encryption key* de *password*. Y «en claro» es *in plaintext* o *in the clear*, no *in clear*.

## 3. Ejemplos

1. **The file is encrypted at rest with AES-256.** — *El archivo está cifrado en reposo con AES-256.* — cifrado de disco.
2. **TLS encrypts traffic in transit between the browser and the server.** — *TLS cifra el tráfico en tránsito entre el navegador y el servidor.* — red.
3. **Symmetric encryption is fast because both sides share one key.** — *El cifrado simétrico es rápido porque ambos lados comparten una clave.* — ventaja.
4. **In asymmetric encryption, the public key encrypts and the private key decrypts.** — *En el cifrado asimétrico, la clave pública cifra y la privada descifra.* — regla del par.
5. **The certificate proves that the public key belongs to the server.** — *El certificado demuestra que la clave pública pertenece al servidor.* — confianza.
6. **We rotate the database key every ninety days.** — *Rotamos la clave de la base de datos cada noventa días.* — higiene de claves.
7. **Passwords are stored as hashes, never as ciphertext.** — *Las contraseñas se guardan como hashes, nunca como texto cifrado.* — hash frente a cifrado.
8. **An attacker with the key can decrypt the backup.** — *Un atacante con la clave puede descifrar la copia.* — el riesgo real.
9. **The scan found one bucket with no encryption at rest.** — *El escaneo encontró un bucket sin cifrado en reposo.* — hallazgo de auditoría.
10. **Never send the key in the same channel as the data.** — *Nunca envíes la clave por el mismo canal que los datos.* — error clásico.

**Guion modelo (60 s).** *Our data is encrypted at rest with AES-256, and TLS protects it in transit. Symmetric keys are fast but hard to share, so the handshake uses asymmetric keys to agree on a session key. Passwords are hashed, not encrypted: we compare hashes, we never decrypt them.*

## 4. Errores típicos de hispanohablantes

1. ✗ *The data is encrypt.* · ✓ **The data is encrypted.** — la pasiva pide participio.
2. ✗ *We encripted the disk last night.* · ✓ **We encrypted the disk last night.** — el verbo es *encrypt*.
3. ✗ *The password is encrypted with a hash.* · ✓ **The password is stored as a hash.** — un hash no cifra.
4. ✗ *We need to decrypt the hash to check the password.* · ✓ **We hash the input and compare the two hashes.** — el hash no se revierte.
5. ✗ *The traffic is encrypted on transit.* · ✓ **The traffic is encrypted in transit.** — la expresión fija lleva *in*.

## 5. Vocabulario y expresiones

| Inglés | IPA | Español | Nota |
|---|---|---|---|
| encryption | /ɪnˈkrɪpʃn/ | cifrado | el proceso. |
| encrypt | /ɪnˈkrɪpt/ | cifrar | verbo estándar. |
| decrypt | /diːˈkrɪpt/ | descifrar | con la clave correcta. |
| plaintext | /ˈpleɪntekst/ | texto claro | legible. |
| ciphertext | /ˈsaɪfətekst/ | texto cifrado | ilegible sin clave. |
| key | /kiː/ | clave | *encryption key*, no *password*. |
| symmetric | /sɪˈmetrɪk/ | simétrico | una clave compartida. |
| asymmetric | /ˌeɪsɪˈmetrɪk/ | asimétrico | par público/privado. |
| hash | /hæʃ/ | hash | huella irreversible. |
| at rest | /ət ˈrest/ | en reposo | datos guardados. |
| in transit | /ɪn ˈtrænzɪt/ | en tránsito | datos en la red. |
| certificate | /səˈtɪfɪkət/ | certificado | vincula clave y dominio. |

## Fuentes

- [NIST Glossary](https://csrc.nist.gov/glossary) — definiciones de *encryption*, *plaintext* y *ciphertext*.
- [OWASP Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) — uso práctico de cifrado y hashes.
- [Cambridge Dictionary](https://dictionary.cambridge.org/) — *encrypt/decrypt* y la pasiva.
- [RFC 8446 (TLS 1.3)](https://www.rfc-editor.org/rfc/rfc8446) — el protocolo que protege los datos en tránsito.
