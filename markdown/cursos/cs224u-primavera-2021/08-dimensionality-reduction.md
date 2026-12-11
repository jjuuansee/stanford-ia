# Dimensionality Reduction

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 8 de 63 · 26 min · [Ver en YouTube](https://www.youtube.com/watch?v=5Bx5UhrJbJI)

## Resumen

La clase de Christopher Potts, parte 5 de la serie sobre representaciones distribuidas de palabras, presenta tres métodos de reducción de dimensionalidad: Latent Semantic Analysis (LSA), autoencoders y GloVe. Muestra cómo se conectan con PMI y cierra con visualización de espacios semánticos usando t-SNE.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** reducción de dimensionalidad, Latent Semantic Analysis (LSA), Singular Value Decomposition (SVD), PMI (pointwise mutual information), autoencoders, GloVe, función de peso f (x_max y alpha), coocurrencia de orden superior, elección del hiperparámetro k, t-SNE

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=5Bx5UhrJbJI) | **Introducción a la reducción de dimensionalidad** | Se presentan los tres métodos a estudiar (LSA, autoencoders y GloVe) y la visualización como otro uso de la reducción de dimensionalidad. |
| [01:06](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=66s) | **LSA: intuición geométrica con proyecciones** | Se explica con puntos en dos dimensiones cómo proyectar sobre ejes de máxima variación revela similitudes abstractas entre elementos. |
| [03:44](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=224s) | **Descomposición en valores singulares y truncado** | Se describe la SVD como descomposición en tres matrices y cómo truncarla para obtener representaciones de menor dimensión. |
| [04:46](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=286s) | **Ejemplo gnarly y wicked: coocurrencia de orden superior** | Dos palabras positivas que nunca aparecen juntas terminan cerca en el espacio LSA gracias a sus vecinos compartidos. |
| [06:49](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=409s) | **Combinar PMI y LSA en un pipeline** | Aplicar PMI antes de LSA da una distribución de valores más sana y muestra el valor de encadenar reponderación con reducción. |
| [07:51](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=471s) | **Cómo elegir k: el escenario ideal y la realidad** | El caso con caída abrupta de valores singulares casi nunca se da, así que k suele elegirse empíricamente como hiperparámetro. |
| [08:55](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=535s) | **Otros métodos de descomposición y uso de LSA** | Se mencionan otras técnicas de descomposición disponibles en scikit-learn y se muestra cómo llamar a vsm.lsa con k igual a 100. |
| [09:26](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=566s) | **Autoencoders: arquitectura y objetivo de reconstrucción** | El modelo comprime la entrada por una capa oculta angosta, intenta reconstruirla y usa esa representación oculta como embedding. |
| [12:03](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=723s) | **Implementación y evaluación de autoencoders** | Se muestran implementaciones en NumPy y Torch, el método fit que devuelve la representación oculta y su desempeño dentro de un pipeline. |
| [13:05](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=785s) | **GloVe: presentación y recursos disponibles** | Se introduce GloVe (2014), la idea de que el producto punto aproxime el logaritmo de la probabilidad de coocurrencia, y los recursos de código y modelos preentrenados. |
| [14:38](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=878s) | **Objetivo de GloVe y su conexión con PMI** | Se muestra que el objetivo ideal de GloVe, escrito en espacio logarítmico, es equivalente al cálculo de PMI. |
| [16:43](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=1003s) | **Objetivo ponderado y función de peso de GloVe** | Se presenta la versión ponderada con sesgos y la función f con hiperparámetros x_max y alpha, y cómo afectan la escala de los conteos. |
| [18:45](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=1125s) | **Dinámica de aprendizaje: gnarly y wicked con awesome** | Se simula cómo, en pocas iteraciones, los vectores de gnarly y wicked se acercan a awesome y se alejan de terrible. |
| [21:20](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=1280s) | **Resultados de GloVe y efecto de x_max** | Se muestran los valores bien escalados de GloVe a dimensión 50, el porcentaje de valores aplanados según x_max y el método score. |
| [23:25](https://www.youtube.com/watch?v=5Bx5UhrJbJI&t=1405s) | **Visualización con t-SNE: lectura de clusters** | Se explica que t-SNE comprime espacios de alta dimensión a 2D, que los clusters locales son confiables pero la orientación global no, y se muestran ejemplos con Giga y Yelp, incluido el coloreado por léxico de sentimiento. |
