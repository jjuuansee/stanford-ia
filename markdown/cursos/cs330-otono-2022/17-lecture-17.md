# Lecture 17

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 17 de 17 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=L8YHbVZlYuw)

## Resumen

Percy Liang presenta el fenómeno de in-context learning en modelos de lenguaje como GPT-3, donde el modelo aprende una tarea a partir de ejemplos en el prompt sin actualizar sus pesos. Usa experimentos sintéticos con transformers, funciones de regresión y un modelo generativo tipo HMM para estudiar qué papel cumplen la arquitectura, los datos y el objetivo de preentrenamiento. Cierra con una mirada bayesiana del fenómeno y preguntas abiertas sobre confiabilidad, visión y el concepto de task.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** in-context learning, meta-learning, aprendizaje por gradiente vs. condicionamiento, regresión lineal y least squares, lasso y funciones dispersas, double descent, inferencia bayesiana, distribución predictiva posterior, shift entre preentrenamiento y prompting, Hidden Markov Model (HMM), instruction tuning, etiquetas aleatorias en prompts

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=L8YHbVZlYuw) | **Introducción y GPT-3: el in-context learning** | Presentación del expositor y del fenómeno de in-context learning en GPT-3, con el test de formato de fechas que descarta que sea solo memorización. |
| [03:43](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=223s) | **Por qué importa: emergencia y cambio de paradigma** | Se explican los motivos científico (comportamiento emergente no diseñado) y práctico (prototipar tareas sin recolectar datos), junto con el contraste con el supuesto clásico de train y test. |
| [05:52](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=352s) | **ICL vs. gradiente y meta-learning** | Se distingue el aprendizaje basado en gradientes del condicionamiento propio del in-context learning y se aclara su relación con el meta-learning de caja negra. |
| [10:06](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=606s) | **ICL como clase de funciones y regresión lineal** | Se define formalmente el ICL sobre una clase de funciones y se muestra que transformers entrenados desde cero imitan a least squares en regresión lineal. |
| [15:22](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=922s) | **Robustez ante cambios de distribución** | Se prueban cambios de distribución en los x, en la covarianza y con ruido en las etiquetas, donde el transformer se aproxima a least squares y muestra un pico similar al double descent. |
| [18:31](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=1111s) | **Funciones dispersas, redes ReLU y árboles** | El transformer aprende a comportarse como lasso y como gradient descent sobre redes ReLU, supera a XGBoost en árboles de decisión y mejora con el tamaño del modelo, sobre todo al extrapolar. |
| [24:17](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=1457s) | **Resumen de la primera parte y preguntas** | Síntesis del enfoque con datos sintéticos y preguntas abiertas sobre los algoritmos aprendidos, el rol de la arquitectura y cómo se integra el conocimiento previo. |
| [31:07](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=1867s) | **ICL como inferencia bayesiana** | Se introduce el marco bayesiano en el que el modelo aprende directamente la distribución predictiva posterior, sin representar explícitamente el parámetro latente theta. |
| [36:58](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=2218s) | **Modelo HMM y desajuste de distribución** | Se presenta un modelo generativo de juguete con mezcla de HMMs donde los prompts cambian de tema abruptamente, lo que genera transiciones de baja probabilidad, junto con el supuesto teórico y consejos prácticos de prompting. |
| [46:31](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=2791s) | **Dataset sintético y experimentos con etiquetas** | Experimentos con el dataset sintético que muestran mejoras con ejemplos más largos y mayor precisión con modelos más grandes sin mejor loss, y una degradación mínima con etiquetas aleatorias o mezcladas. |
| [55:06](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=3306s) | **Resumen bayesiano y cierre conceptual** | Recapitulación de por qué el enfoque bayesiano sirve para entender el ICL y de los dos proyectos presentados, con la idea de que el concepto de task queda corto frente a los modelos de lenguaje. |
| [1:00:32](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=3632s) | **Q&A: instruction tuning y generalización** | Preguntas sobre destilación y fine-tuning: el instruction tuning mejora el ICL, pero Percy considera que le quita parte de la sorpresa y del valor de la generalización a nivel meta. |
| [1:05:19](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=3919s) | **ICL en visión y confiabilidad** | Se discute si el ICL existe en visión (Flamingo como ejemplo) y por qué el ICL es menos confiable que el fine-tuning o el retrieval cuando hay muchos ejemplos. |
| [1:10:35](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=4235s) | **Por qué funcionan las etiquetas aleatorias** | Se sostiene que los inputs y el formato le dan al modelo pistas sobre la tarea, y se estima cuántos ejemplos hacen falta para fijarla, con la advertencia de que las etiquetas pueden sesgar la respuesta. |
| [1:14:51](https://www.youtube.com/watch?v=L8YHbVZlYuw&t=4491s) | **Composición de modelos y qué cuenta como ICL** | Se debate si convertir imágenes en texto con CLIP y prompting cuenta como ICL en visión, y por qué encadenar sistemas no explica el comportamiento emergente que interesa. |
