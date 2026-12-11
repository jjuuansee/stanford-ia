# Lecture 2.2 - Traditional Feature-based Methods: Link

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 5 de 47 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=4dVwlE9jYxY)

## Resumen

La clase presenta cómo predecir links nuevos en un grafo usando features de pares de nodos, con dos formulaciones posibles: links faltantes al azar o predicción a lo largo del tiempo. Recorre tres familias de features (distancia, overlap local y overlap global) y explica el índice Katz, que cuenta caminos de todas las longitudes usando potencias de la matriz de adyacencia.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** link prediction, features de pares de nodos, links faltantes al azar vs. predicción temporal, distancia más corta, common neighbors, Jaccard coefficient, Adamic-Adar index, overlap local vs. global, Katz index, matriz de adyacencia y potencias de A, factor de descuento β, forma cerrada con serie geométrica

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4dVwlE9jYxY) | **Planteo del link prediction y por qué no concatenar features** | Se define la tarea de predecir links nuevos rankeando los pares de nodos no conectados, y se explica por qué concatenar las features de los dos nodos pierde información sobre su relación. |
| [01:07](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=67s) | **Dos formulaciones: links al azar y predicción temporal** | Se comparan la formulación de links faltantes al azar, útil en redes estáticas, con la de predecir links futuros a partir de un grafo que evoluciona en el tiempo. |
| [02:42](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=162s) | **Evaluación temporal y el caso de redes biológicas** | Se explica cómo evaluar comparando el ranking de links predichos con los que realmente aparecen después, y se discuten los sesgos de los experimentos en redes de proteínas. |
| [03:42](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=222s) | **Score por par de nodos y ranking de candidatos** | Para cada par x, y se calcula un score, por ejemplo la cantidad de vecinos comunes, se ordenan los pares de mayor a menor score y se predicen los top k como links futuros. |
| [04:47](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=287s) | **Las tres familias de features para pares** | Se presenta el plan de la clase: features basadas en distancia, overlap de vecinos local y overlap de vecinos global. |
| [05:19](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=319s) | **Distancia más corta y sus limitaciones** | Se usa la longitud del camino más corto entre dos nodos como feature, y se muestra que no capta la fuerza de la conexión ni la cantidad de caminos. |
| [05:49](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=349s) | **Overlap local: vecinos comunes y Jaccard** | Se define el overlap local como la cantidad de vecinos compartidos, y se normaliza con el coeficiente de Jaccard dividiendo la intersección por la unión. |
| [06:53](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=413s) | **Adamic-Adar: ponderar vecinos por grado** | Se suma sobre los vecinos comunes el inverso del logaritmo de su grado, de modo que los vecinos muy conectados aportan menos al score. |
| [07:59](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=479s) | **Límite del overlap local a más de dos saltos** | Se muestra que las métricas locales dan cero cuando los nodos no tienen vecinos en común, aunque puedan conectarse en el futuro, y eso motiva las métricas globales. |
| [08:33](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=513s) | **Motivación del índice Katz** | Se introduce el índice Katz como métrica global que cuenta todos los caminos entre dos nodos, de todas las longitudes. |
| [09:07](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=547s) | **Potencias de la matriz de adyacencia cuentan caminos** | Se explica que A elevada a la k da en la posición uv la cantidad de caminos de longitud k entre u y v, empezando por la matriz de adyacencia misma para k igual a 1. |
| [10:42](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=642s) | **Caminos de longitud 2 como producto de matrices** | Se descompone un camino de longitud 2 en un paso al vecino y otro desde el vecino, lo que equivale a la suma sobre i de A_ui por A_iv, es decir, la entrada de A al cuadrado. |
| [12:47](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=767s) | **Demostración visual y generalización a longitud k** | Con un dibujo se verifica que A al cuadrado cuenta los caminos de longitud 2, y por inducción se extiende a potencias mayores. |
| [13:51](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=831s) | **Índice Katz como suma ponderada por β^l** | El índice Katz suma para l de 1 a infinito los caminos de longitud l multiplicados por β^l, un factor de descuento que da menos peso a los caminos largos. |
| [14:56](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=896s) | **Forma cerrada del Katz con serie geométrica matricial** | La suma infinita se resuelve como una serie geométrica de matrices, con la fórmula S igual a (I menos β A) a la menos uno, menos I, cuyas entradas dan los scores Katz. |
| [15:58](https://www.youtube.com/watch?v=4dVwlE9jYxY&t=958s) | **Resumen de features para link prediction** | Se repasan las tres familias: la distancia no captura overlap, las métricas locales dan cero a más de dos saltos, y el Katz usa la estructura global con descuento exponencial. |
