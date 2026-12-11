# Lecture 9: Scaling laws 1

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 9 de 17 · 1 h 05 min · [Ver en YouTube](https://www.youtube.com/watch?v=6Q-ESEmDf4Q)

## Resumen

Clase de Stanford CS336 sobre scaling laws: arranca con su historia y fundamentos teóricos (data scaling, power laws en log-log), sigue con cómo usar scaling laws para decidir arquitectura, optimizador, hiperparámetros, batch size y learning rate, y termina con el análisis de Chinchilla (compute óptimo entre tokens y parámetros) y la tendencia actual a entrenar con muchos más tokens por parámetro.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** scaling laws, power law en log-log, data scaling, excess error / irreducible error, intrinsic dimensionality, critical batch size, muP (parametrización estable del learning rate), joint data-model scaling, Chinchilla (20 tokens por parámetro), IsoFLOP analysis, cosine learning rate schedule, tokens por parámetro e inference cost

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6Q-ESEmDf4Q) | **Motivación: construir el mejor LM con 100k H100** | Se plantea el escenario de tener mucho cómputo y la necesidad de ir más allá de copiar a otros, usando scaling laws para extrapolar desde modelos chicos a grandes. |
| [02:42](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=162s) | **Historia y contexto de las scaling laws** | Desde las cotas de generalización de ML teórico y el paper de Bell Labs de 1993, pasando por Banko y Brill, hasta Hestness 2017 con sus tres regiones de comportamiento. |
| [10:29](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=629s) | **Preguntas: ¿siempre hay scaling? Inverse scaling** | Se discute cuándo no se observa scaling, como en el inverse scaling prize y en situaciones fuera de distribución. |
| [12:05](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=725s) | **Data scaling: power laws en log-log** | Se muestran las relaciones lineales en log-log para compute, datos y parámetros según Kaplan, definiendo el excess error y la región de power law. |
| [15:43](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=943s) | **Por qué polinomial: estimación de la media y dimensión intrínseca** | Con el ejemplo de estimar la media (pendiente -1) y un regresor no paramétrico en cajas (pendiente -1/D) se explica por qué las pendientes empíricas son tan chicas y su relación con la intrinsic dimensionality. |
| [20:57](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=1257s) | **Usos del data scaling: mezclas y multi-epoch** | Se usan las data scaling laws para elegir composición de datos, entender rendimientos decrecientes al repetir datos y decidir entre repetir datos buenos o sumar datos nuevos de menor calidad. |
| [24:43](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=1483s) | **Preguntas sobre el tamaño del modelo en data scaling** | Se aclara que en los plots de data scaling se usa un modelo muy grande para no saturar, y que en compute scaling modelo y datos crecen juntos. |
| [26:14](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=1574s) | **Scaling de arquitectura y optimizador** | Se comparan Transformers vs LSTMs, otras arquitecturas (GLU y mixture of experts ganan) y SGD vs Adam, viendo offsets constantes de compute. |
| [29:51](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=1791s) | **Depth vs width y parámetros de embedding** | El aspect ratio tiene una cuenca amplia de valores buenos, y se advierte que los parámetros de embedding no escalan igual que los no-embedding ni los parámetros de MoE. |
| [32:25](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=1945s) | **Hiperparámetros conscientes de la escala** | Si las curvas no se cruzan, se pueden analizar hiperparámetros a una escala chica y transferirlos, con ejemplos de aspect ratio, feedforward ratio y attention head dimension. |
| [34:32](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=2072s) | **Batch size y critical batch size** | Se explica el noise scale, el critical batch size donde aparecen rendimientos decrecientes y cómo crece al bajar el loss objetivo. |
| [38:42](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=2322s) | **Learning rate y muP** | El learning rate óptimo cambia con el ancho del modelo, y la reparametrización muP busca que el óptimo se transfiera estable entre escalas. |
| [41:51](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=2511s) | **Preguntas sobre batch size y noise scale** | Se aclara la intuición de por qué un loss objetivo menor admite batch sizes mayores y qué es el noise scale. |
| [43:25](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=2605s) | **Cuidado: perplexity vs tareas downstream** | El scaling es limpio para log loss pero mucho menos predecible en benchmarks downstream, con el caso de state space models. |
| [45:34](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=2734s) | **Procedimiento de diseño basado en scaling laws** | Se resume la receta: entrenar varios modelos chicos, ajustar la ley y extrapolar decisiones, con excepciones como el learning rate. |
| [47:09](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=2829s) | **Scaling conjunto de datos y modelo** | Se presentan las formas funcionales de Rosenfeld y Kaplan que modelan el error en función de datos y parámetros, y su buena extrapolación. |
| [50:47](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=3047s) | **Chinchilla: métodos 1 y 2 (envelope e IsoFLOP)** | Se explica el objetivo del compute óptimo, la razón de unos 20 tokens por parámetro, el problema del cosine learning rate truncado en Kaplan y los métodos de lower envelope e IsoFLOP. |
| [58:12](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=3492s) | **Método 3 y la replicación de Epoch AI** | El ajuste de curva conjunto daba estimaciones distintas, y la replicación de Epoch AI mostró que era un error de curve fitting que al corregirse coincide con los otros métodos. |
| [1:01:17](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=3677s) | **Más allá de Chinchilla: costo de inferencia** | Los tokens por parámetro subieron de 2 a 20 y mucho más, porque en productos importa el costo de inferencia y se prefiere modelos chicos entrenados con muchos datos. |
| [1:02:50](https://www.youtube.com/watch?v=6Q-ESEmDf4Q&t=3770s) | **Caso de diffusion y cierre** | El mismo análisis IsoFLOP funciona para modelos de difusión de texto, y se cierra resumiendo que log-linearidad sirve para hiperparámetros y trade-offs entre modelo y datos. |
