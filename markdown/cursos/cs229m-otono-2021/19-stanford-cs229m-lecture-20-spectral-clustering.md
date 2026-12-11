# Stanford CS229M - Lecture 20: Spectral clustering

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 19 de 20 · 1 h 28 min · [Ver en YouTube](https://www.youtube.com/watch?v=UYBRLG64oSQ)

## Resumen

La clase cierra el tema del stochastic block model con un argumento de concentración en norma de operador para recuperar comunidades con eigendecomposition. Después pasa a grafos de peor caso: define conductancia y corte más escaso, y muestra la desigualdad de Cheeger y su relación con el segundo autovector. Termina con spectral clustering en machine learning y una extensión con redes neuronales y pérdida contrastiva, mostrando sus límites en datos de alta dimensión.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Stochastic block model, Eigendecomposition, Concentración en norma de operador, Desigualdad de Hoeffding y discretización, Conductancia, Sparsest cut, Laplaciano normalizado, Desigualdad de Cheeger, Rayleigh quotient, Spectral clustering, Kernel gaussiano (RBF), Eigenfunciones parametrizadas con redes neuronales, Pérdida contrastiva espectral

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=UYBRLG64oSQ) | **Repaso del stochastic block model y eigendecomposition** | Se recuerda que el segundo autovector del grafo esperado E[G] revela las comunidades ocultas S y S̄ y que, si G se acerca a E[G], el autovector de G también las recupera. |
| [02:43](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=163s) | **Concentración de G en norma de operador** | Se prueba que \|\|G − E[G]\|\| es del orden de √(n log n) usando la forma cuadrática, Hoeffding y un argumento de discretización con union bound. |
| [13:22](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=802s) | **Condición de separación p−q para recuperar el SBM** | Se compara la perturbación √(n log n) con la señal (p−q)n y se concluye que basta una separación p−q mayor que aprox. 1/√n para recuperar el vector u. |
| [14:55](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=895s) | **Recuperación exacta y transición al caso peor-caso** | Se mencionan umbrales para recuperación exacta por post-procesamiento y se introduce el problema de clustering en grafos arbitrarios, donde hay que definir qué comunidad se busca. |
| [16:31](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=991s) | **Definición de conductancia y corte** | Se define la conductancia φ(S) = E(S,S̄)/vol(S), se restringe a conjuntos con vol(S) ≤ vol(V)/2 y se define el sparsest cut φ(G). |
| [29:23](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=1763s) | **Por qué normalizar y matriz normalizada** | Con el ejemplo de dos cliques unidas por pocas aristas se ve que sin normalizar se prefiere cortar un solo nodo; luego se define la matriz normalizada Ā y el Laplaciano L = I − Ā. |
| [36:27](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=2187s) | **Desigualdad de Cheeger y redondeo de autovectores** | Se enuncia λ₂/2 ≤ φ(G) ≤ √(2λ₂) y el procedimiento para obtener un corte aproximado ordenando las coordenadas del segundo autovector y probando todos los umbrales, con preguntas sobre el factor perdido. |
| [46:46](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=2806s) | **Autovector trivial y forma cuadrática del Laplaciano** | Se muestra que el autovector superior de Ā captura solo la densidad (grados) y que vᵀLv expresa cuánto cuesta cortar el grafo. |
| [54:22](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=3262s) | **Rayleigh quotient y su relación con la conductancia** | Para vectores binarios el cociente de Rayleigh coincide con la conductancia de S; relajar la restricción a reales y luego redondear permite aproximar el sparsest cut. |
| [1:01:15](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=3675s) | **Origen del spectral clustering en machine learning** | Se explica que el método viene de la teoría de grafos de TCS y que machine learning lo adoptó alrededor del año 2000 con los trabajos de Shi-Malik y Ng-Jordan-Weiss. |
| [1:03:31](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=3811s) | **Construcción del grafo con kernel gaussiano y k-means** | Se arma el grafo de similitud con pesos RBF exp(−‖xᵢ−xⱼ‖²/2σ²), se toman k autovectores como embeddings de cada punto y se aplica k-means sobre ellos. |
| [1:06:40](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=4000s) | **Límites de las distancias euclídeas en alta dimensión** | En alta dimensión las distancias entre datos pierden significado, así que el grafo puede no ser útil aunque el corte sea óptimo, y la teoría clásica no modela cómo se genera el grafo. |
| [1:08:50](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=4130s) | **Grafos infinitos y eigenfunciones parametrizadas** | Se propone un grafo sobre todos los posibles datos conectando solo puntos cercanos y se representa el autovector como una red neuronal fθ(x) para no guardar un vector de tamaño infinito. |
| [1:16:26](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=4586s) | **Objetivo de factorización y pérdida contrastiva espectral** | Se plantea minimizar una pérdida sobre θ que aproxima la factorización de Ā, se estima con muestras y se relaciona con contrastive learning; se menciona el paper de spectral contrastive loss. |
| [1:23:06](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=4986s) | **Representaciones con autovectores y varios clusters** | Se responde por qué las filas de los autovectores son buenas representaciones: el segundo autovector codifica la comunidad y varios autovectores dan información más rica para k clusters. |
| [1:27:18](https://www.youtube.com/watch?v=UYBRLG64oSQ&t=5238s) | **Cierre del curso** | Se resume que el quarter cubrió más temas que los anteriores y se agradece a la audiencia. |
