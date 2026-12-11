# Artificial Intelligence & Machine Learning 11 - Generalization

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 14 de 60 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=Gq-Ah-QrOQM)

## Resumen

El video explica por qué minimizar el training loss no alcanza para generalizar, ya que el objetivo real es el error en ejemplos futuros, que se aproxima con un test set. Presenta la descomposición en approximation error y estimation error, y muestra cómo controlar el tamaño de la clase de hipótesis con feature selection, regularización L2 y early stopping.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** overfitting, training loss, rote learning, test set, error de generalización, approximation error, estimation error, clase de hipótesis, feature selection, regularización L2, norma de los pesos, early stopping

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Gq-Ah-QrOQM) | **Repaso del framework de machine learning** | Recuerda los tres componentes de diseño: clase de hipótesis, función de pérdida y algoritmo de optimización (gradient descent o SGD). |
| [00:37](https://www.youtube.com/watch?v=Gq-Ah-QrOQM&t=37s) | **Limitaciones del training loss como objetivo** | Muestra con el ejemplo de rote learning que un predictor puede tener training loss cero y aun así no servir para nada. |
| [01:42](https://www.youtube.com/watch?v=Gq-Ah-QrOQM&t=102s) | **Overfitting ilustrado en clasificación y regresión** | Compara fronteras de decisión y curvas que pasan por todos los puntos de entrenamiento contra modelos más simples que capturan la tendencia general. |
| [02:44](https://www.youtube.com/watch?v=Gq-Ah-QrOQM&t=164s) | **El objetivo real: error en ejemplos futuros** | Plantea que lo que importa es el desempeño sobre datos no vistos, y que el test set es un sustituto de esos ejemplos futuros. |
| [04:21](https://www.youtube.com/watch?v=Gq-Ah-QrOQM&t=261s) | **Marco formal: f*, clase de hipótesis y predictor aprendido** | Define f* como el predictor ideal, F como la clase de hipótesis, g como el mejor predictor dentro de F y f̂ como el que devuelve el algoritmo. |
| [05:27](https://www.youtube.com/watch?v=Gq-Ah-QrOQM&t=327s) | **Descomposición del error en approximation y estimation** | Escribe el error como la suma de approximation error (qué tan buena es la clase) y estimation error (qué tan bien se estima g con datos limitados). |
| [07:02](https://www.youtube.com/watch?v=Gq-Ah-QrOQM&t=422s) | **Cómo cambian los errores al crecer la clase** | Explica que el approximation error baja y el estimation error sube al agrandar la clase de hipótesis, y que el balance entre ambos define la generalización. |
| [08:34](https://www.youtube.com/watch?v=Gq-Ah-QrOQM&t=514s) | **Controlar la dimensionalidad con feature selection** | Muestra que lo que cuenta es la cantidad de features y no la cantidad de templates ni la complejidad de cada una, y menciona métodos manuales y automáticos como forward selection, boosting o L1. |
| [10:41](https://www.youtube.com/watch?v=Gq-Ah-QrOQM&t=641s) | **Controlar la norma de los pesos y regularización L2** | Introduce la penalización lambda sobre la norma al cuadrado de w y explica cómo el gradient descent empuja los pesos hacia cero en cada paso. |
| [12:47](https://www.youtube.com/watch?v=Gq-Ah-QrOQM&t=767s) | **Early stopping como regularización implícita** | Describe cómo cortar gradient descent antes de tiempo limita la norma de w, porque partir de cero da la norma mínima y esta crece con las iteraciones. |
| [13:48](https://www.youtube.com/watch?v=Gq-Ah-QrOQM&t=828s) | **Resumen y la idea de mantenerlo simple** | Repasa que hay que equilibrar el ajuste al training error con no dejar crecer demasiado la clase, y cierra con el mensaje de mantener los modelos simples. |
