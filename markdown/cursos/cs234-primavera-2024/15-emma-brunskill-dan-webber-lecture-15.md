# Emma Brunskill & Dan Webber · Lecture 15

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 15 de 16 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=FOlPpjNbHjE)

## Resumen

Clase 15 de CS234: primero se repasan preguntas de quiz sobre DPO, RLHF, Monte Carlo tree search y AlphaZero. Después Dan Webber introduce value alignment, mostrando que alinear una IA con la intención, las preferencias, el interés objetivo o la moral del usuario son problemas distintos, con ejemplos de chatbots personalizados y teorías morales.

**Temas:** [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** DPO, RLHF, Bradley-Terry model, Monte Carlo tree search, AlphaZero, Value alignment, Paperclip AI, Intención vs. preferencias vs. interés objetivo, Paternalismo, Consecuencialismo y deontología, Prioritarismo, Moral de sentido común

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=FOlPpjNbHjE) | **Repaso de quiz sobre DPO y RLHF** | Se revisan preguntas sobre el modelo de Bradley-Terry, las recompensas directas y por qué pedir comparaciones de estados intermedios en juegos como el ajedrez no es lo mejor. |
| [03:19](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=199s) | **Introducción a MCTS y AlphaZero** | Se presenta el repaso de Monte Carlo tree search y AlphaZero, con referencias a Watson en Jeopardy y a AlphaGo contra Lee Sedol. |
| [08:43](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=523s) | **Respuestas del quiz y aclaraciones sobre AlphaZero** | Se explica que MCTS usa sampling para el state branching factor, que AlphaZero usa una sola red con dos cabezas, y se aclaran las estadísticas por nodo y la política en la raíz con el parámetro tau. |
| [15:00](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=900s) | **Juegos con información oculta y preguntas sobre reglas** | Se mencionan variantes como MuZero y juegos como el póker con información oculta, y se responde si un agente que no conoce las reglas aprende igual de bien, con énfasis en el impacto de la arquitectura. |
| [16:33](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=993s) | **Presentación de Dan Webber y su enfoque ético** | Dan presenta su perfil como postdoc en HAI y EIS, con formación en filosofía moral y el rol de integrar ética en cursos de ciencias de la computación. |
| [19:44](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=1184s) | **Value alignment y el ejemplo de paperclip AI** | Se define value alignment como diseñar agentes que hagan lo que realmente queremos, y se analiza por qué instrucciones como maximizar la producción de clips pueden salir muy mal. |
| [28:07](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=1687s) | **Intención, preferencias e interés objetivo del usuario** | Se distinguen tres formas de alinear: con lo que el usuario intenta, lo que prefiere (revealed preferences, IRL, RLHF) y lo que es objetivamente bueno para él, junto con los problemas filosóficos de cada una. |
| [41:21](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=2481s) | **Chatbots personalizados y el caso de las noticias** | Se muestran los personajes de character.ai y se plantea a los alumnos diseñar un chatbot de noticias alineado a las preferencias o al interés del usuario, con una discusión en grupos pequeños. |
| [46:28](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=2788s) | **Discusión grupal sobre personalización y paternalismo** | Los alumnos comparten ideas sobre optimizar preferencias frente a interés objetivo, el riesgo de paternalismo y de burbujas de información, y la posibilidad de combinar ambos enfoques. |
| [58:39](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=3519s) | **Alinear con lo moralmente correcto: qué falta** | Se introduce la idea de alinear con lo que es moralmente correcto para la sociedad y no solo con el usuario que da las instrucciones. |
| [1:00:15](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=3615s) | **Teorías morales: consecuencialismo, prioritarismo y deontología** | Se explican el consecuencialismo y el utilitarismo, el prioritarismo y el maximin con un ejemplo numérico, y la deontología, que pone reglas y derechos por encima de las consecuencias. |
| [1:09:01](https://www.youtube.com/watch?v=FOlPpjNbHjE&t=4141s) | **Moral de sentido común, riesgos y cierre** | Se contrapone alinear a una teoría moral con alinear a la moral de sentido común, usando el ejemplo del cirujano que mataría a un paciente para salvar cinco, y se cierra preguntando qué tan malo sería que la IA dude ante casos moralmente difíciles. |
