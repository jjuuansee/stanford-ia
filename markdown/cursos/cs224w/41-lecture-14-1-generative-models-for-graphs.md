# Lecture 14.1 - Generative Models for Graphs

**CS224W — Machine Learning with Graphs** · Clase 41 de 60 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=OhjXpYIo9h4)

## Resumen

La clase introduce los modelos generativos de grafos, que buscan producir redes sintéticas realistas (sociales, económicas, de comunicación) para entender cómo se forman y para tener un punto de referencia con el que comparar datos reales. Antes de presentar los modelos tradicionales, el profesor define cuatro propiedades para caracterizar un grafo y las mide sobre una red real de mensajería con 180 millones de usuarios.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** generación de grafos sintéticos, degree distribution, clustering coefficient, componente conexa gigante, diámetro y average shortest path length, ley de potencia (power law) o cola pesada, small world phenomenon, null model como punto de referencia, triadic closure, BFS para medir alcance

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=OhjXpYIo9h4) | **Motivación de la generación de grafos** | Se plantea el problema de generar grafos sintéticos realistas y se explica para qué sirven: entender procesos de formación, predecir evolución, hacer datasets y detectar anomalías. |
| [02:41](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=161s) | **Hoja de ruta y propiedades a medir** | Se presenta el plan de la clase, la diferencia con los enfoques de machine learning puro y las cuatro propiedades que se usarán para caracterizar grafos. |
| [04:46](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=286s) | **Degree distribution** | Se define la distribución de grados como la fracción de nodos con cada grado, es decir, un histograma normalizado. |
| [05:51](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=351s) | **Clustering coefficient** | Se define el coeficiente de clustering de un nodo como la proporción de pares de vecinos conectados entre sí, y se explica su relación con el triadic closure. |
| [07:26](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=446s) | **Conectividad y componente gigante** | Se explica cómo medir la conectividad con componentes conexas usando BFS y qué significa que exista una componente gigante con más de la mitad de los nodos. |
| [08:28](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=508s) | **Diámetro y longitud promedio de camino corto** | Se define el diámetro como el máximo de los caminos más cortos y se propone la longitud promedio como medida más robusta para redes reales. |
| [10:01](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=601s) | **Dataset: red de mensajería Microsoft Messenger** | Se presenta la red real a analizar: usuarios como nodos, aristas entre quienes intercambiaron al menos un mensaje, con 180 millones de nodos y 1.3 mil millones de aristas. |
| [11:41](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=701s) | **Distribución de grados en escala logarítmica** | En escala lineal el histograma no revela nada, pero en escala log-log aparece una cola pesada con forma de ley de potencia. |
| [14:55](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=895s) | **Clustering de la red y necesidad de comparación** | Se mide un clustering coefficient de 0.11, que parece bajo pero es alto por la presencia de nodos de grado muy grande, y se anticipa que solo un null model permite juzgarlo. |
| [15:59](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=959s) | **Componentes conexas de la red de mensajería** | Casi el 99.9% de los nodos pertenece a la componente gigante, con pocas islas pequeñas y algunos nodos aislados. |
| [17:05](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=1025s) | **Caminos cortos y fenómeno small world** | La longitud promedio del camino más corto es de 6.6 saltos y el 90% de los nodos está a menos de 8, lo que ilustra el fenómeno small world mostrando el crecimiento del BFS desde un nodo. |
| [19:39](https://www.youtube.com/watch?v=OhjXpYIo9h4&t=1179s) | **Resumen de propiedades y necesidad de null models** | Se resumen los valores medidos (grado promedio ~14, clustering 0.11, componente gigante, camino promedio 6.6) y se concluye que hay que compararlos con modelos nulos para saber si son interesantes. |
