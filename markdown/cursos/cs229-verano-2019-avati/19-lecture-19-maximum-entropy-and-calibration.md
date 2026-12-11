# Lecture 19 - Maximum Entropy and Calibration

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 19 de 23 · 1 h 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=i6d5QTmPXiw)

## Resumen

La clase retoma conceptos de teoría de la información como entropía y divergencia KL, y muestra cómo la familia exponencial surge del principio de máxima entropía bajo restricciones lineales. Luego demuestra que maximizar la entropía equivale a maximizar la verosimilitud, y conecta este resultado con la calibración de probabilidades mediante proper scoring rules.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Principio de máxima entropía, Familia exponencial, Log-partition function, Divergencia KL, Entropía cruzada, Estimación por MLE, Multiplicadores de Lagrange, Calibración, Calibration plot, Platt scaling, Isotonic regression, Proper scoring rule

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=i6d5QTmPXiw) | **Introducción y agenda de la clase** | Se presentan los temas del día: máxima entropía, calibración y, si alcanza el tiempo, variantes de EM y VAE. |
| [01:08](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=68s) | **Repaso de PCA y reducción de dimensionalidad** | Se recuerda que PCA proyecta los datos sobre un subespacio de baja dimensión usando los autovectores principales de X transpuesta por X. |
| [02:15](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=135s) | **Repaso de ICA y recuperación de fuentes independientes** | Se explica el modelo de mezcla X = AS con fuentes no gaussianas y cómo estimar la matriz de desmezcla W por máxima verosimilitud con gradient ascent. |
| [04:55](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=295s) | **Divergencia KL, entropía y entropía cruzada** | Se definen la divergencia KL (no simétrica), la entropía como medida de incertidumbre y la entropía cruzada, relacionadas por KL = cruzada menos entropía. |
| [08:34](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=514s) | **Familia exponencial: parámetro natural y log-partition** | Se presenta la forma general de la familia exponencial con base measure, estadísticos suficientes, parámetro natural y función log-partition, cuya derivada da la media. |
| [11:12](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=672s) | **Estimación MLE del parámetro natural** | Se deriva el estimador de máxima verosimilitud igualando el gradiente a cero, lo que lleva a aplicar la inversa de A' sobre la media muestral de los T(y_i). |
| [20:00](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=1200s) | **Principio de máxima entropía y restricciones lineales** | Se plantea estimar una distribución a partir de datos finitos traduciéndolos en restricciones de momentos y eligiendo, entre las distribuciones factibles, la de mayor entropía. |
| [36:16](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=2176s) | **Lagrangiano y derivación de la distribución óptima** | Se construye el Lagrangiano con multiplicadores eta y lambda y se deriva respecto de P_i, obteniendo una forma exponencial para la distribución. |
| [47:21](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=2841s) | **Forma exponencial como consecuencia de máxima entropía** | Al normalizar la distribución aparece la función de partición Z y su logaritmo A, de modo que la solución de máxima entropía queda exactamente como familia exponencial. |
| [52:25](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=3145s) | **Justificación de maximizar entropía y preguntas** | Se argumenta que maximizar entropía es lo menos comprometido con supuestos extra, se compara con la varianza y se aclaran los términos del Lagrangiano. |
| [1:00:50](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=3650s) | **Estimación de eta mediante máxima entropía** | Se deriva el gradiente respecto de eta del Lagrangiano y se obtiene la condición A'(eta) = C, con C dado por las medias muestrales. |
| [1:06:57](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=4017s) | **Equivalencia entre máxima entropía y MLE** | Se muestra que el estimador de máxima entropía coincide con el de MLE en familias exponenciales, y se menciona la dualidad entre máxima entropía y minimización de KL. |
| [1:11:27](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=4287s) | **Calibración de probabilidades y calibration plot** | Se define calibración como que las probabilidades predichas coincidan con las frecuencias observadas, y se explica cómo construir el gráfico con bins sobre un conjunto de validación. |
| [1:17:21](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=4641s) | **Ejemplo de lluvia y utilidad de la calibración** | Se ilustra con un pronóstico de lluvia por qué interesa una estimación de incertidumbre y no solo una clasificación binaria. |
| [1:18:57](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=4737s) | **Recalibración con Platt scaling e isotonic regression** | Se presentan técnicas de post-procesamiento que ajustan las probabilidades sin cambiar el orden de las predicciones, y se discute el efecto de cambiar de dominio. |
| [1:24:53](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=5093s) | **Calibración versus accuracy** | Se muestran contraejemplos que prueban que un modelo puede ser preciso sin estar calibrado, y viceversa, por lo que conviene mirar también el histograma de probabilidades. |
| [1:30:48](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=5448s) | **Proper scoring rules y su relación con calibración** | Se define la proper scoring rule como aquella cuyo valor esperado se maximiza al predecir la distribución verdadera, lo que empuja al modelo a estar bien calibrado. |
| [1:46:21](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=6381s) | **Log-loss como proper scoring rule vía KL** | Se demuestra que la negative log-likelihood es una proper scoring rule porque la diferencia esperada se reduce a una divergencia KL no negativa, cerrando la conexión entre máxima entropía y calibración. |
| [1:51:09](https://www.youtube.com/watch?v=i6d5QTmPXiw&t=6669s) | **Cierre y adelanto de EM y variational autoencoders** | Se resume que máxima entropía lleva a MLE y a modelos calibrados, y se anuncia que la próxima clase verá variantes de EM y VAE. |
