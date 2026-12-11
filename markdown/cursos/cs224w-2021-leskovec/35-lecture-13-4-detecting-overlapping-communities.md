# Lecture 13.4 - Detecting Overlapping Communities

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 35 de 47 · 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=SHcVHrsgj8w)

## Resumen

La clase presenta BigCLAM, un método para detectar comunidades que se superponen en redes, con ejemplos de redes sociales y de interacciones entre proteínas. Define el Affiliation Graph Model, un modelo generativo que asigna membresías de nodos a comunidades y genera las aristas, y luego ajusta ese modelo al grafo real maximizando el log-likelihood por gradiente, con un truco para acelerar el cálculo.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** BigCLAM, comunidades superpuestas, Affiliation Graph Model (AGM), membresías de nodos a comunidades, matriz de adyacencia, maximum likelihood estimation, log-likelihood, probabilidad de arista 1 - exp(-F_u·F_v), gradient descent, aproximación de la suma sobre no-vecinos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SHcVHrsgj8w) | **Motivación: comunidades que se solapan en redes** | Se muestra la red de Facebook de un estudiante y la protein-protein interaction network para ilustrar que las personas pertenecen a varios grupos sociales a la vez. |
| [03:17](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=197s) | **Comunidades superpuestas vistas en la matriz de adyacencia** | Se compara la estructura de clusters densos con pocas conexiones entre sí frente al caso con solapamiento, donde la zona de intersección tiene más conexiones. |
| [04:49](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=289s) | **Plan: modelo generativo y log-likelihood** | Se plantean dos pasos: definir un modelo generativo basado en afiliaciones de nodos a comunidades y luego optimizar la log-likelihood de que el modelo genere el grafo. |
| [05:20](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=320s) | **Affiliation Graph Model: nodos conectados a comunidades** | Se define el modelo como un grafo bipartito entre nodos y comunidades, donde un nodo se conecta a una comunidad si pertenece a ella, y algunos nodos pertenecen a varias. |
| [06:23](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=383s) | **Generación de aristas con parámetros por comunidad** | Cada comunidad tiene un parámetro P_C y cada par de nodos que comparte comunidad tira una moneda, de modo que basta que una salga bien para crear la arista. |
| [08:25](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=505s) | **Probabilidad de arista y flexibilidad del modelo** | Se deriva la fórmula de probabilidad de que al menos una moneda salga bien y se muestra que el modelo puede expresar clusters, overlaps y estructuras jerárquicas. |
| [09:57](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=597s) | **De generar un grafo a ajustar el modelo** | Se plantea el problema inverso: dado el grafo real, encontrar los parámetros F que hacen más probable que el modelo lo haya generado, usando maximum likelihood estimation. |
| [11:33](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=693s) | **Likelihood de un grafo bajo un modelo** | La likelihood es el producto de las probabilidades de las aristas existentes y de 1 menos la probabilidad de las no existentes, y se busca maximizarla. |
| [14:14](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=854s) | **Membresías con fuerza y parametrización de la probabilidad** | Se extiende el modelo para que cada membresía tenga una fuerza no negativa, y la probabilidad de enlace se expresa a partir del producto de las fuerzas de dos nodos en una misma comunidad. |
| [16:18](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=978s) | **Probabilidad de enlace como producto escalar** | Combinando todas las comunidades en común, la probabilidad de arista queda como 1 - exp(-F_u·F_v), es decir, un producto escalar entre los vectores de membresía de los nodos. |
| [18:32](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=1112s) | **Log-likelihood por estabilidad numérica** | Se aplica logaritmo a la likelihood porque el producto de probabilidades pequeñas causa problemas numéricos, y como el log es monótono el máximo no cambia. |
| [19:38](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=1178s) | **Optimización: gradient descent sobre las membresías** | Se inicializan membresías aleatorias y se actualiza la de cada nodo fijando las demás, siguiendo el gradiente de la log-likelihood hasta converger. |
| [20:43](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=1243s) | **Gradiente y el costo de la suma sobre no-vecinos** | El gradiente tiene una parte sobre vecinos, barata, y otra sobre todos los no-vecinos, que es costosa porque casi todos los nodos son no-vecinos en redes ralas. |
| [21:48](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=1308s) | **Truco para acelerar la suma sobre no-vecinos** | La suma sobre no-vecinos se reescribe como la suma sobre todos los nodos menos los vecinos, lo que permite cachear el término global y actualizar solo los vecinos. |
| [22:20](https://www.youtube.com/watch?v=SHcVHrsgj8w&t=1340s) | **Resumen: detección de comunidades por ajuste de modelo** | Se recapitula que BigCLAM detecta comunidades ajustando un modelo generativo de afiliaciones mediante log-likelihood y gradient descent sobre el grafo. |
