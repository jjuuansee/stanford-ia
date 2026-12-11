# Lecture 15.3 - Scaling Up & Evaluating Graph Gen

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 39 de 47 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=kDu5YY9d1TM)

## Resumen

La clase explica cómo hacer más escalable GraphRNN, un modelo generativo de grafos, usando un orden de nodos por búsqueda en anchura (BFS) que reduce las dependencias de largo alcance al generar aristas. Después muestra cómo evaluar la calidad de los grafos generados con estadísticas de grafos, earth mover distance y maximum mean discrepancy, porque comparar grafos directamente es intratable.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** GraphRNN, Orden de nodos BFS, Matriz de adyacencia, Dependencias de largo alcance, Generación autorregresiva de aristas, Isomorfismo de grafos, Distribución de grados, Coeficiente de clustering, Earth mover distance, Maximum mean discrepancy, Modelos de grafos clásicos (Kronecker, Barabási-Albert, MMSB)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kDu5YY9d1TM) | **Escalar GraphRNN y el problema de las aristas** | Se plantea que en un grafo cualquier nodo puede conectarse con cualquier nodo previo, lo que obliga al modelo a recordar demasiado al generar aristas. |
| [02:08](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=128s) | **Orden de nodos BFS como solución** | Se propone numerar los nodos con un recorrido en anchura para que el modelo aprenda con dependencias más simples. |
| [03:13](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=193s) | **Por qué el orden BFS reduce la memoria** | Con ese orden, un nodo nuevo nunca se conecta con nodos viejos ya cerrados, así que el modelo solo necesita memoria de unos pocos pasos. |
| [04:46](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=286s) | **Generar solo una banda de la matriz** | Como los grafos reales son dispersos, el modelo solo debe generar una franja pequeña de la matriz de adyacencia en lugar de toda la triangular superior. |
| [06:19](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=379s) | **Evaluar generación de grafos: visual vs estadística** | Se explica que la inspección visual sirve de intuición, pero hace falta una medida estadística de similitud entre grafos. |
| [07:28](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=448s) | **GraphRNN frente a modelos clásicos generativos** | Se muestran ejemplos donde GraphRNN genera grillas y estructuras de comunidades que los modelos Kronecker, Barabási-Albert y MMSB no logran reproducir. |
| [08:31](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=511s) | **Generalidad: aprender la estructura sin etiquetas** | GraphRNN aprende por sí solo el tipo de estructura de los grafos de entrenamiento sin que se le indique si son grillas o comunidades. |
| [09:05](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=545s) | **Por qué no comparar grafos por alineación directa** | Alinear dos grafos es costoso y el problema de isomorfismo es difícil, así que se opta por comparar estadísticas de los grafos. |
| [10:08](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=608s) | **Estadísticas de grafos y enfoque en dos pasos** | Cada grafo se describe con distribuciones como grados, clustering u orbit counts, y luego se comparan los conjuntos de grafos reales y generados. |
| [11:41](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=701s) | **Earth mover distance para comparar distribuciones** | Se define la earth mover distance como el mínimo esfuerzo para transformar una distribución en otra, calculable con un problema de programación lineal. |
| [13:19](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=799s) | **Maximum mean discrepancy para agregar similitudes** | La maximum mean discrepancy agrega las distancias entre estadísticas usando embeddings medios de las distribuciones y un kernel L2. |
| [14:22](https://www.youtube.com/watch?v=kDu5YY9d1TM&t=862s) | **Pipeline completo de evaluación de grafos** | Se resume el proceso: calcular estadísticas por grafo, medir diferencias con earth mover distance y agregarlas con maximum mean discrepancy para evaluar train y test. |
