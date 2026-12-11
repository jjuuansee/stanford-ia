# Advanced Topics in GNNs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 41 de 47 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=xVQN2aSNQhU)

## Resumen

Es una clase de Stanford CS224W sobre la expresividad de las redes neuronales de grafos (GNNs): qué tareas no pueden resolver con el esquema de message passing estándar, como distinguir nodos por posición o contar ciclos. Después presenta dos soluciones, Position-aware GNN e Identity-aware GNN (ID-GNN), y cierra con una introducción a la robustez de las GNNs frente a ataques adversariales.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** Expresividad de GNNs, Computation graph, Test de Weisfeiler-Lehman (WL), Position-aware GNN, Anchor sets, Teorema de Bourgain, Identity-aware GNN (ID-GNN), Message passing heterogéneo, Conteo de ciclos, Ataques adversariales en grafos, Ataques directos vs. indirectos, Ataque greedy sobre GCN

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xVQN2aSNQhU) | **Recap de GNNs y pregunta central** | Se repasa cómo una GNN propaga información por capas para generar embeddings de nodos y se plantea si se puede aumentar su poder expresivo. |
| [01:46](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=106s) | **GNN ideal y sus límites** | Se define una GNN perfecta, inyectiva sobre vecindarios de K saltos, y se muestran sus límites: tareas position-aware y el límite del test WL, que no distingue ciclos de distinto largo. |
| [07:13](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=433s) | **Marco de análisis y solución ingenua con IDs** | Se razona que el embedding depende del computation graph y se muestra por qué asignar IDs one-hot a cada nodo funciona pero no escala ni es inductivo. |
| [10:22](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=622s) | **Position-aware GNN: anclas como puntos de referencia** | Se introduce la idea de anclas y de distancias mínimas a conjuntos de anclas como codificación posicional para distinguir nodos con el mismo vecindario. |
| [20:01](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=1201s) | **Preguntas sobre anclas, Bourgain e inductividad** | Se responde sobre la diferencia con node2vec, el rol de Bourgain como motivación, el resampleo de anclas durante el entrenamiento y la invarianza por permutación. |
| [30:38](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=1838s) | **Fallas de GNNs en tareas structure-aware** | Se muestra que las GNNs fallan en tareas de nodo, enlace y grafo cuando los computation graphs son isomorfos, aun sin atributos informativos. |
| [33:55](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=2035s) | **ID-GNN: coloreo inductivo del nodo raíz** | Se propone marcar el nodo a embeber para que la red reconozca su identidad, lo que permite detectar ciclos que se originan en ese nodo. |
| [40:18](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=2418s) | **Arquitectura ID-GNN y message passing heterogéneo** | Se describe cómo aplicar funciones de mensaje distintas al nodo raíz y al resto de los nodos, con preguntas sobre cuántas redes usa y si los pesos pueden converger igual. |
| [47:10](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=2830s) | **ID-GNN frente a GNN y conteo de ciclos como feature** | Se comparan ambas arquitecturas, se propone usar conteos de ciclos como feature aumentada y se relaciona la expresividad de ID-GNN con el test WL. |
| [51:28](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=3088s) | **Motivación: robustez y adversarial examples** | Se repasan los adversarial examples en visión, NLP y audio, y por qué importan en grafos donde hay incentivos económicos para manipular predicciones. |
| [55:51](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=3351s) | **Setup del ataque: GCN, nodo objetivo y atacante** | Se define la clasificación de nodos semi-supervisada con una GCN y se distinguen ataques directos sobre el nodo objetivo de ataques indirectos sobre sus vecinos. |
| [59:04](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=3544s) | **Formalización del ataque y heurística greedy** | Se plantea el ataque como optimización sobre A y X, difícil por ser discreta y costosa de reentrenar, y se resuelve con perturbaciones greedy que cambian la predicción. |
| [1:05:30](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=3930s) | **Preguntas sobre supuestos del atacante** | Se discute por qué el atacante no modifica las labels, si necesita conocer el modelo y si se podría usar reinforcement learning para entrenar al atacante. |
| [1:09:07](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=4147s) | **Resultados: ataques dirigidos, aleatorios e indirectos** | Se muestran experimentos en un citation network donde modificar cinco aristas cambia la predicción, mientras el ruido aleatorio casi no afecta y los ataques indirectos son mucho más difíciles. |
| [1:12:57](https://www.youtube.com/watch?v=xVQN2aSNQhU&t=4377s) | **Cierre y resumen de la clase** | Se resumen los dos ejes de la clase, expresividad y robustez de GNNs, y se señalan los ataques indirectos como problema abierto. |
