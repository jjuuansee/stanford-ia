# Lecture 12 - Debugging ML Models and Error Analysis

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 13 de 21 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=ORrStCArmP4)

## Resumen

La clase de Andrew Ng propone un enfoque sistemático para aplicar machine learning y depurar algoritmos, en lugar de depender de la intuición. Presenta diagnósticos de bias y varianza, la comparación entre optimización y función objetivo, y herramientas de análisis de errores y análisis ablativo, ilustradas con un filtro anti-spam, un helicóptero autónomo y un sistema de reconocimiento facial.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Bias y varianza, Curvas de aprendizaje, Error de Bayes, Regularización, Optimización vs función objetivo, Gradient ascent y convergencia, Análisis de errores por componente, Análisis ablativo, Pipeline de ML, Simulador y función de costo, Priorización con diagnósticos, Datos pequeños y diseño de features

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ORrStCArmP4) | **Introducción: de arte a ingeniería sistemática** | Se plantea que aplicar ML bien suele depender de juicio experto, y que la clase busca convertir ese conocimiento en decisiones sistemáticas. |
| [03:41](https://www.youtube.com/watch?v=ORrStCArmP4&t=221s) | **Debugging de algoritmos y estrategias para mejorar** | Se explica que la primera implementación casi nunca funciona y se comparan estrategias de debugging buenas y malas usando un filtro anti-spam con 20% de error. |
| [09:24](https://www.youtube.com/watch?v=ORrStCArmP4&t=564s) | **Bias vs varianza con curvas de aprendizaje** | Se define el diagnóstico de bias y varianza y se muestra cómo leer las curvas de error de entrenamiento y validación según el tamaño del dataset. |
| [19:32](https://www.youtube.com/watch?v=ORrStCArmP4&t=1172s) | **Clasificar soluciones y empezar con un modelo simple** | Se decide si cada mejora (más datos, menos o más features, features de headers) ataca bias o varianza, y se recomienda partir de un modelo sencillo en proyectos nuevos. |
| [26:21](https://www.youtube.com/watch?v=ORrStCArmP4&t=1581s) | **Optimización vs función objetivo: caso SVM vs regresión logística** | Se usa el caso de un SVM que supera a la regresión logística en la métrica real para distinguir si el problema es el optimizador o la función de costo que se maximiza. |
| [42:18](https://www.youtube.com/watch?v=ORrStCArmP4&t=2538s) | **Helicóptero autónomo: simulador, costo y RL** | Se presenta el ejemplo del helicóptero con sus tres componentes (simulador, función de costo y algoritmo de RL) y los motivos por los que el vuelo sale mal. |
| [49:11](https://www.youtube.com/watch?v=ORrStCArmP4&t=2951s) | **Diagnósticos del helicóptero: simulador, RL y costo** | Se propone aislar cuál de las tres partes falla comparando el rendimiento en simulación, en el helicóptero real y el costo del piloto humano frente al del algoritmo. |
| [1:00:53](https://www.youtube.com/watch?v=ORrStCArmP4&t=3653s) | **Error analysis en pipelines de reconocimiento facial** | Se describe un pipeline de reconocimiento facial en varias etapas (background removal, detección de rostro, segmentación de ojos, nariz y boca, clasificación) y por qué conviene analizar cada componente. |
| [1:05:33](https://www.youtube.com/watch?v=ORrStCArmP4&t=3933s) | **Atribución de errores reemplazando componentes por ground truth** | Se reemplaza cada etapa por su salida perfecta en el dev set para medir cuánto mejora la precisión total y priorizar qué componente conviene mejorar. |
| [1:15:08](https://www.youtube.com/watch?v=ORrStCArmP4&t=4508s) | **Análisis ablativo en un filtro anti-spam** | Se quitan features una por una (spelling, host, headers, parser de texto) para medir cuánto aporta cada una y qué tan importante es en el sistema. |
| [1:18:20](https://www.youtube.com/watch?v=ORrStCArmP4&t=4700s) | **Cierre y preguntas finales del curso** | Se responden preguntas sobre el orden en que se quitan features y se anuncian el problem set 2 y el problem set 3. |
