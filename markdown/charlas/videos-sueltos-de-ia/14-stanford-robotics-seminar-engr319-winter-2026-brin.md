# Stanford Robotics Seminar ENGR319 | Winter 2026 | Bringing AI Up To Speed

**Videos sueltos de IA** · Clase 14 de 98 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=NMFyMlwmwP8)

## Resumen

El seminario de Stanford (ENGR319, invierno 2026) presenta el trabajo del grupo de la Universidad de Virginia sobre seguridad de vehículos autónomos y física de la IA: cómo medir la seguridad, cómo generar escenarios de choque con simulación adversarial y cómo el autonomous racing (F1TENTH, Cavalier Autonomous Racing en Indianapolis) sirve como banco de prueba para la conducción de alto desempeño. El orador argumenta que la conducción es un problema de sistema abierto y que el racing permite avanzar en planificación, predicción y robustez de forma verificable.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Sistemas abiertos vs. cerrados, Medición de seguridad en AV, Operational design domain, Scenario description languages, Similitud de escenarios por trayectorias, Falsificación automática con RL adversarial, Curvas de Bézier probabilísticas, Filtrado Bayesiano diferencial, Planificación multiagente en racing, Estimación de estado y SLAM con LiDAR, Fusión de sensores y redundancia sin GPS, Simulación F1 y transferencia sim-to-real

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=NMFyMlwmwP8) | **Por qué conducir es más difícil que jugar ajedrez** | Se contrasta el ajedrez (sistema cerrado) con la conducción (sistema abierto) y se plantea el problema de cobertura en un espacio casi infinito de situaciones. |
| [03:40](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=220s) | **Limitaciones actuales de los autos autónomos** | Se revisan fallas reales de robotaxis, la dependencia de teleoperadores y por qué el video generado por IA oculta alucinaciones en el fondo. |
| [10:19](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=619s) | **Definir y medir la seguridad de un vehículo autónomo** | Se explica que no hay un criterio consensuado de seguridad y se propone responder primero preguntas comparativas del tipo 'A es más segura que B'. |
| [12:25](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=745s) | **Búsqueda de escenarios similares con embeddings** | Se comparan escenarios mediante lenguajes de descripción de escenas, sensores y trayectorias, y el uso de LLMs para razonar sobre interacciones. |
| [17:34](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=1054s) | **Generación de escenarios de choque con RL adversarial** | El método CRASH deja fijo al vehículo ego y entrena a los NPC con aprendizaje por refuerzo para forzar choques, mejorando luego el planificador. |
| [22:44](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=1364s) | **Historia del motorsport como motor de confianza** | Se traza un paralelo entre la desconfianza hacia los primeros autos y la actual hacia los vehículos sin conductor, y se justifica usar racing para demostrar seguridad. |
| [25:52](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=1552s) | **Por qué el racing es más difícil: señalización y predicción** | Sin señales ni marcas de carril la incertidumbre de planificación crece, y en alta velocidad el problema se vuelve más exigente. |
| [27:57](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=1677s) | **F1TENTH: auto autónomo a escala 1:10** | Se presenta el prototipo a escala con Jetson y sensores, la difusión open source del proyecto y las carreras en conferencias de robótica. |
| [29:30](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=1770s) | **Simulador basado en videojuego de F1** | Se convierte un juego comercial en simulador vía UDP y ROS2 para entrenar algoritmos con datos de pilotos semiprofesionales. |
| [32:06](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=1926s) | **Bézier probabilísticas y filtrado Bayesiano diferencial** | Se reemplazan los waypoints por pocas curvas de Bézier con distribuciones gaussianas, muestreando y puntuando trayectorias candidatas. |
| [36:46](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=2206s) | **De F1TENTH a Cavalier: auto full-scale** | Se describe el auto de tamaño real construido por estudiantes durante la pandemia, con LiDAR, radares y cámaras, y el desafío de escribir todo el stack. |
| [43:26](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=2606s) | **Pruebas incrementales y carreras head-to-head en Indianapolis** | Se muestran pruebas de frenado, overtaking contra un oponente fantasma y adelantamientos reales a más de 140 mph, incluido un caso notable de 2024. |
| [46:32](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=2792s) | **Fallas reales, lecciones de ingeniería y precisión del piloto AI** | Se relatan choques, pérdida de GPS y colisión con un pájaro, y cómo la ingeniería de seguridad y la repetibilidad del piloto autónomo sostienen el sistema. |
| [47:33](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=2853s) | **Adaptación a un nuevo chasis con física y datos** | Se explica cómo combinar física de neumáticos con modelos aprendidos para reproducir en tres semanas lo que antes llevó tres años. |
| [49:07](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=2947s) | **Carrera bajo la lluvia y récord de velocidad autónoma** | El equipo decide salir a pista mojada tras un accidente previo y logra vueltas de 170 mph y un récord de 184 mph. |
| [53:49](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=3229s) | **Equipo de estudiantes y próximos desafíos** | Se destaca el trabajo de más de 50 estudiantes, las pruebas en el Space Shuttle runway, el mapeo SLAM en Laguna Seca y el paso a carreras con cuatro autos. |
| [58:57](https://www.youtube.com/watch?v=NMFyMlwmwP8&t=3537s) | **Preguntas y respuestas sobre racing, datos y GPS** | Se responde sobre control por deslizamiento de neumáticos, planificación multiagente, uso de datos de eSports, percepción con LiDAR y redundancia sin GPS. |
