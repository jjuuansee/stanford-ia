# Stanford Robotics Seminar ENGR319 | Autumn 2025 | The Graph Physical AI Approach

**Videos sueltos de IA** · Clase 17 de 98 · 1 h 04 min · [Ver en YouTube](https://www.youtube.com/watch?v=MoI6yxW6fuE)

## Resumen

Charla de Stanford en la que Jan (de Togi) propone que la física debe ser parte central de los modelos de physical AI para robots, en vez de confiar solo en grandes volúmenes de datos. Muestra un enfoque basado en grafos de cinemática, arquitecturas agénticas y ejecución en tiempo real sobre GPU, con casos de logística, construcción, agricultura y aeropuertos.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** physical AI, física como base del modelo, cinemática del robot, grafo de nodos y aristas, embeddings multimodales, VLA (vision-language-action), transferencia entre embodiments, out-of-distribution, physics-informed loss, agentes y orquestación, inferencia en tiempo real en GPU, flywheel de datos en producción, edge cases

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=MoI6yxW6fuE) | **Presentación y tesis: física como base de physical AI** | El speaker presenta su trayectoria y plantea que el próximo salto en robótica requiere integrar física en los modelos, no solo datos. |
| [02:13](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=133s) | **Robots empresariales y valor económico de la distribución** | Se describen los casos de uso prioritarios (ensamblado, materiales, construcción, agricultura, distribución) y el impacto económico de automatizarlos. |
| [04:52](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=292s) | **Del modelo específico al modelo único** | Se compara la era de detectores separados con los modelos generales actuales que sirven para muchas aplicaciones. |
| [05:54](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=354s) | **Formulación de ML: input, output, datos y loss** | Se explica que para resolver un problema con ML hay que definir la entrada, la salida, los datos disponibles y la función de pérdida a optimizar. |
| [06:56](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=416s) | **Caso de profundidad desde una imagen con CRF** | Se muestra cómo, con Andrew Ng en 2004, se planteó la estimación de profundidad como problema de aprendizaje usando campos aleatorios condicionales sobre un grafo. |
| [08:28](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=508s) | **CNNs, OCR y monitoreo de salud con radar** | Se revisan las redes convolucionales como base de la percepción y un caso de radar que estima respiración y pulso con aprobación de la FDA. |
| [11:06](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=666s) | **El problema de los datos y los edge cases** | Se argumenta que recolectar datos del mundo físico no alcanza, porque los casos raros (polvo, situaciones largas) hacen inviable escalar solo con datos. |
| [13:46](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=826s) | **Robot que corta comida y embeddings desde YouTube** | Se cuenta el experimento de cortar alimentos y el aprendizaje de embeddings conjuntos entre lenguaje, visión y acción a partir de videos de recetas. |
| [16:55](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=1015s) | **Transferencia entre modalidades y dominios desplazados** | Se explica que los conceptos aprendidos en una modalidad se transfieren a otra, pero los videos humanos no encajan perfectamente con la forma del robot. |
| [19:04](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=1144s) | **Codificar física: cinemática como grafo** | Se representa el cuerpo del robot o humano como grafo de nodos y aristas, donde cada parte se modela con dependencia cinemática local. |
| [23:16](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=1396s) | **Arquitectura VLAM agéntica con física integrada** | Se describe el pipeline con encoders, un modelo grande que minimiza una pérdida y agentes como interfaz, donde la cinemática y la física blanda se incorporan en cada etapa. |
| [24:47](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=1487s) | **Tiempo real: modelo y datos en GPU con Nvidia** | Se explica cómo mantener el modelo y los datos en memoria de GPU para responder en menos de 100 milisegundos y así operar en el borde. |
| [25:49](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=1549s) | **Demos de manipulación y rol del grafo** | Se muestran ejemplos como plegar cajas con pocos ejemplos y cortar alimentos, y se responde qué es el grafo y cómo se incorpora la cinemática de la escena. |
| [30:25](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=1825s) | **Agentes como memoria y orquestación de habilidades** | Se argumenta que los agentes permiten retener memoria de largo plazo que las VLA actuales no tienen, y se los compara con HMM y LSTM. |
| [33:37](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=2017s) | **Flywheel de datos y despliegues en producción** | Se explica cómo recolectar datos sin costo adicional al operar robots en producción y cómo iterar el producto cada pocas semanas. |
| [36:42](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=2202s) | **Despliegues en logística, construcción, agricultura y aeropuertos** | Se presentan casos concretos como paletizado de cajas, paredes de construcción, maquinaria agrícola y operaciones de aeropuerto. |
| [45:35](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=2735s) | **Preguntas sobre diseño de robots, carreras y regulación** | Se responde sobre cómo el método puede guiar el diseño de morfologías, qué estudiar y cómo navegar regulaciones como las de la FAA y la FDA. |
| [49:46](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=2986s) | **Control de motores y modularidad frente a end-to-end** | Se explica que los clientes no quieren modelos end-to-end que controlen torques directamente, y que el framework agéntico permite usar la salida a distintos niveles. |
| [53:01](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=3181s) | **Entrenamiento con pocos ejemplos y eventos sensoriales** | Se describe cómo se carga el archivo del robot, cómo se entrena con cientos de ejemplos y por qué eventos salientes en sensores táctiles y de audio importan. |
| [58:12](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=3492s) | **Integración con stacks existentes y el cambio de software** | Se explica cómo sumar agentes a frameworks de software como el de Dexterity y cómo la IA pasa a ser el marco de la arquitectura en lugar de una pieza dentro de él. |
| [1:00:16](https://www.youtube.com/watch?v=MoI6yxW6fuE&t=3616s) | **Tendencias: estratificación de la robótica y oportunidades de investigación** | Se analiza la especialización en empresas de modelos, testing y despliegue, y se proponen líneas de investigación sobre datos espacio-temporales, causalidad y sensores. |
