# Lecture 14.2 - Erdos Renyi Random Graphs

**CS224W — Machine Learning with Graphs** · Clase 42 de 60 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=VC43S6Thwg0)

## Resumen

La clase presenta el modelo de grafos aleatorios de Erdős-Rényi como modelo nulo de referencia, en sus variantes G(n,p) y G(n,m). Analiza matemáticamente sus propiedades (distribución de grado, clustering, componente gigante, expansión y diámetro) y las compara con la red MSN para mostrar en qué se parecen y en qué se diferencian de las redes reales.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** modelo nulo, Erdős-Rényi G(n,p), Erdős-Rényi G(n,m), distribución de grado binomial, coeficiente de clustering, grado promedio, transición de fase, componente conexa gigante, expansión de un grafo, diámetro logarítmico, red MSN, propiedades universales de redes reales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=VC43S6Thwg0) | **Modelos nulos y el modelo de Erdős-Rényi** | Se presentan los modelos generativos de grafos como puntos de referencia y se introduce el modelo de Erdős-Rényi como el más simple. |
| [00:38](https://www.youtube.com/watch?v=VC43S6Thwg0&t=38s) | **Variantes G(n,p) y G(n,m)** | Se definen las dos variantes del modelo, con aristas independientes con probabilidad p o con m aristas elegidas uniformemente, y sus diferencias en el número de aristas. |
| [01:40](https://www.youtube.com/watch?v=VC43S6Thwg0&t=100s) | **Naturaleza estocástica y propiedades a analizar** | Se explica que cada parámetro genera muchas realizaciones distintas y se enumeran las propiedades que interesa estudiar. |
| [03:16](https://www.youtube.com/watch?v=VC43S6Thwg0&t=196s) | **Distribución de grado binomial de G(n,p)** | Se deriva que la distribución de grado es binomial, con media p·(n-1), y se contrasta con la forma sesgada de la red MSN. |
| [04:52](https://www.youtube.com/watch?v=VC43S6Thwg0&t=292s) | **Coeficiente de clustering en grafos aleatorios** | Se calcula que el clustering esperado es aproximadamente el grado promedio dividido por n, y se compara con el valor de la red MSN. |
| [07:03](https://www.youtube.com/watch?v=VC43S6Thwg0&t=423s) | **Componentes conexas y transición de fase** | Se muestra que aparece una componente gigante cuando el grado promedio supera 1, con una transición de fase observada en una simulación. |
| [09:40](https://www.youtube.com/watch?v=VC43S6Thwg0&t=580s) | **Expansión: definición y robustez** | Se define la expansión como el mínimo de aristas que salen de un subconjunto dividido por su tamaño, y se interpreta como medida de robustez de la red. |
| [11:46](https://www.youtube.com/watch?v=VC43S6Thwg0&t=706s) | **Ejemplos de grafos con expansión alta y baja** | Se comparan un grafo con un puente como caso de expansión baja, un grafo totalmente conectado de expansión alta y redes con comunidades como caso intermedio. |
| [12:51](https://www.youtube.com/watch?v=VC43S6Thwg0&t=771s) | **Expansión y diámetro logarítmico** | Se relaciona la expansión con la longitud de caminos y se muestra que el diámetro de G(n,p) crece como log n. |
| [14:30](https://www.youtube.com/watch?v=VC43S6Thwg0&t=870s) | **Simulación del diámetro según tamaño del grafo** | Se muestra con simulaciones que la longitud promedio de camino crece muy lentamente al aumentar el número de nodos, con forma logarítmica. |
| [15:32](https://www.youtube.com/watch?v=VC43S6Thwg0&t=932s) | **Comparación de G(n,p) con la red MSN** | Se contrasta el modelo con la red MSN: coinciden en caminos cortos y componente gigante, pero no en distribución de grado ni en clustering. |
| [18:09](https://www.youtube.com/watch?v=VC43S6Thwg0&t=1089s) | **Conclusiones y uso de G(n,p) como referencia** | Se destaca que las redes reales tienen propiedades universales que G(n,p) no captura, por lo que el modelo sirve sobre todo como punto de comparación. |
