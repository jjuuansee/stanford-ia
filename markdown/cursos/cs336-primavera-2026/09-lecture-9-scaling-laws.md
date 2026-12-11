# Lecture 9: Scaling Laws

**CS336 — Language Modeling from Scratch (Primavera 2026)** · Clase 9 de 18 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=Q15rhEWZPQ4)

## Resumen

Primera de dos clases sobre scaling laws: muestra que el error de los modelos de lenguaje decae como power law respecto de datos, parámetros y compute, y cómo usar esas regularidades para tomar decisiones de ingeniería (arquitectura, optimizador, batch size, learning rate) a partir de runs chicos. Cierra con el caso Chinchilla vs Kaplan, el trade-off entre tamaño de modelo y datos, y la importancia de los detalles al ajustar un scaling law.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** scaling laws, power law, data scaling, intercept vs slope, critical batch size, learning rate y width, mu p, IsoFLOP, Chinchilla (20 tokens por parámetro), Kaplan vs Chinchilla, mixture of experts scaling, overtraining

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Q15rhEWZPQ4) | **Motivación: el run de 10.000 B200** | Se plantea el problema de entrenar un modelo enorme sin poder probar todas las decisiones en el run final, y cómo los scaling laws extrapolan de escala chica a grande. |
| [04:14](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=254s) | **Historia y raíces de los scaling laws** | Conexión con generalization bounds, Vapnik en 1993, Banko y Brill, Kolachina y Hestness 2017 como antecedentes de los power laws. |
| [11:09](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=669s) | **Data scaling laws y relaciones log-log** | Distintos ejes (compute, datos, parámetros) linealizan el test loss en escala log-log, y se muestra el caso de Kaplan 2020. |
| [15:18](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=918s) | **Por qué aparece un power law: estimación** | Con estimación de la media da error 1/n; para funciones no paramétricas el exponente es 1/d, lo que explica las pendientes chicas de las redes neuronales. |
| [21:42](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=1302s) | **Mezcla de datos, repetición y filtrado** | Las interventions suelen cambiar el intercept y no la slope; se discuten data mixtures, repetición de epochs, infinite compute y filtrado dependiente de la escala. |
| [30:07](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=1807s) | **Scaling para arquitecturas y optimizadores** | Se comparan transformers vs LSTMs, SGD vs Adam y variantes de arquitectura mediante curvas de scaling, y se mira el aspect ratio como cantidad invariante a la escala. |
| [37:26](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=2246s) | **Qué cuenta como parámetro; scaling en MoE** | Contar o no embeddings cambia los resultados, y en mixture of experts los parámetros inactivos igual reducen la loss, favoreciendo mayor sparsity. |
| [41:07](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=2467s) | **Critical batch size** | Se explica el régimen limitado por ruido vs por sesgo, cómo estimar el critical batch size y cómo crece al bajar la loss objetivo. |
| [48:27](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=2907s) | **Learning rate, mu p y escala** | El learning rate óptimo baja con el ancho; se contrastan predecir el mínimo con scaling laws o reparametrizar con mu p. |
| [51:09](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=3069s) | **Upstream vs downstream y preguntas** | La perplexity escala limpio pero no siempre transfiere a tareas downstream; se discute varianza, singletons y train vs val loss. |
| [56:55](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=3415s) | **Leyes conjuntas de modelo y datos** | Las formas funcionales de Kaplan y Rosenfeld relacionan tamaño de modelo y datos con la loss y permiten optimizar bajo un presupuesto de FLOPs. |
| [1:01:06](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=3666s) | **Chinchilla: tres métodos de ajuste** | Lower envelope, IsoFLOP y ajuste de superficie paramétrica, que concluyen en escalar parámetros y tokens de forma pareja (20 tokens por parámetro). |
| [1:07:24](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=4044s) | **Por qué Kaplan y Chinchilla discrepan** | Conteo de parámetros, warmup del learning rate y batch size fijo explican la diferencia, más el análisis de Pearce y Song y la corrección de Epoch AI al método 3. |
| [1:14:19](https://www.youtube.com/watch?v=Q15rhEWZPQ4&t=4459s) | **Overtraining, IsoFLOP y cierre** | En producción se entrena de más para abaratar el serving; IsoFLOP sigue siendo buen default y se resumen las ideas de la clase. |
