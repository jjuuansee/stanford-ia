# Lecture 16 - probabilistic classification

**EE104 — Introduction to Machine Learning** · Clase 16 de 19 · 43 min · [Ver en YouTube](https://www.youtube.com/watch?v=e0Pa5PC_8mQ)

## Resumen

La clase introduce los clasificadores probabilísticos, que devuelven una distribución de probabilidad sobre las clases en lugar de una única predicción, y los compara con los clasificadores de lista y los puntuales. Luego define la log-verosimilitud negativa promedio como métrica de evaluación y muestra que el mejor predictor constante es la distribución empírica, usando cross entropy y divergencia de Kullback-Leibler.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** clasificador probabilístico, clasificador de lista, distribución de probabilidad sobre clases, k-nearest neighbors probabilístico, maximum likelihood, log-verosimilitud negativa promedio, distribución empírica, cross entropy, entropía, divergencia de Kullback-Leibler, evaluación por log-likelihood en test

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=5s) | **De clasificadores puntuales a predicciones más generales** | Se presenta la idea de extender el clasificador puntual, que da una sola predicción, hacia predicciones más generales. |
| [00:37](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=37s) | **Clasificadores que devuelven listas ordenadas de guesses** | Se explica que un clasificador puede devolver un ranking de las mejores opciones, con ejemplos como la detección de peatones desde una cámara. |
| [04:24](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=264s) | **Ejemplos de listas: recomendación y kNN con embeddings** | Se muestran sistemas de recomendación que devuelven un top 10 y cómo kNN sobre embeddings puede devolver los k representantes más cercanos como lista. |
| [06:07](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=367s) | **Repaso de distribuciones de probabilidad sobre conjuntos finitos** | Se repasan las condiciones de una distribución (no negativa y suma uno), su notación funcional y su versión como vector K-dimensional. |
| [09:26](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=566s) | **El clasificador probabilístico como función que devuelve distribuciones** | Se define G(u) como una función que devuelve una distribución p-hat sobre V, lo que implica funciones que retornan funciones. |
| [12:39](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=759s) | **Relación entre clasificadores puntuales y probabilísticos** | Se muestra que un puntual es un caso particular de probabilístico y que se puede convertir un probabilístico en puntual por máxima verosimilitud, con el ejemplo del paraguas. |
| [15:51](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=951s) | **Formas de construir clasificadores probabilísticos** | Se enumeran árboles de decisión con hojas que contienen distribuciones, kNN probabilístico y predictores lineales o redes neuronales. |
| [16:56](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=1016s) | **Ejemplo visual de kNN probabilístico con k=8** | Se muestra en el plano cómo se calcula la probabilidad de cada color a partir de los ocho vecinos más cercanos de un punto de consulta. |
| [19:12](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=1152s) | **Evaluación de clasificadores de lista** | Se proponen métricas como el error por rango (top-1, top-2, top-3) y un sistema de puntaje ponderado por posición. |
| [21:55](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=1315s) | **Intuición para evaluar clasificadores probabilísticos** | Se plantea que un buen predictor asigna alta probabilidad al resultado que efectivamente ocurrió, con el ejemplo de lluvia. |
| [23:36](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=1416s) | **Verosimilitud de los datos bajo distribuciones predichas** | Se define la probabilidad conjunta de la secuencia de datos como producto de las probabilidades predichas, asumiendo independencia, y se la llama verosimilitud al verla como función de las distribuciones. |
| [26:53](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=1613s) | **Log-verosimilitud negativa promedio como métrica** | Se pasa al logaritmo para convertir productos en sumas, se toma el negativo para minimizar y se normaliza por N para comparar datasets de distinto tamaño. |
| [29:04](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=1744s) | **El mejor clasificador constante minimiza la NLL** | Se plantea encontrar la distribución constante p-hat que minimiza la log-verosimilitud negativa promedio, análogo a la media en square loss y la mediana en absolute loss. |
| [31:57](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=1917s) | **Cross entropy y reagrupación por categorías** | Se reescribe la suma sobre datos como suma sobre clases ponderada por la distribución empírica Q, obteniendo la cross entropy H(Q, p-hat). |
| [35:39](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=2139s) | **Entropía y cross entropy** | Se definen la cross entropy y la entropía de una distribución, y se mencionan sus usos en teoría de la información y machine learning. |
| [37:46](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=2266s) | **Divergencia de Kullback-Leibler como objetivo** | Se introduce la KL divergence como H(q, p) menos la entropía de q, lo que permite minimizar la cross entropy de forma equivalente. |
| [39:20](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=2360s) | **Prueba de no negatividad de la divergencia KL** | Se demuestra que la KL es mayor o igual que cero usando la desigualdad log x menor o igual que x menos 1, con valor cero cuando las distribuciones coinciden. |
| [42:09](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=2529s) | **Conclusión: la distribución empírica es el mejor constante** | Como la KL es mínima cuando p-hat es igual a q, el mejor predictor constante es la distribución empírica y la cross entropy resultante es la entropía de q. |
| [43:13](https://www.youtube.com/watch?v=e0Pa5PC_8mQ&t=2593s) | **Resumen: puntual, probabilístico y evaluación por log-likelihood** | Se resume que un clasificador puntual da una sola predicción, uno probabilístico da una distribución, y los probabilísticos se evalúan con log-likelihood en test. |
