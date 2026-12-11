# Models of Computation in the Retina

**EE292R — AI and Data for Science** · Clase 1 de 3 · 1 h 00 min · [Ver en YouTube](https://www.youtube.com/watch?v=bt-R1RNc-5k)

## Resumen

El Dr. Steve Baccus presenta cómo modelar la retina con redes convolucionales mínimas ajustadas a respuestas a escenas naturales, y muestra que estos modelos son precisos y también interpretables mecanísticamente. Con integrated gradients y análisis de caminos se descubren fenómenos nuevos, se generan hipótesis sobre circuitos y se plantea cómo extender el enfoque a redes artificiales. La clase cierra con preguntas sobre estímulos, tipos celulares y datos disponibles.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** retina, linear-nonlinear (LN) model, CNN mínima, inductive bias, escenas naturales, object motion sensitivity, integrated gradients, contribuciones vs activaciones, omitted stimulus response, path contributions, cancelación excitación-inhibición, neuropixels

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=bt-R1RNc-5k) | **Qué significa entender un sistema neuronal** | Se plantea la retina como banco de pruebas para relacionar función, mecanismos y teoría mediante modelos computacionales. |
| [02:14](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=134s) | **La retina: funciones y anatomía básica** | Se describen la codificación en spikes, las funciones de la retina y su organización en capas, tipos celulares y mosaicos. |
| [05:23](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=323s) | **Enfoque clásico vs. enfoque con escenas naturales** | Se contrasta el abordaje tradicional con estímulos artificiales con el nuevo método que parte de un modelo preciso entrenado con estímulos naturales. |
| [08:01](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=481s) | **Por qué las escenas naturales son difíciles** | Filtros espacio-temporales y umbrales tipo ReLU en bipolares hacen que los receptive fields efectivos cambien con cada estímulo. |
| [11:11](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=671s) | **Del modelo LN a las CNN** | Se mapean filtros, umbrales, mosaicos y tipos celulares a capas convolucionales y canales de una CNN. |
| [13:47](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=827s) | **Elegir la complejidad del modelo e inductive bias** | Se discute el compromiso entre modelos simples, CNN mínimas interpretables y modelos enormes que requieren muchos datos. |
| [16:28](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=988s) | **Experimentos con registros de ganglionares** | Se explica el registro con multielectrode array y el ajuste del modelo para predecir spikes a partir de estímulos naturales. |
| [18:31](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=1111s) | **Precisión del modelo y correspondencia con interneuronas** | El modelo se acerca al noise ceiling y sus unidades internas coinciden con interneuronas reales no usadas en el ajuste. |
| [22:45](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=1365s) | **Reproducción de fenómenos clásicos** | El modelo, sin entrenarse para ello, reproduce adaptación al contraste, respuestas predictivas y object motion sensitivity cuando el training set lo permite. |
| [28:32](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=1712s) | **Corteza visual y descubrimiento in silico** | Con modelos de corteza de ratón se predicen y luego se verifican tipos de celdas sensibles al movimiento diferencial distintas a las de la retina. |
| [33:14](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=1994s) | **Attribution e integrated gradients** | Se plantea cómo medir la contribución de cada interneurona a la salida usando integrated gradients y la regla de la cadena. |
| [37:30](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=2250s) | **Hipótesis de circuito: omitted stimulus response** | El análisis de contribuciones revela tres vías de bipolares que explican la respuesta al estímulo omitido y genera una hipótesis testeable. |
| [39:39](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=2379s) | **Contribuciones vs activaciones y cancelación** | Las contribuciones son mucho más dispersas que las activaciones, por cancelación de excitación e inhibición, también en ResNet. |
| [42:51](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=2571s) | **Análisis de caminos individuales** | Se aplica path contribution a redes de dígitos y a la retina para medir cancelación y explicar cambios dinámicos de receptive fields. |
| [46:31](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=2791s) | **Conclusiones** | Se resume que los modelos son precisos, generalizables e interpretables y sirven para generar hipótesis sobre redes biológicas y artificiales. |
| [48:10](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=2890s) | **Preguntas: movimiento diferencial y correlación** | Se aclara que el fallo del modelo se resolvió con estímulos distintos y que la correlación de interneuronas refleja variabilidad biológica. |
| [50:19](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=3019s) | **Preguntas: estímulo suficiente, intensidad y espectro** | Se discute qué es un estímulo natural suficiente y el rol de intensidad, cromaticidad y régimen de bastones. |
| [53:28](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=3208s) | **Preguntas: tipos celulares, conectoma y eye tracking** | Se habla de recuperar subtipos celulares, restringir con el conectoma y la precisión del seguimiento ocular. |
| [56:40](https://www.youtube.com/watch?v=bt-R1RNc-5k&t=3400s) | **Especies, datos disponibles y cierre** | Se comenta la transferencia salamandra-ratón-primate, la disponibilidad de datos y modelos publicados y la próxima charla de Yamins. |
