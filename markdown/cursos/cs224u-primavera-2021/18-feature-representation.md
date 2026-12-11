# Feature Representation

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 18 de 63 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=L9ajfq6PJBI)

## Resumen

Christopher Potts presenta la séptima parte de su serie sobre análisis de sentimiento supervisado, centrada en la representación de features. Explica feature functions basadas en conteo (bag-of-words y n-gramas), cómo se relacionan con los pesos del modelo en scikit-learn, y qué limitaciones tienen. Después propone features hechas a mano y un enfoque con embeddings como features, que cierra con una implementación con GloVe.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** feature function vs features, bag-of-words, n-gramas, sparsity de la representación, marcado de negación (_NEG), DictVectorizer, pesos por clase (coef_) en regresión logística, features de longitud y ratio de palabras positivas/negativas, selección de features y chi-square, evaluación holística por perturbación de features, embeddings como features (GloVe), promedio de vectores como representación del ejemplo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=L9ajfq6PJBI) | **Introducción: objetivos de la representación de features** | Se presentan los dos objetivos de la clase: explorar ideas de features para sentimiento y repasar conceptos técnicos centrales. |
| [00:35](https://www.youtube.com/watch?v=L9ajfq6PJBI&t=35s) | **Bag-of-words, n-gramas y marcado de negación** | Se generaliza el modelo de unigramas a bigramas y trigramas, se explica el dependencia del tokenizador y el marcado _NEG, y se señalan la alta dimensionalidad y dispersión de estas representaciones. |
| [02:40](https://www.youtube.com/watch?v=L9ajfq6PJBI&t=160s) | **Feature functions vs features con scikit-learn** | Con un ejemplo en notebook (CountVectorizer-like, DictVectorizer, regresión logística) se muestra que la feature function es una fábrica y que el modelo aprende pesos por par clase-feature. |
| [06:21](https://www.youtube.com/watch?v=L9ajfq6PJBI&t=381s) | **Features hechas a mano: léxicos, scope, longitud y ratios** | Se proponen features con lexicones, marcado de scope para adverbios modales, features de longitud y un ratio de palabras positivas y negativas, que el modelo debe interpretar. |
| [08:25](https://www.youtube.com/watch?v=L9ajfq6PJBI&t=505s) | **Lenguaje no literal: ironía, hipérbole y sarcasmo** | Se discuten ejemplos como 'Not exactly a masterpiece' o 'Like 50 hours long' y por qué capturar estas sutilezas es difícil aunque ciertas features ad hoc puedan ayudar. |
| [09:27](https://www.youtube.com/watch?v=L9ajfq6PJBI&t=567s) | **Selección de features y sus trampas con chi-square** | Se advierte que evaluar features de forma individual, por ejemplo con chi-square, puede engañar por las correlaciones entre ellas, y se muestra un caso idealizado donde eso ocurre. |
| [11:33](https://www.youtube.com/watch?v=L9ajfq6PJBI&t=693s) | **Evaluación holística de features** | Se propone comparar modelos completos con features quitadas o perturbadas, más confiable aunque costoso, y se aclara que los métodos simples pueden no ser óptimos para el problema planteado. |
| [12:34](https://www.youtube.com/watch?v=L9ajfq6PJBI&t=754s) | **Representaciones distribuidas: embeddings como features** | Cada token se reemplaza por su vector de embedding (GloVe, BERT estático u otros), y se combinan con promedio o suma para obtener un vector de largo fijo que alimenta al clasificador. |
| [14:09](https://www.youtube.com/watch?v=L9ajfq6PJBI&t=849s) | **Implementación con GloVe y sst_experiment** | Se usa GloVe de 300 dimensiones con regresión logística, se configura vectorized=False porque los ejemplos ya son vectores, y se comenta que estos modelos compactos rinden bien. |
| [15:12](https://www.youtube.com/watch?v=L9ajfq6PJBI&t=912s) | **Cierre y transición hacia redes recurrentes** | Se plantea que este enfoque es un paso previo a las RNN, que generalizan el promedio aprendiendo una función de combinación para los vectores de tokens. |
