# Lecture 19 - principal components analysis

**EE104 — Introduction to Machine Learning** · Clase 19 de 19 · 45 min · [Ver en YouTube](https://www.youtube.com/watch?v=c9JDVyUazKE)

## Resumen

La clase presenta el Análisis de Componentes Principales (PCA) como un modelo de datos que aproxima las observaciones por un subespacio lineal de baja dimensión. Explica la distancia a un subespacio, la pérdida empírica, la relación con la factorización matricial y la imputación de datos faltantes. Cierra con un ejemplo de Latent Semantic Indexing con TF-IDF para distinguir textos de Kant y Russell.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** PCA (Principal Component Analysis), subespacio lineal, distancia a un subespacio, proyección por mínimos cuadrados, columnas ortonormales y factorización QR, rango del modelo (rank), riesgo empírico, factorización matricial aproximada, embedding lineal aprendido, isometría aproximada, imputación de datos faltantes, SVD (singular value decomposition), TF-IDF, Latent Semantic Indexing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=c9JDVyUazKE) | **Introducción al PCA como modelo de datos** | Se presenta PCA como un método de aprendizaje no supervisado basado en un modelo de datos de subespacio. |
| [00:37](https://www.youtube.com/watch?v=c9JDVyUazKE&t=37s) | **Subespacios generados por combinaciones lineales** | Se define un subespacio como el conjunto de combinaciones lineales de vectores θ y se expresa como el producto matriz-vector Θa. |
| [02:48](https://www.youtube.com/watch?v=c9JDVyUazKE&t=168s) | **Distancia de un punto a un subespacio** | Se plantea el problema de mínimos cuadrados para hallar el punto del subespacio más cercano a x y la proyección x̂ = Θ(ΘᵀΘ)⁻¹Θᵀx. |
| [06:35](https://www.youtube.com/watch?v=c9JDVyUazKE&t=395s) | **Pérdida con columnas ortonormales y QR** | Se simplifica la distancia al subespacio cuando Θ tiene columnas ortonormales, usando la factorización QR para obtener esa base. |
| [09:18](https://www.youtube.com/watch?v=c9JDVyUazKE&t=558s) | **Modelo PCA, rango y componentes principales** | Se define la pérdida como la distancia al cuadrado al subespacio, el rango r como dimensión del modelo y las columnas de Θ como componentes principales. |
| [13:21](https://www.youtube.com/watch?v=c9JDVyUazKE&t=801s) | **Riesgo empírico y ajuste del modelo** | Se escribe el riesgo empírico como promedio de distancias al cuadrado y se busca el Θ que lo minimiza, con ejemplo geométrico para r = 1. |
| [16:34](https://www.youtube.com/watch?v=c9JDVyUazKE&t=994s) | **Formulación matricial y maximización de la norma** | Se reescribe el problema con la matriz de datos X y la norma de Frobenius, pasando a maximizar ‖XΘ‖² bajo la restricción ΘᵀΘ = I. |
| [18:10](https://www.youtube.com/watch?v=c9JDVyUazKE&t=1090s) | **SVD, autovalores y costo computacional** | Se menciona que existen algoritmos exactos (SVD o descomposición en autovalores) con costo del orden de nd² y métodos más eficientes cuando r es pequeño. |
| [18:44](https://www.youtube.com/watch?v=c9JDVyUazKE&t=1124s) | **Imputación de valores faltantes con PCA** | Con el subespacio ajustado, se completan las componentes faltantes de un vector minimizando el error solo sobre las componentes conocidas. |
| [20:54](https://www.youtube.com/watch?v=c9JDVyUazKE&t=1254s) | **Cálculo de los coeficientes óptimos a_i** | Se obtiene a_i = Θᵀx_i para Θ ortonormal y se reescribe en forma matricial como A = XΘ. |
| [24:14](https://www.youtube.com/watch?v=c9JDVyUazKE&t=1454s) | **PCA como factorización matricial aproximada** | Se muestra que X̃ = AΘᵀ = XΘΘᵀ y que PCA busca la mejor aproximación de X como producto de matrices n×r y r×d. |
| [27:36](https://www.youtube.com/watch?v=c9JDVyUazKE&t=1656s) | **Reducción de dimensión con embedding lineal** | La aplicación x ↦ a se interpreta como un embedding lineal aprendido de dimensión d a dimensión r, usado como vector de características comprimido. |
| [29:42](https://www.youtube.com/watch?v=c9JDVyUazKE&t=1782s) | **Isometría aproximada y preservación de distancias** | Se explica que el embedding de PCA aproximadamente preserva distancias, comparándolo con una isometría dada por una matriz de columnas ortonormales. |
| [32:23](https://www.youtube.com/watch?v=c9JDVyUazKE&t=1943s) | **Latent Semantic Indexing y representación de documentos** | Se introduce el corpus como matriz de conteos de palabras por documento, donde cada documento es un vector de dimensión igual al vocabulario. |
| [34:00](https://www.youtube.com/watch?v=c9JDVyUazKE&t=2040s) | **TF-IDF: frecuencia de término y de documento** | Se definen term frequency, document frequency y la ponderación TF-IDF, que reduce el peso de palabras muy comunes como 'the' o 'and'. |
| [36:47](https://www.youtube.com/watch?v=c9JDVyUazKE&t=2207s) | **Ejemplo con textos de Kant y Russell** | Se describe el corpus de 100 extractos (50 por autor), con 3.566 palabras únicas, y el preprocesamiento antes de aplicar PCA con r = 2. |
| [40:12](https://www.youtube.com/watch?v=c9JDVyUazKE&t=2412s) | **Interpretación de palabras en los componentes** | Se interpretan las entradas de Θ como pesos por palabra, mostrando qué términos empujan los documentos hacia cada autor en el plano. |
| [43:20](https://www.youtube.com/watch?v=c9JDVyUazKE&t=2600s) | **Uso del embedding para clasificación y regresión** | Se señala que el embedding de baja dimensión puede alimentar métodos de clasificación o regresión, incluso con r mayor que 2. |
| [44:25](https://www.youtube.com/watch?v=c9JDVyUazKE&t=2665s) | **Cierre del curso y despedida** | El docente da por terminada la clase, descarta la última lección prevista y despide el trimestre de primavera 2020. |
