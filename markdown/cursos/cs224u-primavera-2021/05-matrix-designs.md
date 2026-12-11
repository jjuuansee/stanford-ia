# Matrix Designs

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 5 de 63 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=ladnEW0ntEM)

## Resumen

El video, parte 2 de una serie sobre representaciones distribucionales de palabras en Stanford CS224U, explica distintos diseños de matrices de co-ocurrencia, como palabra por palabra, palabra por documento o palabra por contexto del discurso. Luego analiza cómo la definición de co-ocurrencia (tamaño de la ventana y esquema de escalado) cambia la información semántica o sintáctica que capturan los vectores. Cierra presentando las matrices de ejemplo que el curso provee en los notebooks.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** matriz palabra por palabra, matriz palabra por documento, co-ocurrencia, ventana de co-ocurrencia, escalado flat vs 1 sobre n, sparsity vs densidad, dimensionalidad fija, representaciones vectoriales, feature functions, contexto del discurso (Switchboard), información semántica vs sintáctica, corpus Yelp y Gigaword

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ladnEW0ntEM) | **Matriz palabra por palabra y sus propiedades** | Se presenta la matriz de co-ocurrencias palabra por palabra, que es densa y mantiene dimensionalidad fija al agregar más datos. |
| [01:36](https://www.youtube.com/watch?v=ladnEW0ntEM&t=96s) | **Matriz palabra por documento** | Se describe el diseño palabra por documento, muy usado en information retrieval, que es disperso y crece en columnas con cada documento nuevo. |
| [02:08](https://www.youtube.com/watch?v=ladnEW0ntEM&t=128s) | **Matriz palabra por contexto del discurso** | Se muestra una matriz construida a partir del corpus Switchboard Dialog Act, donde las columnas son etiquetas de actos de diálogo y se observan patrones como 'absolutely' frente a 'actually'. |
| [03:12](https://www.youtube.com/watch?v=ladnEW0ntEM&t=192s) | **Otros diseños de matriz posibles** | Se proponen variantes como adjetivo por sustantivo modificado, palabra por consulta de búsqueda, palabra por persona y matrices de más de dos dimensiones. |
| [04:46](https://www.youtube.com/watch?v=ladnEW0ntEM&t=286s) | **Vectores en ML, feature functions y ciencias** | Se argumenta que representar objetos como vectores es común en ML y en ciencias experimentales, y se compara con las feature functions de NLP clásico. |
| [06:55](https://www.youtube.com/watch?v=ladnEW0ntEM&t=415s) | **Qué cuenta como co-ocurrencia: ventana y escalado** | Se explica que hay que definir el tamaño de la ventana alrededor de la palabra foco y si el peso de cada co-ocurrencia es plano o decrece con la distancia (1 sobre n). |
| [08:28](https://www.youtube.com/watch?v=ladnEW0ntEM&t=508s) | **Efectos de ventana y escalado en la representación** | Ventanas grandes y planas capturan información semántica o temática, mientras que ventanas pequeñas y escaladas capturan más información sintáctica o colocacional. |
| [08:59](https://www.youtube.com/watch?v=ladnEW0ntEM&t=539s) | **Fronteras de texto en la ventana** | Se discute si las fronteras de oración, párrafo o documento actúan como límites duros o si la ventana puede cruzarlas, con consecuencias para tareas posteriores. |
| [09:30](https://www.youtube.com/watch?v=ladnEW0ntEM&t=570s) | **Matrices de ejemplo del curso: Yelp y Gigaword** | Se presentan cuatro matrices palabra por palabra provistas en los notebooks, dos de reseñas de Yelp y dos de noticias de Gigaword, con ventana 5 con escalado 1 sobre n y ventana 20 plana. |
