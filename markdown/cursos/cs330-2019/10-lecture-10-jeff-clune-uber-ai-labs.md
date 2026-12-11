# Lecture 10 - Jeff Clune (Uber AI Labs)

**CS330 — Deep Multi-Task and Meta Learning (2019)** · Clase 10 de 14 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=cZUdaqTC1TA)

## Resumen

Jeff Clune presenta en CS330 una visión a largo plazo de la IA, los AI-Generating Algorithms (AI-GAs), que apuestan a aprender todo: arquitecturas, algoritmos de aprendizaje y entornos. Desarrolla tres enfoques concretos: Generative Teaching Networks para acelerar la búsqueda de arquitecturas, aprendizaje con plasticidad Hebbiana y neuromodulación diferenciable, y OML/ANML para continual learning, y cierra con POET, un algoritmo open-ended que genera sus propios desafíos.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** AI-Generating Algorithms (AI-GAs), Neural architecture search (NAS), Generative Teaching Networks (GTN), Dataset distillation, Weight normalization, Learning to reinforcement learn (RL²), Differentiable Hebbian plasticity, Neuromodulación diferenciable (Backpropamine), Catastrophic forgetting, OML y ANML, Open-ended algorithms, POET y goal switching

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=5s) | **Presentación del orador y trabajos previos** | Se presenta a Jeff Clune y se mencionan proyectos de ecología automatizada, AI Neuroscience y Go-Explore en RL. |
| [02:46](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=166s) | **Caminos hacia la IA general: manual vs. AI-GAs** | Se contrasta el enfoque manual de diseñar bloques de construcción con la idea de aprender todo desde ejemplos simples. |
| [05:56](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=356s) | **Los tres pilares de los AI-GAs y el debate** | Se describen arquitecturas, algoritmos de aprendizaje y entornos como pilares, junto con costos de cómputo y riesgos de seguridad. |
| [11:42](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=702s) | **Generative Teaching Networks para búsqueda de arquitecturas** | Se presenta la idea de meta-aprender a generar datos sintéticos que permitan estimar rápido la calidad de una arquitectura. |
| [15:24](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=924s) | **Estructura del GTN y estabilización del meta-entrenamiento** | Se explica el bucle interno y externo del GTN y cómo weight normalization mejora la estabilidad del entrenamiento. |
| [18:35](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=1115s) | **Muestras sintéticas y curriculum de códigos Z** | Se muestran imágenes generadas que parecen extrañas pero sirven para entrenar, y se incorpora un curriculum aprendido. |
| [21:41](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=1301s) | **Comparación con datos reales y resultados en CIFAR** | Se compara la velocidad de aprendizaje con datos sintéticos frente a datos reales en MNIST y CIFAR, y su uso en NAS. |
| [24:18](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=1458s) | **Correlación de rankings de arquitecturas y resultados en RL** | Se muestra que el GTN ordena bien las arquitecturas con mucho menos cómputo y se presenta un resultado preliminar en pole balancing. |
| [27:57](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=1677s) | **Dos escuelas de meta-learning: MAML y RNN que aprende** | Se contrastan los métodos que meta-aprenden pesos iniciales para SGD con los que usan RNN que aprenden dentro de su activación. |
| [31:36](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=1896s) | **Differentiable Hebbian learning: aprendizaje en los pesos** | Se introduce la plasticidad Hebbiana entrenada con SGD para que la red almacene información en sus pesos durante la vida útil. |
| [41:44](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=2504s) | **Neuromodulación diferenciable y eligibility traces** | Se explica cómo una neurona modula el aprendizaje de otras partes de la red y la variante con eligibility traces. |
| [44:57](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=2697s) | **Catastrophic forgetting y terminología de meta-entrenamiento** | Se define el olvido catastrófico como problema central y se fijan términos de meta-training y meta-testing para el aprendizaje continuo. |
| [51:17](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=3077s) | **OML y ANML: meta-aprender a aprender sin olvidar** | Se presentan OML, que aprende representaciones dispersas, y ANML, que usa neuromodulación para gatear activaciones, con resultados en Omniglot. |
| [1:03:26](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=3806s) | **Entornos generados automáticamente y algoritmos open-ended** | Se plantea que los algoritmos deben inventar sus propios desafíos, con la evolución y la cultura humana como ejemplos. |
| [1:08:43](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=4123s) | **POET: goal switching, curricula y resultados en robots** | Se describe POET, que co-evoluciona entornos y agentes con transferencia entre pares, y los resultados en robots caminantes. |
| [1:15:29](https://www.youtube.com/watch?v=cZUdaqTC1TA&t=4529s) | **Conclusiones y preguntas: manual vs. AI-GAs y robótica** | Se cierra el paradigma AI-GAs y se responde sobre la relación con Uber, el cruce entre ambos caminos y la transferencia sim-to-real en robótica. |
