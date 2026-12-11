# Lecture 5.3 - Collective Classification

**CS224W — Machine Learning with Graphs** · Clase 16 de 60 · 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=kh3I_UTtUOo)

## Resumen

La clase presenta loopy belief propagation, el tercer método de collective classification, que predice etiquetas de nodos mediante el intercambio iterativo de mensajes entre vecinos. Explica el algoritmo primero en grafos lineales y árboles, donde converge de forma exacta, y luego en grafos con ciclos, donde pierde garantías pero funciona bien como heurística. Cierra con una comparación de los tres métodos vistos: relational classification, iterative classification y belief propagation.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** collective classification, message passing, loopy belief propagation, programación dinámica, homofilia, matriz de potenciales label-label, prior belief, mensajes entre nodos, convergencia, ciclos en el grafo, amplificación de creencias, relational classification, iterative classification

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kh3I_UTtUOo) | **Introducción a belief propagation y message passing** | Se presenta belief propagation como el tercer método de collective classification y se plantea la idea central de pasar información entre vecinos. |
| [00:35](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=35s) | **Intuición de creencias que viajan por las aristas** | Cada nodo recibe mensajes de sus vecinos, actualiza su propia creencia y la reenvía para que el consenso emerja en iteraciones sucesivas. |
| [01:39](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=99s) | **Belief propagation como consultas probabilísticas en grafos** | Se define belief propagation como un enfoque de programación dinámica para calcular la probabilidad de que un nodo pertenezca a cada clase. |
| [03:14](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=194s) | **Ejemplo de juguete: contar nodos en un grafo lineal** | Cada nodo suma uno al mensaje recibido y lo pasa hacia adelante, de modo que el último nodo obtiene el total de nodos del camino. |
| [07:05](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=425s) | **Message passing de las hojas hacia la raíz en árboles** | En un árbol los mensajes se propagan desde las hojas hasta la raíz, sumando los valores de los hijos y agregando uno en cada nodo. |
| [09:11](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=551s) | **Cálculo local de mensajes en loopy belief propagation** | El mensaje de un nodo i a un nodo j depende de los mensajes que i recibe de sus vecinos distintos de j. |
| [10:12](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=612s) | **Matriz de potenciales label-label y homofilia** | La matriz captura cómo la etiqueta de un nodo influye en la de su vecino, pudiendo modelar tanto homofilia como conexiones entre clases opuestas. |
| [11:15](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=675s) | **Prior belief y ecuación de actualización de mensajes** | Se define el prior belief de cada nodo y la fórmula que suma sobre las etiquetas y los vecinos para calcular cada mensaje, con inicialización en 1. |
| [13:53](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=833s) | **Convergencia y creencia final de cada nodo** | Tras iterar hasta converger, la creencia final de un nodo es el producto de su prior por los mensajes entrantes de sus vecinos. |
| [15:24](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=924s) | **Aplicación a grafos con ciclos y falta de orden** | En grafos con ciclos no existe un orden fijo de nodos, así que los mensajes se propagan en orden arbitrario hasta converger o alcanzar un número fijo de iteraciones. |
| [16:25](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=985s) | **Dependencia de mensajes y problemas de convergencia en ciclos** | Los mensajes dejan de ser independientes porque un mismo nodo influye por varios caminos, lo que puede impedir la convergencia y reforzar creencias iniciales erróneas. |
| [19:05](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=1145s) | **Ejemplo numérico de amplificación de creencias en un ciclo** | Con dos estados, verdadero y falso, los mensajes que dan vueltas por un ciclo se acumulan y refuerzan artificialmente la creencia de que la variable es verdadera. |
| [20:41](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=1241s) | **Por qué loopy BP funciona bien en la práctica** | Las redes reales se parecen a árboles y tienen pocos ciclos, o ciclos largos o con correlaciones débiles, así que el problema no suele ser grave. |
| [21:13](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=1273s) | **Ventajas de belief propagation: generalidad y paralelización** | El método es fácil de implementar y paralelizar, admite cualquier modelo de grafo y potenciales, y puede aprender patrones donde las etiquetas cambian entre vecinos. |
| [22:19](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=1339s) | **Limitaciones: convergencia y estimación de potenciales** | Como la convergencia no está garantizada no se sabe cuándo parar, por lo que conviene correr pocos pasos, y la matriz de potenciales requiere datos para estimarse. |
| [22:53](https://www.youtube.com/watch?v=kh3I_UTtUOo&t=1373s) | **Resumen de los tres métodos de collective classification** | Se comparan relational classification, iterative classification y loopy belief propagation, destacando qué información de la red usa cada uno y cuándo el proceso es exacto. |
