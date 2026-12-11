# Generalist Agents in Open-Ended Worlds

**CS25 — Transformers United** · Clase 20 de 50 · 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=wwQ1LQA3RCU)

## Resumen

Jim Fan (NVIDIA) presenta su visión de los agentes generalistas en mundos abiertos, usando Minecraft como banco de pruebas. Repasa MineDojo (entorno, base de conocimiento de YouTube/wiki/Reddit y MineCLIP como modelo de recompensa), Voyager (agente de lifelong learning con GPT-4 sin gradientes) y Eureka (diseño de funciones de recompensa para robótica). Cierra con el aprendizaje a partir de video, modelos multimodales para robots (VIMA, RT-2, RoboCat) y un llamado a la comunidad.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Agentes generalistas, Minecraft como entorno abierto, MineDojo, MineCLIP, RLHF en Minecraft, Voyager, Skill library, Curriculum automático, Eureka (diseño de recompensas con LLM), Inverse dynamics model, Imitation learning desde video, VIMA y prompts multimodales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wwQ1LQA3RCU) | **Presentación del speaker y experimento de los gatitos** | Se presenta a Jim Fan y, con el experimento de Held y Hein, se argumenta que la experiencia activa y encarnada complementa el preentrenamiento pasivo de modelos como ChatGPT. |
| [03:15](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=195s) | **De AlphaGo a agentes generalistas: tres propiedades** | Se critica que AlphaGo, DOTA y StarCraft sirven para un solo objetivo y se proponen tres requisitos para un agente generalista: objetivos abiertos, conocimiento preentrenado amplio y multitarea masiva. |
| [05:50](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=350s) | **Entorno, datos y modelo: los tres ingredientes** | Se explica que el agente depende de un entorno suficientemente abierto, de datos de pretraining masivos (video, wikis, multimedia) y de un foundation model flexible donde el lenguaje actúa como interfaz y puente. |
| [07:27](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=447s) | **Minecraft como playground abierto** | Se presenta Minecraft como voxel world sin objetivo fijo, con 140 millones de jugadores activos, y se motiva el uso de su contenido generado por la comunidad como fuente de datos. |
| [09:33](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=573s) | **MineDojo: entorno, benchmark y base de conocimiento** | Se describe el framework MineDojo con más de 3.000 tareas, tareas programáticas y creativas, el desafío de vencer al Ender Dragon, y datasets de YouTube, wiki y Reddit. |
| [17:01](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=1021s) | **MineCLIP: modelo de recompensa video-texto** | Se explica cómo MineCLIP, entrenado con clips de YouTube y transcripciones, genera una señal de recompensa por lenguaje para RL, con buena generalización zero-shot a cambios visuales. |
| [20:34](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=1234s) | **Voyager: agente LLM de aprendizaje continuo** | Se presenta Voyager sobre GPT-4 con Mineflayer como percepción textual, un módulo de código, un skill library y un curriculum automático que busca obtener la mayor cantidad de ítems únicos. |
| [26:56](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=1616s) | **Ejemplo en vivo y resultados de Voyager** | Se recorre un episodio concreto de Voyager (hambre, caza de un cerdo, guardado de la skill) y se comparan resultados contra ReAct, Reflexion y AutoGPT, con ablación del skill library. |
| [32:12](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=1932s) | **Eureka: reward engineering con GPT-4 y RL** | Se muestra Eureka, que genera funciones de recompensa en Python, las entrena con RL masivamente paralelo en Isaac Sim y las mejora por evolución guiada por LLM, superando a ingenieros humanos en manipulación de lápices. |
| [36:26](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=2186s) | **Arquitectura híbrida: LLM de caja negra y RL de caja blanca** | Se describe el paradigma hybrid gradient, con un bucle externo de selección de recompensas por GPT-4 y un bucle interno basado en gradientes que entrena la política. |
| [37:30](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=2250s) | **Direcciones futuras: video y multimodalidad** | Se plantean dos líneas: aprender de video de internet sin acciones y modelos fundacionales que integren todas las modalidades, con el ejemplo del gato y el boxeo como advertencia. |
| [39:35](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=2375s) | **Aprender de video: R3M, VIP y VPT** | Se revisan enfoques para usar video: representaciones visuales (R3M), recompensas por similitud (VIP) y pseudo-etiquetado de acciones con inverse dynamics model en VPT de OpenAI. |
| [42:47](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=2567s) | **Agentes robóticos multimodales: VIMA, RT-2 y RoboCat** | Se muestran robots que aceptan prompts mezclados de texto, imagen y video, tokenizados en un transformer, y trabajos como RT-2 y RoboCat que generalizan entre cuerpos distintos. |
| [46:31](https://www.youtube.com/watch?v=wwQ1LQA3RCU&t=2791s) | **Recursos open source y cierre con llamado a la comunidad** | Se listan los proyectos (MineDojo, Voyager, Eureka, VIMA) con su código abierto, se reconoce la brecha con la ingenuidad humana y se invita a la comunidad a investigar. |
