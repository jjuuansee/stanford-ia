# Lecture 14.4 - Kronecker Graph Model

**CS224W — Machine Learning with Graphs** · Clase 44 de 60 · 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=Xnpt8US31cQ)

## Resumen

La clase presenta los grafos de Kronecker como un modelo generativo de grafos basado en recursión y autosimilaridad, que construye redes grandes a partir de una matriz iniciadora pequeña. Luego lo extiende a una versión estocástica y muestra cómo muestrearlo rápido con el método de ball-dropping, con pocos parámetros que reproducen propiedades de redes reales. Cierra con un resumen de los modelos clásicos de grafos y un adelanto sobre modelos generativos profundos para redes.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Producto de Kronecker, Matriz de adyacencia, Autosimilaridad, Matriz iniciadora (initiator), Grafo de Kronecker estocástico, Ball-dropping (descenso recursivo de aristas), Coste O(n²) de muestrear aristas, Distribución de grados, Coeficiente de clustering, Longitud de caminos más cortos, Modelo Erdős-Rényi, Modelo small-world

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Xnpt8US31cQ) | **Motivación: generación recursiva y autosimilaridad** | Se plantea generar redes autosimilares a partir de bloques pequeños que se expanden recursivamente para imitar comunidades. |
| [01:12](https://www.youtube.com/watch?v=Xnpt8US31cQ&t=72s) | **Producto de Kronecker para matrices de adyacencia** | Se muestra cómo aplicar el producto de Kronecker a una matriz K1 para obtener matrices de mayor tamaño con estructura autosimilar. |
| [02:46](https://www.youtube.com/watch?v=Xnpt8US31cQ&t=166s) | **Definición del producto de Kronecker de matrices** | Se explica que cada entrada de A multiplica a una copia completa de B, y que el tamaño resultante es el producto de los tamaños. |
| [04:53](https://www.youtube.com/watch?v=Xnpt8US31cQ&t=293s) | **Grafos de Kronecker deterministas e iniciadores** | Se define el grafo de Kronecker como la k-ésima potencia de Kronecker de una matriz iniciadora, con ejemplos de iniciadores de cuatro nodos. |
| [07:04](https://www.youtube.com/watch?v=Xnpt8US31cQ&t=424s) | **Versión estocástica con matrices de probabilidad** | Las entradas de la matriz iniciadora pasan a ser probabilidades de arista, y el grafo final se obtiene muestreando aristas según esas probabilidades. |
| [09:41](https://www.youtube.com/watch?v=Xnpt8US31cQ&t=581s) | **Costo de muestrear todas las celdas** | Se señala que muestrear celda por celda requiere n² lanzamientos, inviable para redes de millones o miles de millones de nodos. |
| [10:11](https://www.youtube.com/watch?v=Xnpt8US31cQ&t=611s) | **Ball-dropping: muestreo rápido por descenso recursivo** | Se describe cómo elegir recursivamente un cuadrante con probabilidad proporcional a sus valores hasta llegar a una celda, ignorando colisiones. |
| [13:50](https://www.youtube.com/watch?v=Xnpt8US31cQ&t=830s) | **Ajuste a redes reales con cuatro parámetros** | Se comparan grado, clustering, diámetro y distribución de caminos entre el grafo de Kronecker y una red social real de unos 75.000 nodos. |
| [15:29](https://www.youtube.com/watch?v=Xnpt8US31cQ&t=929s) | **Resumen de modelos clásicos de grafos** | Se repasan métricas como grado, clustering y componente gigante, y los modelos Erdős-Rényi y small-world, junto con Kronecker. |
| [17:04](https://www.youtube.com/watch?v=Xnpt8US31cQ&t=1024s) | **Adelanto: modelos generativos profundos para grafos** | Se anuncia la próxima clase, donde los grafos se generarán con modelos de machine learning entrenados con datos crudos. |
