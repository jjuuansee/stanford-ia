# Analysis Methods for NLU, Part 2: Probing

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 34 de 50 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=lZqsLuAjZ4c)

## Resumen

La clase presenta probing, método de análisis que entrena modelos supervisados sobre las representaciones ocultas de un modelo como BERT para ver qué información codifican. Explica la receta del método, la selectividad como control de la capacidad del probe y por qué los probes no dan garantías causales sobre el comportamiento del modelo.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** probing, BERTology, representaciones ocultas, probe supervisado, probe lineal, selectividad, tarea de control, capacidad del probe, inferencia causal, multi-task training, probing no supervisado, Hewitt y Liang

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=lZqsLuAjZ4c) | **Introducción al probing y BERTology** | Se presenta probing como método para saber qué información codifican las representaciones de modelos como BERT, citando a Tenney et al. 2019. |
| [00:35](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=35s) | **Dos advertencias sobre el probing** | Se advierte que un probe muy potente puede aportar información propia y que el probing no dice nada sobre causalidad respecto del input y output del modelo. |
| [01:37](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=97s) | **Alcance: probes supervisados y no supervisados** | El video se concentra en probes supervisados y deja los no supervisados para el final, con sus ventajas y limitaciones. |
| [02:07](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=127s) | **Receta del probing: hipótesis, tarea y sitio** | Se describen los pasos: formular una hipótesis sobre la estructura interna, elegir una tarea supervisada proxy y ubicar la capa o representación donde debería codificarse. |
| [03:11](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=191s) | **Entrenar un probe sobre representaciones congeladas** | Se muestra cómo se arma un dataset con vectores extraídos del modelo y etiquetas de la tarea para entrenar un modelo lineal o un tagger encima. |
| [04:46](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=286s) | **¿Probamos el modelo o aprendemos otro?** | El probe es un modelo supervisado nuevo cuyas entradas son parámetros congelados, por lo que puede costar distinguir qué aprendió el probe y qué ya estaba en el modelo. |
| [05:49](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=349s) | **Selectividad y tareas de control** | Hewitt y Liang proponen medir la selectividad como la diferencia entre el rendimiento en la tarea real y en una tarea de control con etiquetas aleatorias. |
| [06:51](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=411s) | **Capacidad del probe y memorización** | Los probes muy pequeños dan alta selectividad y los muy potentes tienden a memorizar el dataset, lo que reduce su utilidad para interpretar el modelo. |
| [07:21](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=441s) | **Ejemplo de causalidad: red que suma tres números** | Se plantea una red que suma tres inputs y se propone una hipótesis composicional para explicar cómo lo logra. |
| [08:22](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=502s) | **Cuando los probes engañan: la capa sin impacto** | Los probes parecen confirmar la hipótesis, pero los pesos muestran que la capa L2 no influye en la salida, así que el probe no captura la causalidad. |
| [09:55](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=595s) | **Del probing a mejores modelos: multi-task training** | Se discute si entrenar multitarea para inducir la estructura deseada sirve como vía de mejora, aunque no garantiza que esa estructura influya en el rendimiento. |
| [11:00](https://www.youtube.com/watch?v=lZqsLuAjZ4c&t=660s) | **Probes no supervisados y cierre con scorecard** | Se mencionan métodos no supervisados que evitan el problema de la potencia del probe pero no el de la causalidad, y se resume la evaluación del probing. |
