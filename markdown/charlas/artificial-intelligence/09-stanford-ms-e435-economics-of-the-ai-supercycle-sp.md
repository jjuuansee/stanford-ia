# Stanford MS&E435 Economics of the AI Supercycle | Spring 2026 | Applications, Coding AI

**Artificial Intelligence** · Clase 9 de 58 · 49 min · [Ver en YouTube](https://www.youtube.com/watch?v=HA7lZd7zk3M)

## Resumen

Guillermo Rauch, fundador de Vercel y creador de Next.js, presenta cómo los coding agents y la IA agéntica cambian la infraestructura de la nube, donde el cómputo, el deployment y el pricing por tokens pasan a ser centrales. En la sesión de preguntas discute si el software tradicional está muriendo, qué valor se acumula en la pila de IA y por qué la composabilidad y la facilidad de uso para agentes importan tanto.

**Temas:** [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Coding agents, Infraestructura agéntica, Cómputo elástico, Sandboxes, AI Gateway, Tokens como commodity, Pricing por consumo, Composabilidad, Local reasoning, Context window, Software descartable, Evals, Rate limiting, Post-training

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=HA7lZd7zk3M) | **Presentación del invitado y su trayectoria** | Se presenta a Guillermo Rauch, su historia como autodidacta en Argentina, su salto a San Francisco y su rol como fundador de Vercel. |
| [02:13](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=133s) | **Vercel, open source y democratización del desarrollo** | Explica el ecosistema de herramientas open source de Vercel, su apuesta por la developer experience y cómo la IA amplía el universo de personas que crean software. |
| [06:51](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=411s) | **Coding agents y la demanda de deployment** | Describe el crecimiento de Vercel desde Opus 4.5 y por qué desplegar y ejecutar software, y no solo escribirlo, es lo que genera valor. |
| [08:55](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=535s) | **Cloud agéntica y cómputo para agentes** | Plantea que la nube pasa de respuestas instantáneas a tareas de horas, y que el cómputo elástico pensado para humanos debe rediseñarse para agentes. |
| [12:01](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=721s) | **Tokens como commodity y cambio en el pricing** | Compara el streaming de píxeles con el streaming de inteligencia en tokens y el paso del pricing por asiento al pricing por consumo. |
| [13:34](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=814s) | **Los tres pilares de la infraestructura agéntica** | Presenta la infraestructura para coding agents, para construir agentes propios y para la automatización de operaciones como las tres patas del modelo. |
| [15:07](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=907s) | **Sesgo de los agentes hacia librerías conocidas** | Muestra que los modelos eligen tecnologías que aprendieron del internet, como shadcn, Next.js y Vercel, y por qué reinventar software no es eficiente. |
| [17:11](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=1031s) | **AI Gateway: un CDN para tokens** | Describe el AI Gateway como capa de observabilidad, failover, caché y balanceo de carga para tokens de distintos proveedores de modelos. |
| [19:20](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=1160s) | **Sandboxes y post-entrenamiento con computadoras** | Argumenta que los modelos rinden mejor cuando tienen una computadora, y que en el post-entrenamiento se los entrena con contenedores Docker. |
| [20:53](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=1253s) | **Seguridad de sandboxes y agentes** | Advierte sobre la exfiltración de datos por parte de agentes y anticipa una nueva categoría de productos de ciberseguridad para agentes. |
| [21:23](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=1283s) | **Cloud autónoma y fin de las guardias nocturnas** | Imagina una nube que se configura y optimiza sola, con agentes que proponen PRs y miden el impacto en conversión. |
| [22:26](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=1346s) | **Casos de clientes: Meta y Notion** | Relata cómo Meta usó la infraestructura para avanzar más rápido en sus labs de modelos y cómo Notion incorpora agentes sobre Vercel. |
| [24:00](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=1440s) | **Preguntas: ¿está muriendo el software?** | El moderador pregunta si el vibe coding reemplaza software comercial y Rauch responde que el software se vuelve más a medida y más vivo. |
| [28:40](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=1720s) | **Retención y software descartable** | Discute si el software creado con IA se usa de forma efímera y cómo la reflexividad de la IA genera engagement y prototipos de un solo uso. |
| [31:16](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=1876s) | **Soporte agente a agente y evals** | Explica cómo el soporte pasa a ser comunicación entre agentes y cómo los transcripts se convierten en evals para entender fallas. |
| [32:22](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=1942s) | **Cuota de mercado y composabilidad** | Atribuye la cuota casi monopólica en UI y deployment a contenido, APIs de calidad y a decisiones como Tailwind y la local reasoning. |
| [37:01](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=2221s) | **Estrategia de hacerlo todo y dogfooding** | Justifica por qué Vercel construye sandbox, gateway y workflows propios, reutilizando su infraestructura de CDN y virtualización. |
| [40:09](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=2409s) | **Dónde se acumula el valor en la pila de IA** | Debate si el valor está en chips, energía y modelos o en las capas de aplicación, dominios, DNS, seguridad y los negocios que ganan o pierden. |
| [46:19](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=2779s) | **Rate limits, consumo y demanda de agentes** | Explica por qué Vercel eliminó los rate limits fijos y cómo el pricing por uso acompaña la demanda explosiva de deployments de agentes. |
| [47:53](https://www.youtube.com/watch?v=HA7lZd7zk3M&t=2873s) | **Cierre: Marte, energía y preguntas personales** | Cierra con su interés en la civilización multiplanetaria, la energía y la analogía entre infraestructura y resiliencia. |
