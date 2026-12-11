# Stanford Seminar - Modeling and interacting with other agents, Claire Tomlin

**Videos sueltos de IA** · Clase 54 de 98 · 1 h 02 min · [Ver en YouTube](https://www.youtube.com/watch?v=jIY2av8PaNQ)

## Resumen

Claire Tomlin presenta su enfoque para diseñar sistemas de control seguros que interactúan con otros agentes, sean personas o sistemas autónomos, con aplicaciones en control de tráfico aéreo, drones y robótica. Recorre el análisis de alcanzabilidad (reachability) con ecuaciones de Hamilton-Jacobi, la relajación de supuestos del peor caso mediante juegos con retroalimentación, y el uso de aprendizaje para inferir parámetros de comportamiento de otros agentes.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** reachability, conjuntos alcanzables, ecuación de Hamilton-Jacobi-Isaacs, juegos diferenciales, reach-avoid, level set methods, feedback Nash equilibrium, Deep Reach, redes SIREN, modelo Boltzmann de racionalidad, parámetro beta, aprendizaje bayesiano, control de tráfico aéreo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jIY2av8PaNQ) | **Motivación: interacción con otros agentes en sistemas críticos** | Se plantea la necesidad de pensar el control considerando personas y agentes autónomos, con foco en seguridad y garantías formales. |
| [02:17](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=137s) | **Control de tráfico aéreo con controladores humanos** | Se describe un proyecto con NASA Ames para observar a controladores humanos y construir sistemas de apoyo a la decisión que respeten la confianza construida. |
| [04:51](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=291s) | **Drones de entrega, taxis aéreos e interdicción marítima** | Se presentan nuevas aplicaciones multiagente como entrega de medicamentos con drones, taxis aéreos eVTOL y vigilancia marítima. |
| [07:58](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=478s) | **Reachability como juego diferencial entre agentes** | Se formaliza el problema como un juego en el que el control busca llevar el sistema a un conjunto objetivo frente a una perturbación del peor caso. |
| [12:38](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=758s) | **Ecuación de Hamilton-Jacobi y conjuntos implícitos** | Se explica cómo representar el conjunto alcanzable como el nivel cero de una función de valor en una dimensión superior, resuelta con una PDE y una desigualdad variacional. |
| [20:58](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=1258s) | **Reach-avoid y supuestos de información en colisiones** | Se muestran conjuntos alcanzables para evasión de colisiones entre aviones según distintos supuestos sobre el comportamiento del otro agente. |
| [26:06](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=1566s) | **Experimento con quadrotores y toolboxes de level sets** | Se muestra un experimento con quadrotores controlados por personas con automatización de evasión, y se repasan las herramientas Helper OC y hj reachability. |
| [31:21](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=1881s) | **Aplicación en captura de carbono y cómputo en GPUs** | Se usan caminos de energía mínima aprovechando corrientes oceánicas para llevar vehículos de algas a zonas de nutrientes, con cómputo acelerado en GPUs. |
| [32:23](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=1943s) | **Deep Reach: redes neuronales que resuelven la PDE** | Se propone entrenar una red para aproximar la función de valor usando como supervisión la violación de la PDE, con activaciones sinusoidales para derivadas. |
| [39:38](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=2378s) | **Validación de Deep Reach en sistemas de tres aviones** | Se comparan los conjuntos aproximados por la red con cálculos en grilla y se muestra que la descomposición por pares no captura el conjunto real. |
| [40:11](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=2411s) | **Feedback Nash y el caso de fusión en autopista** | Se muestra que el equilibrio de Nash de lazo abierto no captura la reacción del otro auto, motivando un equilibrio con retroalimentación. |
| [42:47](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=2567s) | **Hipótesis múltiples y equilibrio Nash generalizado** | Se modelan hipótesis sobre las intenciones del otro agente con una variable de propiedad de restricciones que interpola entre comportamientos. |
| [47:31](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=2851s) | **Modelo Boltzmann para inferir comportamiento humano** | Se presenta un modelo de racionalidad con probabilidad de acciones proporcional a su eficiencia hacia metas, usado para predecir peatones. |
| [50:09](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=3009s) | **Parámetro beta y demo con quadrotores observando personas** | Se actualiza en tiempo real el parámetro beta de racionalidad mediante una actualización bayesiana y se muestra una demostración en el laboratorio. |
| [53:47](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=3227s) | **Reachability sobre el propio algoritmo de aprendizaje** | Se define el aprendizaje del parámetro como dinámica del sistema, para calcular el peor y mejor tiempo necesario para aprender el comportamiento del otro agente. |
| [56:22](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=3382s) | **Giro a la izquierda con plan de contingencia** | Se aplica el análisis a un auto que debe decidir si girar a la izquierda, usando reachability para planear el tiempo de observación necesario antes de actuar. |
| [58:26](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=3506s) | **Resumen de la charla y percepción integrada al control** | Se resumen los tres proyectos y se introduce el trabajo para verificar seguridad de sistemas que integran percepción, planificación y control. |
| [1:01:31](https://www.youtube.com/watch?v=jIY2av8PaNQ&t=3691s) | **Navegación social y agradecimientos finales** | Se menciona el trabajo de navegación social entre personas con funciones de seguridad y aprendizaje, y se cierra con agradecimientos a estudiantes y proyectos. |
