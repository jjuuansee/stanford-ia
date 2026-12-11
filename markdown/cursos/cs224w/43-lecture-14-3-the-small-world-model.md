# Lecture 14.3 - The Small World Model

**CS224W — Machine Learning with Graphs** · Clase 43 de 60 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZrDpzzVWwFs)

## Resumen

La clase presenta el small-world model de Watts y Strogatz, que busca combinar en una misma red un clustering coefficient alto, típico de los lattices regulares, con un diámetro bajo, típico de los grafos aleatorios G(n,p). Explica el conflicto entre triadic closure y atajos, y muestra cómo reconectar aleatoriamente algunas aristas de un lattice en círculo produce una región intermedia donde ambas propiedades coexisten. Cierra con las limitaciones del modelo, sobre todo que todos los nodos tienen el mismo grado.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Small-world model, Average shortest path length, Clustering coefficient, Diámetro de la red, Grafo aleatorio G(n,p), Lattice regular en círculo, Triadic closure, Edge locality, Rewiring con probabilidad p, Atajos (shortcuts), Distribución de grado

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZrDpzzVWwFs) | **Objetivo: diámetro chico y clustering alto** | Se plantea que el modelo busca dos propiedades que compiten entre sí: caminos cortos y alto clustering. |
| [00:36](https://www.youtube.com/watch?v=ZrDpzzVWwFs&t=36s) | **Lattices y grafos aleatorios: ventajas y problemas** | Se comparan los lattices regulares, con mucho clustering pero diámetro grande, y los grafos aleatorios, con diámetro chico pero sin estructura local. |
| [01:37](https://www.youtube.com/watch?v=ZrDpzzVWwFs&t=97s) | **Triadic closure y el costo de los atajos** | Se explica que friend of a friend genera edge locality, pero las aristas locales no sirven como atajos entre partes lejanas de la red. |
| [02:39](https://www.youtube.com/watch?v=ZrDpzzVWwFs&t=159s) | **Evidencia en redes reales: clustering muy superior** | Se muestran ejemplos como redes de colaboración de actores, la red eléctrica y el C. elegans, donde los caminos son cortos pero el clustering supera por órdenes de magnitud al de un grafo aleatorio. |
| [04:13](https://www.youtube.com/watch?v=ZrDpzzVWwFs&t=253s) | **La contradicción entre expansión, atajos y clustering** | Se discute que la expansión produce caminos cortos, pero el clustering alto consume las aristas que servirían como atajos entre regiones distantes. |
| [05:16](https://www.youtube.com/watch?v=ZrDpzzVWwFs&t=316s) | **Idea central: interpolar entre lattice y G(n,p)** | Se presenta el small-world model como una forma de tomar lo mejor de ambos extremos: estructura local y atajos. |
| [05:52](https://www.youtube.com/watch?v=ZrDpzzVWwFs&t=352s) | **Construcción: lattice en círculo y rewiring** | Cada nodo se conecta con sus vecinos y vecinos de vecinos, y luego cada arista se reconecta con probabilidad p a un nodo aleatorio. |
| [07:26](https://www.youtube.com/watch?v=ZrDpzzVWwFs&t=446s) | **Efecto de p: clustering alto y diámetro bajo** | Con p intermedio sobreviven suficientes aristas locales y se generan suficientes atajos, mientras que con p igual a 1 se obtiene un G(n,p). |
| [08:32](https://www.youtube.com/watch?v=ZrDpzzVWwFs&t=512s) | **Robustez: pocos atajos reducen mucho el diámetro** | Se concluye que el diámetro es mucho menos robusto que el clustering, porque unos pocos enlaces aleatorios bastan para colapsarlo. |
| [09:34](https://www.youtube.com/watch?v=ZrDpzzVWwFs&t=574s) | **Limitaciones del modelo y valor explicativo** | Se señala que todos los nodos tienen el mismo grado, algo poco realista, pero el modelo sirve para pensar procesos que dan origen a redes reales. |
