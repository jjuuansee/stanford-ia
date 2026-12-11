# Retrofitting

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 9 de 63 · 5 min · [Ver en YouTube](https://www.youtube.com/watch?v=2dVdZ4GPQIk)

## Resumen

La clase presenta retrofitting, un método que combina embeddings de palabras obtenidos de forma distribucional con grafos de conocimiento como WordNet. El modelo ajusta los vectores con dos fuerzas opuestas: mantenerse fiel a los vectores originales y parecerse a los vecinos en el grafo. Se muestran ejemplos con el código del curso, sus limitaciones y extensiones como functional retrofitting.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Grafos y GNNs](../../temas/grafos-y-gnns.md)

**Conceptos:** retrofitting, representaciones distribucionales, grafos de conocimiento, WordNet, embeddings de palabras, GloVe, fidelidad al espacio original, hiperparámetros alpha y beta, solución degenerada, sinonimia vs. antonimia, functional retrofitting, graph embedding

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=2dVdZ4GPQIk) | **Bienvenida y motivación del retrofitting** | Se presenta la parte 6 de la serie sobre representaciones distribuidas y se plantea la tensión entre embeddings distribucionales y grafos de conocimiento. |
| [00:34](https://www.youtube.com/watch?v=2dVdZ4GPQIk&t=34s) | **Combinar grafos de conocimiento con embeddings** | Se explica que la pregunta es si se pueden combinar lo mejor de ambos mundos y se introduce el paper de Faruqui et al. 2015 como respuesta. |
| [01:07](https://www.youtube.com/watch?v=2dVdZ4GPQIk&t=67s) | **Modelo de retrofitting: dos fuerzas opuestas** | Se describe la función objetivo con un término de fidelidad a los vectores originales y otro que empuja cada vector hacia sus vecinos en el grafo. |
| [02:09](https://www.youtube.com/watch?v=2dVdZ4GPQIk&t=129s) | **Efecto de alpha y beta en el ajuste** | Se analiza qué pasa al variar alpha y beta, y cómo los nodos conectados se acercan en el espacio resultante. |
| [02:41](https://www.youtube.com/watch?v=2dVdZ4GPQIk&t=161s) | **Ejemplos ilustrativos con el código del curso** | Se muestran casos simples con grafos pequeños, como un nodo conectado a dos vecinos y un triángulo completo, y cómo se encogen o equilibran los vectores. |
| [03:43](https://www.youtube.com/watch?v=2dVdZ4GPQIk&t=223s) | **Solución degenerada y limitación de las aristas** | Se muestra que con alpha en 0 todos los vectores colapsan a un punto y se critica que el modelo asuma que toda arista implica similitud, lo que no sirve para antonimia. |
| [04:15](https://www.youtube.com/watch?v=2dVdZ4GPQIk&t=255s) | **Extensiones: functional retrofitting y graph embedding** | Se presenta functional retrofitting, que aprende distintos modos de retrofitting según la semántica de cada arista, y se conecta con la literatura de graph embedding. |
| [04:46](https://www.youtube.com/watch?v=2dVdZ4GPQIk&t=286s) | **Cierre: código y notebook para aplicar a WordNet** | Se mencionan snippets de código y el notebook bsm_03_retrofitting, recomendado para aplicar el método a WordNet en la primera tarea y el bake off. |
