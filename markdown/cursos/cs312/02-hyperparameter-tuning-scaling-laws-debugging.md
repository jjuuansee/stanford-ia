# Hyperparameter Tuning, Scaling Laws & Debugging

**CS312 — Deep Learning Alchemy** · Clase 2 de 12 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=tc5AVfyWkVs)

## Resumen

Clase de Stanford CS312 sobre el mindset experimental del deep learning, comparado con la biología. Cubre tuning de hyperparameters (con casos donde no tunearlos llevó a conclusiones falsas), scaling laws para correr experimentos más baratos, estocasticidad y significancia estadística, y técnicas de debugging de entrenamiento mirando loss curves y estadísticas internas.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** experiment loop, hyperparameter tuning, learning rate y batch size, scaling laws, vmap, estocasticidad e inicialización, sistemas caóticos, paired significance test, loss curves y learning rate schedule, activaciones, gradientes y cotangents, QK norm, controles conocidos (known good)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tc5AVfyWkVs) | **Introducción y logística de la clase** | Se plantea que la clase y la asignación 1 buscan que se acostumbren a la naturaleza experimental del deep learning. |
| [01:08](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=68s) | **El deep learning como ciencia experimental** | Se presenta el experiment loop (idea, código, experimento, observación) y las cuatro partes de la clase: hyperparameters, scaling, estocasticidad y debugging. |
| [05:18](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=318s) | **Qué es un hyperparameter y por qué importa** | Se define hyperparameter, el problema de atribución entre outcome y elecciones, y por qué el learning rate es el más importante. |
| [08:54](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=534s) | **Casos donde no tunear hyperparameters engaña** | Ejemplos con DP-SGD, repetición de datos con weight decay alto y comparaciones de optimizadores (Mars, Lion) contra AdamW mal tuneado. |
| [14:42](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=882s) | **Espacio de hyperparameters y defaults** | El espacio es grande y solo es manejable por los buenos defaults y porque muchos hyperparameters se desacoplan. |
| [16:19](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=979s) | **Estudio de StepFun: learning rate y batch size** | Se analiza cómo luce el landscape cuadrático en escala log y cómo los óptimos cambian con el tamaño del modelo y los datos. |
| [22:39](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=1359s) | **Trucos: vmap y tunear a escala chica** | Se usa vmap para fusionar corridas de hyperparameters en modelos chicos y se recomienda elegir una escala donde se pueda tunear bien. |
| [25:50](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=1550s) | **Experimentar eficientemente: la analogía con biología** | Los costos de entrenamiento crecen mucho, así que se escalan hacia abajo los experimentos como los model organisms en biología. |
| [30:32](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=1832s) | **Historia y forma de las scaling laws** | Recorrido desde Bell Labs 1993 hasta Hestness 2017, con la forma sigmoidal en log-scale que da power laws y el ajuste tipo Chinchilla. |
| [35:14](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=2114s) | **Cuándo fallan las scaling laws** | Caso de Marin donde un run grande explota pese a un buen fit, y problemas como contar parámetros y hyperparameters óptimos que discrepan entre papers. |
| [40:29](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=2429s) | **Fuentes de estocasticidad en el entrenamiento** | Se pregunta cuándo dos resultados son realmente distintos y se discuten data order, inicialización y augmentations como fuentes de aleatoriedad. |
| [44:08](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=2648s) | **Varianza, caos y edge of stability** | Cada fuente de aleatoriedad produce una varianza similar, SGD se comporta como sistema caótico y learning rates altos generan spikes que parecen azar. |
| [49:51](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=2991s) | **Varianza run a run y paired significance test** | Conviene conocer el desvío estándar del sistema y usar tests pareados para eliminar la varianza de los test examples. |
| [55:08](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=3308s) | **Debugging: qué observar** | Se distinguen observables externos (loss, predicciones) e internos (activaciones, gradientes, parámetros, estado del optimizador). |
| [58:47](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=3527s) | **Loss curves y learning rate schedules** | Las loss curves de pre-training son fáciles de interpretar y el schedule de learning rate deja una huella directa en su forma. |
| [1:02:59](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=3779s) | **Estadísticas internas: activaciones, cotangents y gradientes** | Xavier initialization, prenorm vs postnorm y el principio de que las estadísticas no deben crecer o achicarse con profundidad o ancho. |
| [1:07:11](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=4031s) | **Ejemplo de QK norm y attention max** | En un modelo grande sin QK norm, el máximo de attention explota mucho antes que la loss, y QK norm lo estabiliza. |
| [1:10:21](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=4221s) | **Principios de debugging y caso Marin** | Conocer qué es normal, las invariancias y los controles conocidos, ilustrado con el crecimiento de normas en gated attention en Marin. |
| [1:15:37](https://www.youtube.com/watch?v=tc5AVfyWkVs&t=4537s) | **Tips finales y cierre** | Cambiar una sola cosa a la vez, interpolar entre modelo bueno y roto, y mantener un mindset paranoico con controles bien emparejados. |
