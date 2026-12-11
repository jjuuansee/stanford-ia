# Lecture 5.2 - Relational and Iterative Classification

**CS224W — Machine Learning with Graphs** · Clase 15 de 60 · 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=QUO-HQ44EDc)

## Resumen

La clase explica dos enfoques de clasificación colectiva sobre grafos: la clasificación relacional, que propaga probabilidades de etiquetas solo con la estructura de la red, y la clasificación iterativa, que combina atributos de los nodos con las etiquetas de sus vecinos. Ilustra ambos con ejemplos numéricos y con un caso de clasificación de páginas web enlazadas.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Clasificación colectiva, Clasificación relacional probabilística, Supuesto de homofilia, Promedio ponderado de probabilidades de vecinos, Clasificación iterativa, Clasificadores Phi1 y Phi2, Vector resumen de etiquetas z, Grafos dirigidos (in y out), Convergencia y número máximo de iteraciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=QUO-HQ44EDc) | **Plan de la clase sobre clasificación relacional** | Se presentan los tres temas que se verán: clasificación relacional, clasificación iterativa y belief propagation. |
| [00:36](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=36s) | **Clasificación relacional probabilística: idea y fórmula** | Se define la probabilidad de clase de un nodo como el promedio ponderado de las probabilidades de sus vecinos, fijando las etiquetas conocidas. |
| [02:44](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=164s) | **Supuesto de homofilia y límites del método** | Se explica que nodos conectados comparten etiqueta, que la convergencia no está garantizada y que el método no usa atributos de los nodos. |
| [03:49](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=229s) | **Ejemplo numérico de propagación de etiquetas** | Se recorre paso a paso la actualización de probabilidades de los nodos no etiquetados en varias iteraciones hasta que convergen. |
| [09:38](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=578s) | **Motivación para incorporar atributos de nodos** | Se resume que el enfoque relacional solo usa estructura y etiquetas, y se plantea la necesidad de usar también las features de los nodos. |
| [10:43](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=643s) | **Idea de la clasificación iterativa con Phi1 y Phi2** | Se describe entrenar un clasificador base sobre atributos (Phi1) y otro que recibe atributos y el resumen de vecinos (Phi2). |
| [12:19](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=739s) | **Construcción del vector resumen de etiquetas z** | Se explica cómo representar las etiquetas de los vecinos con histogramas o fracciones que resumen su distribución alrededor de un nodo. |
| [14:26](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=866s) | **Algoritmo en dos fases y criterio de convergencia** | Se detalla la fase de entrenamiento y aplicación de Phi1 y Phi2, y la iteración hasta que las etiquetas se estabilizan o se alcanza un máximo de iteraciones. |
| [17:03](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=1023s) | **Ejemplo de clasificación de páginas web** | Se presenta un grafo dirigido de páginas enlazadas, donde cada nodo tiene features de palabras y el objetivo es predecir su tópico. |
| [18:42](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=1122s) | **Clasificador base Phi1 sobre atributos de páginas** | Se muestra cómo Phi1 predice el tópico de cada página usando solo sus palabras, y dónde se equivoca. |
| [20:50](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=1250s) | **Vector z para grafos dirigidos (incoming y outgoing)** | Se define un vector de cuatro dimensiones que cuenta, para entrantes y salientes, si hay vecinos de cada clase, y se ejemplifica en los nodos. |
| [24:04](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=1444s) | **Entrenamiento y aplicación de Phi2 sobre el grafo** | Se entrena Phi2 con features y z en el conjunto etiquetado, y luego se usa para reactualizar predicciones en los nodos no etiquetados. |
| [26:11](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=1571s) | **Iteración de Phi2 hasta converger** | Se explica que al cambiar una predicción cambian los z de los vecinos, por lo que hay que reaplicar Phi2 hasta que no cambien etiquetas. |
| [27:15](https://www.youtube.com/watch?v=QUO-HQ44EDc&t=1635s) | **Resumen comparativo de ambos enfoques** | Se repasa que la clasificación relacional usa solo estructura y etiquetas, mientras que la iterativa suma atributos mediante dos clasificadores. |
