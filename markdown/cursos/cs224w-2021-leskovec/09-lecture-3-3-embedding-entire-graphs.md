# Lecture 3.3 - Embedding Entire Graphs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 9 de 47 · 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=eliMLfJeu7A)

## Resumen

La clase presenta cómo obtener embeddings de grafos completos o de subconjuntos de nodos, en lugar de nodos individuales. Se comparan tres enfoques: promediar embeddings de nodos, usar un nodo virtual y usar anonymous walks, que representan cada grafo por la frecuencia de sus caminos aleatorios anónimos. Al final se repasan los usos de los embeddings de nodos (clustering, clasificación y link prediction).

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** embeddings de grafos completos, promediar o sumar embeddings de nodos, nodo virtual, anonymous walks, distribución de frecuencias sobre walks, cota de muestreo con epsilon y delta, embedding de walks con objetivo tipo DeepWalk, clasificación de grafos, DeepWalk y node2vec, clustering de nodos, link prediction y operadores sobre embeddings, encoder-decoder

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=eliMLfJeu7A) | **Objetivo: embeddings de grafos completos** | Se plantea que el objetivo ahora es embeber un subgrafo o un grafo entero, con aplicaciones como clasificar moléculas o detectar anomalías. |
| [01:07](https://www.youtube.com/watch?v=eliMLfJeu7A&t=67s) | **Primera idea: sumar o promediar embeddings de nodos** | Se calcula el embedding de cada nodo con DeepWalk o node2vec y el del grafo es la suma o el promedio, un método simple que funcionó bien en clasificación de moléculas. |
| [01:37](https://www.youtube.com/watch?v=eliMLfJeu7A&t=97s) | **Segunda idea: nodo virtual que representa al grafo** | Se agrega un nodo virtual conectado a los nodos del subgrafo o a todos los del grafo, y su embedding, obtenido con una técnica de node embedding, se toma como embedding del grafo. |
| [02:39](https://www.youtube.com/watch?v=eliMLfJeu7A&t=159s) | **Anonymous walks: definición y ejemplos** | Cada walk se representa por los índices de la primera vez que se visitó cada nodo, de modo que la representación no depende de la identidad de los nodos. |
| [05:16](https://www.youtube.com/watch?v=eliMLfJeu7A&t=316s) | **Crecimiento del número de walks y su longitud** | Se muestra que la cantidad de anonymous walks crece exponencialmente con la longitud (cinco de longitud 3, quince de longitud 4 y unos cuatro millones de longitud 12). |
| [06:50](https://www.youtube.com/watch?v=eliMLfJeu7A&t=410s) | **Grafo como distribución sobre anonymous walks** | El grafo se representa con un vector cuyas coordenadas son la fracción de veces que aparece cada anonymous walk, y la dimensionalidad depende de la longitud elegida. |
| [08:26](https://www.youtube.com/watch?v=eliMLfJeu7A&t=506s) | **Cuántos random walks muestrear: cota epsilon-delta** | Una fórmula con los parámetros epsilon y delta indica cuántos walks hay que muestrear para estimar las probabilidades con el error deseado; por ejemplo, unos 120.000 para walks de longitud 7 con epsilon 0.1 y delta 0.01. |
| [08:58](https://www.youtube.com/watch?v=eliMLfJeu7A&t=538s) | **Aprender embeddings de los anonymous walks** | En lugar de usar frecuencias, se aprende un embedding por cada walk y otro para el grafo, optimizando una función objetivo similar a la de DeepWalk para predecir los walks que co-ocurren en una ventana. |
| [12:07](https://www.youtube.com/watch?v=eliMLfJeu7A&t=727s) | **Usar el embedding del grafo para clasificación** | El embedding Z_G aprendido sirve como descriptor del grafo y se puede usar con un producto punto o con una red neuronal para predecir su etiqueta. |
| [13:12](https://www.youtube.com/watch?v=eliMLfJeu7A&t=792s) | **Resumen de los tres enfoques para grafos** | Se repasan la agregación de embeddings de nodos, los anonymous walks como fracciones y los walks embebidos, y se anticipa que la Lección 8 verá un enfoque jerárquico con GNNs. |
| [14:17](https://www.youtube.com/watch?v=eliMLfJeu7A&t=857s) | **Usos de los embeddings de nodos: clustering, clasificación y link prediction** | Se explica que los embeddings de nodos sirven para agrupar nodos con clustering, predecir la etiqueta de un nodo y predecir enlaces entre pares de nodos. |
| [15:19](https://www.youtube.com/watch?v=eliMLfJeu7A&t=919s) | **Combinar embeddings de nodos para predecir enlaces** | Se comparan operadores como concatenar, producto por coordenada, suma, promedio o distancia L2, y se aclara que la concatenación es la opción adecuada para grafos dirigidos. |
| [16:21](https://www.youtube.com/watch?v=eliMLfJeu7A&t=981s) | **Cierre: representation learning sin feature engineering** | Se resumen el marco encoder-decoder, DeepWalk y node2vec, la agregación de embeddings y los anonymous walks como ideas centrales de la clase. |
