# Lecture 5.1 - Message passing and Node Classification

**CS224W — Machine Learning with Graphs** · Clase 14 de 60 · 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=6g9vtxUmfwM)

## Resumen

La clase presenta la clasificación de nodos semi-supervisada, donde algunos nodos de un grafo tienen etiqueta y otros no, y el objetivo es inferir las etiquetas faltantes. Explica por qué las correlaciones de la red (homofilia e influencia social) justifican propagar información por las aristas, y introduce la clasificación colectiva como puerta de entrada a las GNNs.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** clasificación de nodos semi-supervisada, message passing, clasificación colectiva, homofilia, influencia social, guilt by association, supuesto de Markov de primer orden, clasificador local, clasificador relacional, inferencia colectiva iterativa, belief propagation, matriz de adyacencia

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6g9vtxUmfwM) | **Planteo del problema de clasificación de nodos** | Se presenta la tarea de asignar etiquetas a nodos de una red parcialmente etiquetada, con el ejemplo de cuentas fraudulentas y confiables. |
| [02:13](https://www.youtube.com/watch?v=6g9vtxUmfwM&t=133s) | **Clasificación colectiva y correlaciones en redes** | Se plantea que los nodos cercanos tienden a compartir etiqueta y que cada nodo puede actualizar su creencia según los vecinos, en analogía con PageRank. |
| [03:51](https://www.youtube.com/watch?v=6g9vtxUmfwM&t=231s) | **Homofilia e influencia social** | Se explican los dos mecanismos que generan correlación en redes sociales: la homofilia (similares se conectan) y la influencia (las conexiones cambian las características), con ejemplos de una red de secundaria. |
| [07:33](https://www.youtube.com/watch?v=6g9vtxUmfwM&t=453s) | **Guilt by association y ejemplo de páginas maliciosas** | Se introduce el principio de guilt by association, ilustrado con páginas web maliciosas que se enlazan entre sí para mejorar su ranking. |
| [09:38](https://www.youtube.com/watch?v=6g9vtxUmfwM&t=578s) | **Formulación con features, vecinos y matriz A** | Se define que la etiqueta de un nodo depende de sus features y de las etiquetas de sus vecinos, y se formaliza el problema con la matriz de adyacencia A y el vector Y. |
| [11:46](https://www.youtube.com/watch?v=6g9vtxUmfwM&t=706s) | **Ejemplos de predicción con dependencias relacionales** | Se muestran aplicaciones como clasificación de documentos, link prediction, OCR y part-of-speech tagging, donde la etiqueta de un objeto depende de sus vecinos. |
| [12:50](https://www.youtube.com/watch?v=6g9vtxUmfwM&t=770s) | **Modelo probabilístico y supuesto de Markov** | Se establece que la etiqueta de un nodo depende solo de sus vecinos directos (Markov de primer orden) y que la clasificación se hace de forma conjunta e iterativa hasta converger. |
| [14:26](https://www.youtube.com/watch?v=6g9vtxUmfwM&t=866s) | **Los tres componentes: local, relacional e inferencia colectiva** | Se describen el clasificador local para la etiqueta inicial, el clasificador relacional que usa la información de la red y la inferencia colectiva que propaga creencias hasta estabilizar las predicciones. |
| [17:03](https://www.youtube.com/watch?v=6g9vtxUmfwM&t=1023s) | **Problema formal y hoja de ruta de las técnicas** | Se resume el objetivo de estimar la probabilidad de cada nodo no etiquetado y se anticipan las tres técnicas a ver: relational classification, iterative classification y belief propagation. |
