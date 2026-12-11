# Lecture 4

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 4 de 17 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=cjTs7lH5eUs)

## Resumen

La clase introduce el meta-learning con enfoque black-box: una red neuronal (típicamente un RNN o un transformer) lee el conjunto de entrenamiento de una tarea nueva y predice sobre ejemplos de test sin actualizar pesos. Se usa Omniglot como ejemplo de few-shot learning, se comparan dos variantes de predicción de parámetros o de contexto, y se cierra conectando el enfoque con GPT-3 y el in-context learning.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** black-box meta-learning, few-shot learning, k-shot y n-way, support set y query set, Omniglot, meta-entrenamiento y meta-test, RNN como learner, vector de contexto h_i, hipernetwork, deep sets (permutation invariant), in-context learning, GPT-3

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=cjTs7lH5eUs) | **Plan de la clase y recap del problema de meta-learning** | Se repasan la formulación del problema, la hipótesis de distribución de tareas y varias preguntas sobre cuántas tareas y cuántos datos por tarea hacen falta. |
| [06:37](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=397s) | **Vistas mecanicista y probabilística del meta-learning** | Se contrasta la visión de aprender un procedimiento de aprendizaje con la de aprender un prior, y se define la terminología de support set, query set, k-shot y n-way con un ejemplo de clasificación. |
| [11:54](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=714s) | **Meta-learning como aprendizaje supervisado sobre datasets** | La función f recibe un dataset de la tarea y predice sobre un ejemplo nuevo, se aclara que en clasificación k equivale a n por k, y se define que los parámetros de f son los meta-parámetros theta. |
| [23:39](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=1419s) | **Dataset Omniglot y procedimiento de meta-entrenamiento** | Se presenta Omniglot (50 alfabetos, 1623 caracteres, 20 ejemplos por carácter) y se explica cómo muestrear tareas de tres clases con splits de train y test y etiquetas asignadas al azar. |
| [30:31](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=1831s) | **Black-box versión 1: la red predice todos los parámetros** | Un RNN lee el dataset de entrenamiento y produce los parámetros phi de una red que clasifica el ejemplo de test, y se entrena con backpropagation sobre theta sin actualizar phi. |
| [35:26](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=2126s) | **Black-box versión 2: el estado oculto como contexto** | En lugar de predecir parámetros completos, el RNN produce un vector h_i de menor dimensión que funciona como descriptor de la tarea y se usa para predecir el ejemplo de test. |
| [47:26](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=2846s) | **Meta-test con un forward pass y sin actualizar pesos** | En meta-test alcanza con un forward pass usando el training set de la tarea nueva y el ejemplo a clasificar, y se discuten las hipernetworks y por qué se llama black-box. |
| [55:21](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=3321s) | **Pérdida, muestreo de tareas y evaluación** | Se resume el algoritmo de entrenamiento con mini-batches de tareas y splits aleatorios, la pérdida supervisada por tarea, el uso de theta_g y cómo medir la variabilidad entre tareas de evaluación. |
| [1:02:09](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=3729s) | **Arquitecturas: LSTM, deep sets, attention y resultados** | Se repasan el paper de 2016 con LSTMs, las deep sets invariantes a permutación y los modelos con attention y convolución, con resultados altos en Omniglot y más bajos en Mini-ImageNet. |
| [1:06:52](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=4012s) | **Logística de la homework 1 y pros y contras del black-box** | Se describen las dos tareas de la homework 1 y se evalúan la expresividad de las redes grandes frente a su baja eficiencia de datos por ser un problema de optimización difícil. |
| [1:09:30](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=4170s) | **GPT-3 como meta-learner con in-context learning** | Se presenta GPT-3 como un meta-learner black-box entrenado sobre texto, donde el prompt cumple el rol de D_train y la generación cumple el de D_test, sin actualización de pesos. |
| [1:13:12](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=4392s) | **Ejemplos de few-shot en GPT-3 y sus fallas** | Se muestran ejemplos de one-shot y few-shot (definición de palabras, corrección de inglés, generación de artículos) y las limitaciones del modelo, con precisiones de alrededor del 50 al 60 por ciento. |
| [1:16:20](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=4580s) | **Qué condiciones hacen emerger el few-shot en LLMs** | Se explica que el few-shot emerge con datos de correlación temporal y palabras de significado dinámico, y con modelos de alta capacidad como transformers grandes frente a LSTMs. |
| [1:17:22](https://www.youtube.com/watch?v=cjTs7lH5eUs&t=4642s) | **Cierre y recordatorios de entregas** | Se cierra la clase recordando que el formulario de grupos del proyecto vence el lunes y que la homework 1 vence el miércoles de la semana siguiente. |
