# Lecture - 2 overview

**EE104 — Introduction to Machine Learning** · Clase 2 de 19 · 39 min · [Ver en YouTube](https://www.youtube.com/watch?v=zGTrvVtk7MI)

## Resumen

La clase introduce el machine learning como alternativa a los sistemas basados en reglas escritas a mano: en lugar de codificar el conocimiento, el algoritmo aprende un modelo a partir de datos históricos. Explica la construcción y validación de modelos, la distinción entre aprendizaje supervisado y no supervisado (regresión y clasificación), las métricas de desempeño, el problema del overfitting y el empirical risk minimization, y cierra con ejemplos, datasets y herramientas de software.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Sistemas basados en conocimiento vs. machine learning, Features y representación de datos, Clase de modelo y parámetros, Aprendizaje supervisado vs. no supervisado, Regresión vs. clasificación, Train set, test set y validación, Overfitting, RMS error y error rate, Likelihood, Empirical risk minimization y loss function, Datasets: MNIST, ImageNet, Kaggle, Frameworks como Flux, TensorFlow y Keras

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zGTrvVtk7MI) | **Introducción: knowledge-based vs. machine learning** | Se presenta la idea general de IA y se compara la programación con reglas escritas por expertos frente a un predictor aprendido de datos históricos, usando diagnóstico médico como ejemplo. |
| [03:16](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=196s) | **Construcción del modelo: features, clase y parámetros** | Se explica que construir un modelo implica transformar los datos en features, elegir la forma del modelo (como una recta, un árbol o una red neuronal) y ajustar sus parámetros. |
| [06:37](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=397s) | **Validación y prueba del modelo** | Se explica que el modelo debe probarse con datos que no se usaron para entrenarlo, y que el proceso de construcción y prueba es iterativo. |
| [07:42](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=462s) | **Tipos de modelos: supervisado y no supervisado** | Se distingue entre predicción supervisada (regresión y clasificación) y modelado no supervisado, y entre predicciones puntuales y probabilísticas. |
| [12:05](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=725s) | **Ejemplos de problemas supervisados y no supervisados** | Se revisan casos como predicción de lluvia, reconocimiento de rostros, diagnóstico, clustering de clientes, riesgo de accidentes, detección de anomalías y generación de datos sintéticos. |
| [19:31](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=1171s) | **Métricas de desempeño: RMS, error rate y likelihood** | Se presentan el error cuadrático medio y su raíz para regresión, el error rate para clasificación y la likelihood para modelos probabilísticos. |
| [22:48](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=1368s) | **División train/test y overfitting** | Se explica que los datos deben separarse en entrenamiento y prueba, y que un modelo que memoriza el train set sin generalizar sufre overfitting. |
| [25:25](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=1525s) | **Empirical risk minimization y funciones de pérdida** | Se describe cómo elegir los parámetros minimizando la pérdida promedio sobre los datos de entrenamiento, con una loss function como figura de mérito. |
| [27:05](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=1625s) | **Ejemplo de diagnóstico con síntomas booleanos** | Se modela la predicción de una enfermedad a partir de diez síntomas binarios como un clasificador evaluado por su error rate, y se comenta la conveniencia de agregar más variables. |
| [30:20](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=1820s) | **Datasets: MNIST, ImageNet, Street View y Lyft** | Se presentan datasets clásicos y públicos, como MNIST, ImageNet, imágenes de números de Street View y los datos de sensores de Lyft para autos autónomos. |
| [36:47](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=2207s) | **Software de machine learning y aceleración por GPU** | Se enumeran frameworks como Torch, Keras, TensorFlow y Flux, se destaca el soporte para GPUs y la ejecución en la nube, y se menciona que se usará Flux en Julia. |
| [37:52](https://www.youtube.com/watch?v=zGTrvVtk7MI&t=2272s) | **Filosofía del curso: entender más que programar** | Se aclara que el curso busca enseñar cómo funciona el machine learning, cómo formular problemas y elegir modelos, con poco código escrito a mano. |
