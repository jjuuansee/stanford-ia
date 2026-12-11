# Lecture 16.4 - Robustness of Graph Neural Networks

**CS224W — Machine Learning with Graphs** · Clase 52 de 60 · 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=uBmtTL3EitI)

## Resumen

La clase analiza la robustez de las redes neuronales sobre grafos (GNN), en particular las GCN, frente a ataques adversariales en tareas de clasificación semi-supervisada de nodos. Se distinguen ataques directos e indirectos, se formaliza el ataque como un problema de optimización con restricciones de pequeña manipulación del grafo y se muestra empíricamente que pocas aristas bastan para cambiar la predicción. La conclusión es que las GCN no son robustas frente a ataques adversariales, aunque sí toleran mejor los ataques indirectos y el ruido aleatorio.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Grafos y GNNs](../../temas/grafos-y-gnns.md)

**Conceptos:** ejemplos adversariales, robustez de GNN, clasificación semi-supervisada de nodos, GCN (graph convolutional network), ataque directo, ataque indirecto, ataque aleatorio, matriz de adyacencia, perturbación de features, optimización del ataque, margen de clasificación, reentrenamiento del modelo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=uBmtTL3EitI) | **Motivación: ejemplos adversariales en deep learning** | Se presenta la pregunta de qué tan robustos son los modelos de deep learning, con el ejemplo del panda y el gibbon, y por qué esto importa en aplicaciones reales. |
| [03:13](https://www.youtube.com/watch?v=uBmtTL3EitI&t=193s) | **Dónde aparecen los ataques sobre grafos** | Se explica que plataformas como recomendadores, redes sociales y buscadores tienen actores con incentivos para manipular el grafo y sus predicciones. |
| [03:44](https://www.youtube.com/watch?v=uBmtTL3EitI&t=224s) | **Marco: clasificación semi-supervisada con GCN** | Se define el escenario de estudio: un grafo parcialmente etiquetado, nodos con features y una GCN como modelo de ejemplo. |
| [04:45](https://www.youtube.com/watch?v=uBmtTL3EitI&t=285s) | **Ataques directos e indirectos sobre el grafo** | Se describe qué puede modificar el atacante cuando controla el nodo objetivo (features, aristas) y cuando sólo controla nodos vecinos para afectar al objetivo. |
| [07:54](https://www.youtube.com/watch?v=uBmtTL3EitI&t=474s) | **Formalización del ataque con restricciones de sigilo** | Se plantea maximizar el cambio en la predicción del nodo objetivo minimizando la manipulación de A y X, para que el ataque pase desapercibido. |
| [10:32](https://www.youtube.com/watch?v=uBmtTL3EitI&t=632s) | **Modelo del atacante y función delta** | Se explica que los parámetros del modelo no cambian, sino que el modelo se reentrena sobre el grafo manipulado, y se define delta como la diferencia de log-probabilidades entre la clase original y la clase objetivo. |
| [14:45](https://www.youtube.com/watch?v=uBmtTL3EitI&t=885s) | **Desafíos de optimizar el ataque** | Se señalan dos dificultades: la matriz de adyacencia es discreta y cada modificación exige reentrenar la GNN para verificar si la predicción cambia. |
| [16:22](https://www.youtube.com/watch?v=uBmtTL3EitI&t=982s) | **Experimento en red de citas** | Se describe el setup con una red de citas de 2.800 nodos y unas 8.000 aristas, seis clases, y el intento de llevar papers de la clase 6 a la clase 7. |
| [18:31](https://www.youtube.com/watch?v=uBmtTL3EitI&t=1111s) | **Resultados: margen de clasificación y ataques** | Se muestran los márgenes de clasificación sin ataque, con ataque directo adversarial, con ataque aleatorio y con ataque indirecto, comparando su efectividad. |
| [21:39](https://www.youtube.com/watch?v=uBmtTL3EitI&t=1299s) | **Resumen y conclusiones sobre robustez de GCN** | Se recapitulan los tipos de ataque y la formulación de optimización, y se concluye que las GCN no son robustas frente a ataques adversariales, aunque toleran mejor los indirectos y el ruido aleatorio. |
