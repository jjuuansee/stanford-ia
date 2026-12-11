# Lecture 16

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 16 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=i-wi7kwBzHU)

## Resumen

Jascha Sohl-Dickstein presenta los learned optimizers, optimizadores cuyas reglas de actualización se aprenden con meta-learning en lugar de diseñarse a mano. Explica por qué creen que van a reemplazar a los métodos tradicionales, qué desafíos técnicos todavía los frenan (generalización, inestabilidad, costo de entrenamiento) y muestra qué ya logran, con una demo en CoLab.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** learned optimizers, meta-learning, outer loop e inner loop, RNN por parámetro como optimizador, generalización entre tareas y escalas, análisis con sistemas dinámicos, edge of stability, Evolution Strategies, Persistent Evolution Strategies (PES), sesgo de partial unrolls, aprendizaje no supervisado con reglas meta-aprendidas, JAX y vectorización

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=i-wi7kwBzHU) | **Motivación: reemplazar optimizadores diseñados a mano** | El expositor compara la historia del deep learning, donde los features aprendidos superaron a los diseñados a mano, con la idea de aprender también los optimizadores, las loss functions y las arquitecturas. |
| [05:51](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=351s) | **Qué es un learned optimizer** | Se define el optimizador como una función aprendida u con parámetros theta, entrenada en un outer loop mientras el inner loop optimiza el modelo objetivo, y se muestra una arquitectura típica tipo RNN por parámetro. |
| [13:10](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=790s) | **Generalización a nuevas tareas de optimización** | Se muestra que entrenar sobre más de mil tareas mejora la generalización, pero que generalizar de problemas chicos a escalas grandes como GPT-3 sigue siendo un problema abierto. |
| [20:13](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=1213s) | **Interpretar qué aprende el optimizador aprendido** | Usando herramientas de sistemas dinámicos sobre un GRU por parámetro, se encuentra que el optimizador aprende learning rate adaptativo y gradient clipping, ajustados a cada tarea. |
| [27:13](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=1633s) | **Decisiones de arquitectura y costo de overhead** | Se discuten las invariancias de escala de gradientes y parámetros, la normalización de las entradas y el trade-off entre más features y más overhead computacional, con arquitecturas jerárquicas como solución parcial. |
| [32:30](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=1950s) | **Inestabilidad caótica del outer-training** | Se muestra con ejemplos que pequeños cambios en el learning rate de Adam generan trayectorias muy distintas, y que el óptimo suele caer en el borde de la divergencia, lo que vuelve caótico el meta-loss landscape. |
| [43:28](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=2608s) | **Suavizar la landscape con Evolution Strategies** | Se propone convolucionar el meta-loss con una gaussiana usando variational optimization, comparando el estimador de Evolution Strategies con el de reparameterización, que es mucho más ruidoso cuando la landscape es caótica. |
| [52:08](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=3128s) | **Costo del meta-entrenamiento y partial unrolls** | Se explica que entrenar un optimizador multiplica el costo, que los partial unrolls introducen sesgo hacia learning rates chicos, y se presenta Persistent ES como una forma de corregir ese sesgo. |
| [1:00:48](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=3648s) | **Qué logran hoy los learned optimizers** | Se comparan con Adam bien ajustado en tareas específicas, se muestra que optimizar validation loss mejora la generalización y que el método gana con poco presupuesto de hiperparámetros pero pierde con mucho. |
| [1:09:12](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=4152s) | **Aprendizaje no supervisado con reglas meta-aprendidas** | Se meta-entrena una regla de actualización no supervisada cuyas representaciones resultan útiles para tareas posteriores, y se muestra que aprende cosas como plantillas de dígitos o bordes orientados. |
| [1:12:54](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=4374s) | **Demo en CoLab: entrenar un learned optimizer** | Se entrena en una sola TPU core un optimizador con la librería en JAX que se está abriendo, se compara contra Adam con grid search y se prueba su generalización a una red más grande. |
| [1:20:23](https://www.youtube.com/watch?v=i-wi7kwBzHU&t=4823s) | **Conclusiones y problemas abiertos** | Se resumen los problemas abiertos (distribución de entrenamiento, interpretabilidad, inductive biases, landscapes caóticas, costo, sesgo de unrolls y escalado), los logros actuales y el anuncio de la librería open-source. |
