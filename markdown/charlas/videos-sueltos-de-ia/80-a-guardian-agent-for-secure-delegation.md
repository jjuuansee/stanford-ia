# A Guardian Agent for Secure Delegation

**Videos sueltos de IA** · Clase 80 de 98 · 26 min · [Ver en YouTube](https://www.youtube.com/watch?v=xg06ehDn5ZA)

## Resumen

La charla presenta Guardian Agent, una herramienta para delegación segura en SSH que permite al usuario aprobar operaciones con contexto verificable (identidad del servidor y comando) sin exponer su clave privada a una máquina potencialmente comprometida. Luego extiende los mismos principios a la elevación de privilegios (sudo), con un daemon privilegiado que autoriza operaciones concretas en lugar de dar root completo, y responde preguntas sobre symlinks, TOCTOU y la comparación con UAC.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** SSH agent y agent forwarding, Delegación sin alcance (unscoped delegation), Signing oracle, KeylessTLS, Handoff de conexión SSH, Key re-exchange, no more sessions (OpenSSH), Relay en capa de transporte, Privilege elevation y sudo, Daemon privilegiado y biblioteca no privilegiada, Interceptación de syscalls, Aprobación firmada con clave del usuario, Symlinks y TOCTOU, Log de autorización personal

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xg06ehDn5ZA) | **Introducción a Guardian Agent y su alcance** | Se presenta Guardian Agent como herramienta de delegación segura para SSH y se anticipa su aplicación a otros escenarios de autorización. |
| [00:30](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=30s) | **Escenario de clonar un repo privado desde la nube** | Un usuario necesita autenticarse desde una máquina en la nube sin subir su clave privada, que está en su laptop. |
| [01:33](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=93s) | **Agent forwarding y prompt que no muestra el contexto** | Se explica cómo funciona el forwarding del agente SSH y por qué el prompt solo muestra la ruta de una clave local, sin datos útiles para decidir. |
| [02:34](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=154s) | **Causa raíz: delegación sin identidad ni comando verificables** | Si el servidor está comprometido, la firma del challenge puede usarse para otra operación, porque el protocolo no ata la firma a un destino ni a un comando. |
| [04:11](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=251s) | **Alcance necesario para una decisión significativa** | Se plantea que el usuario debe saber a quién delega, qué puede hacer el delegado con su identidad y sobre qué servidor, y que esto es un problema de protocolo y no solo de interfaz. |
| [05:14](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=314s) | **Delegación de claves TLS a un CDN y KeylessTLS** | Se muestra cómo entregar la clave privada a un CDN expone al publisher, y cómo KeylessTLS funciona como un signing oracle con problemas similares a los del SSH agent. |
| [07:20](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=440s) | **Componentes y compatibilidad de Guardian Agent** | Se describen el agente local que guarda la clave, el cliente SSH personalizado en el delegado y la compatibilidad con servidores SSH existentes. |
| [08:23](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=503s) | **Flujo de aprobación y control de parámetros** | El delegado pide al agente local ejecutar un comando en un servidor determinado, el usuario aprueba, y el agente verifica servidor, comando e identidad del delegado. |
| [09:26](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=566s) | **Handoff de la conexión SSH al delegado** | Se explica por qué ejecutar todo en la máquina local es poco práctico y se propone transferir la conexión SSH al delegado para que la transferencia de datos sea directa con el servidor. |
| [11:31](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=691s) | **Key re-exchange como base del handoff** | En lugar de serializar el estado criptográfico de SSH, se usa un key re-exchange en el que delegado y servidor negocian una clave compartida y la máquina local solo retransmite mensajes. |
| [12:35](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=755s) | **Bloqueo de comandos adicionales con no more sessions** | Se usa la extensión no more sessions de OpenSSH para impedir que el delegado ejecute comandos adicionales tras el handoff. |
| [13:37](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=817s) | **Relay de transporte y conexión transparente** | El delegado actúa como relay en la capa de transporte y luego reutiliza la misma conexión TCP, de modo que el servidor no nota el cambio. |
| [14:39](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=879s) | **Privilege elevation: problemas de sudo y procesos root** | Se critica que sudo no separa bien la cuenta sin privilegios de la privilegiada y que eleva todo el proceso a root, aumentando la superficie de ataque. |
| [16:48](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=1008s) | **Arquitectura con daemon privilegiado y biblioteca** | El proceso corre sin privilegios con una biblioteca que intercepta operaciones denegadas, mientras un daemon privilegiado ejecuta solo lo aprobado. |
| [18:52](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=1132s) | **Interceptación de syscalls y aprobación firmada** | La biblioteca captura la syscall denegada, el usuario aprueba la operación concreta en su agente local y se devuelve una aprobación firmada, que luego verifica el daemon antes de ejecutar la operación con file descriptor. |
| [20:31](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=1231s) | **Log de autorización, identidad y split de claves** | Centralizar las decisiones en un agente personal permite un log forense de operaciones y abre la posibilidad de dividir la clave entre hardware token y un servidor de confianza. |
| [21:32](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=1292s) | **Conclusión: control granular sobre el uso de la identidad** | Se resume que el objetivo es dar al usuario control fino sobre cada operación que se hace con su identidad, con Guardian Agent como primer paso. |
| [22:05](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=1325s) | **Pregunta sobre OAuth 2 y confianza en terceros** | Se responde que OAuth 2 no usa criptografía para certificar cada operación, por lo que depende de confiar en un tercero que guarde los tokens. |
| [22:38](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=1358s) | **Symlinks, TOCTOU y componentes escribibles** | Se explica que las rutas se resuelven en el contexto no privilegiado para que el usuario apruebe una ruta absoluta, y se propone alertar si algún componente es escribible por la cuenta sin privilegios. |
| [24:14](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=1454s) | **Permisos por máquina e identidad del servidor en la firma** | Cada máquina guarda las claves públicas autorizadas y la identidad del servidor viaja dentro del dato firmado, para que cada máquina verifique que fue aprobada. |
| [25:20](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=1520s) | **Comparación con UAC y decisión del usuario** | Se distingue de UAC porque el proceso completo sigue elevado, y se plantea que la política del agente puede presentar preguntas con metadatos más útiles. |
| [26:26](https://www.youtube.com/watch?v=xg06ehDn5ZA&t=1586s) | **Log forense y cierre de la sesión** | Se señala que el log permite reconstruir después qué se autorizó, y se cierra con agradecimientos. |
