# Stanford CS229M - Lecture 19: Mixture of Gaussians, spectral clustering

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 18 de 20 · 1 h 30 min · [Ver en YouTube](https://www.youtube.com/watch?v=E6rZeGIKdRY)

## Resumen

La clase continúa el aprendizaje no supervisado con el método de momentos: se calcula el tercer momento de una mezcla de Gaussianas y se reduce el problema a tensor decomposition. Después se introduce el clustering espectral, usando un modelo de bloques estocásticos (SBM) para mostrar por qué los autovectores de la matriz de adyacencia revelan la estructura de comunidades.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Grafos y GNNs](../../temas/grafos-y-gnns.md)

**Conceptos:** método de momentos, tercer momento de una Gaussiana, mezcla de Gaussianas, tensor decomposition, descomposición CP y rango de un tensor, condiciones undercomplete y overcomplete, ICA, HMM y topic models, clustering espectral, matriz de adyacencia y autovectores, stochastic block model (SBM), perturbación espectral y Davis-Kahan

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=E6rZeGIKdRY) | **Repaso de la clase anterior y motivación del tercer momento** | Se recuerda la mezcla de Gaussianas y por qué el segundo momento no alcanza para recuperar las medias, lo que motiva usar el tercer momento. |
| [02:19](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=139s) | **Demostración del tercer momento de una Gaussiana** | Se calcula entrada por entrada la esperanza de z⊗z⊗z para una Gaussiana con media a y covarianza identidad, expandiendo los términos y usando la independencia de las coordenadas. |
| [13:48](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=828s) | **Verificación tensorial del lema** | Se comprueba que la fórmula entrada por entrada coincide con la forma tensorial, observando qué coordenadas del vector v contribuyen en cada caso. |
| [20:37](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=1237s) | **Tercer momento de la mezcla y reducción a tensor decomposition** | Se aplica el lema a cada componente de la mezcla, se eliminan los términos extra con el primer momento y el problema queda como descomponer un tensor en componentes rango-1. |
| [23:52](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=1432s) | **Definición de rango CP y unicidad de la descomposición** | Se define tensor rango-1 y el rango de un tensor como la mínima cantidad de términos rango-1 que lo suman, y se discute por qué tensores y matrices difieren en simetría y rotaciones. |
| [31:10](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=1870s) | **Casos ortogonal, independiente y overcomplete** | Se revisan cuándo la descomposición se puede hacer en tiempo polinomial: componentes ortogonales, linealmente independientes, y el caso overcomplete con tensores de orden más alto o componentes aleatorias. |
| [40:29](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=2429s) | **ICA, HMM, topic models y robustez al error** | Se listan otros modelos latentes que se resuelven con el mismo método (ICA, hidden Markov models, topic models) y se discute por qué los algoritmos deben tolerar errores de estimación del momento. |
| [47:21](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=2841s) | **Clustering espectral: marco general y matriz de similitud** | Se introduce el enfoque de clustering espectral a partir de una matriz de similitud entre puntos, con ejemplos de imágenes y de redes sociales. |
| [54:03](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=3243s) | **Particiones de grafos y eigendescomposición** | Se plantea que particionar un grafo en componentes muy conectadas se relaciona con la eigendescomposición de su matriz de adyacencia, algo combinatorio que se vuelve algebraico. |
| [57:27](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=3447s) | **Stochastic block model: definición del modelo** | Se define el SBM con dos comunidades ocultas, donde las aristas dentro de cada grupo tienen probabilidad p y entre grupos q, con p mayor que q. |
| [1:01:13](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=3673s) | **Caso trivial con p=0.5 y q=0** | Cuando los grupos están desconectados, se puede recuperar cada comunidad con un recorrido por vecinos, lo que motiva una solución algebraica más general. |
| [1:03:49](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=3829s) | **Autovectores de la esperanza G bar del SBM** | Se muestra que el autovector principal de G bar es el vector de unos y el segundo tiene signos opuestos en cada bloque, así que basta leerlo para obtener la pertenencia a cada comunidad. |
| [1:13:01](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=4381s) | **Intuición de bloques, permutaciones y autovectores** | Se explica por qué los autovectores siguen la estructura por bloques aunque se permuten los nodos, y por qué el vector de unos se destaca como autovector principal al agregar ruido de fondo. |
| [1:22:24](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=4944s) | **Perturbación: G cerca de su esperanza y Davis-Kahan** | Se plantea que G es la esperanza más un ruido, y que si el ruido en norma de operador es chico, el autovector de G se parece al de la esperanza, según el teorema de Davis-Kahan. |
| [1:27:10](https://www.youtube.com/watch?v=E6rZeGIKdRY&t=5230s) | **Múltiples clusters, ruido y preguntas finales** | Se discute cómo el ruido afecta a varios autovectores a la vez, se responden preguntas sobre controlar el ruido en todas las direcciones y se anuncia el tema de la próxima clase. |
