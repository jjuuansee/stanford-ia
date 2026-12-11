# Stanford EE274: Data Compression I 2023 I Lecture 9 - Context-based AC & LLM Compression

**Videos sueltos de IA** · Clase 35 de 98 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=B8ucNShRwjQ)

## Resumen

La clase retoma la entropy rate y la entropía condicional para procesos de Markov y estacionarios, y muestra cómo la codificación aritmética con modelos condicionales alcanza esas cotas. Luego conecta predicción y compresión, presenta modelos K-order adaptativos y sus limitaciones, y cierra con experimentos de compresión usando LLMs.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Entropía condicional, Entropy rate, Cadena de Markov, Procesos estacionarios, Arithmetic coding con modelo condicional, Predicción como compresión, Log-loss y cross entropy, Modelos K-order adaptativos, Conteos esparsos, Minimum description length, Memorización en LLMs

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=B8ucNShRwjQ) | **Introducción y plan de la clase** | Se anuncian los temas de la clase: entropy rate, compresión de texto y el inicio de LZ77 para la próxima. |
| [00:37](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=37s) | **Repaso de Markov, estacionariedad y entropía condicional** | Se recuerdan las cadenas de Markov de orden K, los procesos estacionarios, la entropía condicional y la regla de la cadena. |
| [04:49](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=289s) | **Ejercicio de tarea sobre cadena de Markov** | Se resuelve paso a paso el cálculo de entropías marginales y condicionales de una cadena de Markov y se verifica si es estacionaria. |
| [12:39](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=759s) | **Entropy rate: bloques frente a enfoque incremental** | Se comparan la codificación por bloques de longitud n con la codificación condicional símbolo a símbolo, y por qué la primera pierde correlación. |
| [15:45](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=945s) | **Arithmetic coding con probabilidades condicionales** | Se repasa cómo los intervalos se subdividen según la probabilidad condicional al contexto, y que el costo es log(1/P) por símbolo. |
| [23:10](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=1390s) | **Modelos de contexto y mejor predicción** | Se muestra que un predictor mejor asigna mayor probabilidad a lo observado, lo que da menos bits, con ejemplos de predicción de palabras en LLaMA. |
| [32:12](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=1932s) | **Decodificación simétrica y necesidad del mismo modelo** | El decoder usa el mismo modelo y el mismo historial, decodifica un símbolo por paso y lo incorpora al pasado. |
| [35:20](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=2120s) | **Modelos adaptativos frente a de dos pasadas** | Se comparan construir el modelo primero y guardarlo, o actualizarlo símbolo a símbolo, con sus ventajas, costos y errores típicos como probabilidad cero o usar datos futuros. |
| [43:14](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=2594s) | **Log-loss de ML y costo de compresión son iguales** | Se muestra que la cross entropy usada para entrenar clasificadores es el mismo costo que el de codificar con arithmetic coding, y que todo predictor es un compresor. |
| [47:18](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=2838s) | **Modelo K-order adaptativo: ejemplo y experimentos** | Se hace un ejemplo paso a paso de un modelo de primer orden con conteos y luego se comparan órdenes 0 a 3 contra gzip y bzip2 sobre un texto. |
| [57:55](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=3475s) | **Limitaciones de los modelos K-order y conteos esparsos** | Se explica que la memoria crece exponencialmente con el orden, que los conteos se vuelven esparsos con datos chicos y que el modelo no entiende la semántica. |
| [1:03:46](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=3826s) | **Two-pass, entropía empírica y minimum description length** | Se muestra que con órdenes altos la entropía empírica baja a costa de almacenar el modelo, y que hay que minimizar tamaño del modelo más tamaño de datos. |
| [1:07:54](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=4074s) | **Modelos avanzados: PPM, CTW, cmix y redes neuronales** | Se mencionan técnicas que mezclan contextos de distinto largo, como PPM y CTW, y compresores como cmix que combinan miles de modelos con una red neuronal. |
| [1:14:35](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=4475s) | **LLMs como compresores y experimentos con textos** | Se argumenta que los LLMs entrenados con log-loss son compresores, y se prueban modelos sobre una novela de 2023 y un texto en Pali, donde les cuesta vencer a bzip2. |
| [1:16:11](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=4571s) | **Memorización de LLaMA en Sherlock Holmes** | Se ve que LLaMA comprime muy bien Sherlock Holmes porque probablemente lo memorizó en el entrenamiento, lo que obliga a evaluar con datos no vistos. |
| [1:19:15](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=4755s) | **Conclusiones, recursos y evaluación con log-loss** | Se resumen los cuidados al evaluar compresión con LLMs, se sugiere calcular log-loss sin hacer arithmetic coding real y se recomiendan lecturas como el paper de DeepMind. |
| [1:19:52](https://www.youtube.com/watch?v=B8ucNShRwjQ&t=4792s) | **Cierre y anticipo de LZ77 para la próxima clase** | Se cierra la clase anticipando que la próxima vez se verá LZ77 y aspectos prácticos de compresión sin pérdida. |
