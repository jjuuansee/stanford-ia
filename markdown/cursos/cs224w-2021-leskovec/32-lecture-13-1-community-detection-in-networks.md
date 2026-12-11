# Lecture 13.1 - Community Detection in Networks

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 32 de 47 · 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=KXi4ha79o3s)

## Resumen

La clase introduce el problema de community detection, que consiste en agrupar nodos de un grafo según su estructura. Para justificarlo, repasa el trabajo de Granovetter sobre vínculos fuertes y débiles, el triadic closure y la validación empírica con datos de llamadas telefónicas, y cierra con la idea de usar los puentes entre comunidades para identificarlas.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** community detection, clustering de nodos, vínculos fuertes y débiles, Granovetter, redundancia de información, triadic closure, clustering coefficient, homofilia, edge overlap, modelo nulo, puentes entre comunidades, componente conexa más grande

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=KXi4ha79o3s) | **Qué es community detection y por qué existen clusters** | Se define community detection como clustering de nodos según la estructura de la red y se explica la intuición de que las aristas internas de un cluster son más densas que las que cruzan entre clusters. |
| [01:41](https://www.youtube.com/watch?v=KXi4ha79o3s&t=101s) | **Flujo de información y vínculos fuertes frente a débiles** | Se plantea cómo fluye la información en una red distinguiendo vínculos locales y fuertes de vínculos largos y débiles con conocidos. |
| [02:42](https://www.youtube.com/watch?v=KXi4ha79o3s&t=162s) | **Estudio de Granovetter sobre búsqueda de empleo** | Se presenta el trabajo clásico de Granovetter de los años 60, que muestra que la mayoría de las personas consiguió trabajo a través de conocidos y no de amigos cercanos. |
| [04:47](https://www.youtube.com/watch?v=KXi4ha79o3s&t=287s) | **Perspectiva estructural frente a interpersonal del vínculo** | Se distinguen dos formas de mirar una arista, según su rol estructural en la red o según la fuerza interpersonal de la relación, y se explica que ambas están relacionadas. |
| [06:22](https://www.youtube.com/watch?v=KXi4ha79o3s&t=382s) | **Aristas embebidas redundantes y puentes débiles** | Granovetter muestra que las aristas dentro de zonas densas son socialmente fuertes pero informacionalmente redundantes, mientras que los vínculos largos dan acceso a partes distantes de la red. |
| [09:32](https://www.youtube.com/watch?v=KXi4ha79o3s&t=572s) | **Triadic closure y homofilia en la evolución de redes** | Se explica cómo las redes forman clusters densos a través del triadic closure, porque dos amigos en común tienden a conocerse, y por la tendencia a conectar con personas similares. |
| [11:06](https://www.youtube.com/watch?v=KXi4ha79o3s&t=666s) | **Clustering coefficient y razones del cierre triádico** | Se relaciona el triadic closure con el clustering coefficient y se dan tres razones para que se forme (encuentro, confianza e incentivo del nodo en común), junto con el efecto social de estar bien embebido. |
| [13:42](https://www.youtube.com/watch?v=KXi4ha79o3s&t=822s) | **Predicción de Granovetter validada con datos de llamadas** | Se enuncia la predicción de Granovetter de que las aristas embebidas son fuertes y las que cruzan la red son débiles, que quedó sin probar más de 40 años y se validó en 2007 con datos de llamadas telefónicas. |
| [15:17](https://www.youtube.com/watch?v=KXi4ha79o3s&t=917s) | **Edge overlap como métrica de fuerza estructural** | Se define edge overlap como la fracción de vecinos en común de los extremos de una arista, y se usa como medida de qué tan embebida está. |
| [16:22](https://www.youtube.com/watch?v=KXi4ha79o3s&t=982s) | **Resultados empíricos: overlap, llamadas y modelo nulo** | Se muestra que a mayor cantidad de llamadas mayor overlap, y que un modelo nulo que reasigna aleatoriamente las fuerzas no muestra relación, lo que sirve como control. |
| [17:55](https://www.youtube.com/watch?v=KXi4ha79o3s&t=1075s) | **Visualización de la red con fuerzas reales y barajadas** | Se compara la red de llamadas con las fuerzas reales, donde los vínculos fuertes forman clumps y los largos son débiles, contra una versión con fuerzas barajadas donde aparecen muchos vínculos largos fuertes. |
| [18:56](https://www.youtube.com/watch?v=KXi4ha79o3s&t=1136s) | **Remoción de aristas y fragmentación de componentes conexas** | Se remueven aristas según su cantidad de llamadas o su overlap, y se observa que quitar primero los vínculos débiles o de bajo overlap fragmenta la red mucho más rápido. |
| [21:06](https://www.youtube.com/watch?v=KXi4ha79o3s&t=1266s) | **Conclusión: puentes como clave para detectar comunidades** | Se resume que la imagen conceptual de clusters conectados por pocos puentes tiene respaldo sociológico, y que el overlap sirve para identificar esos puentes y así separar las comunidades. |
