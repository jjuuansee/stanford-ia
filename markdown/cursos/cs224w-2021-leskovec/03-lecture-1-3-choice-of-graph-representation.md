# Lecture 1.3 - Choice of Graph Representation​

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 3 de 47 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=P-m1Qv6-8cI)

## Resumen

La clase explica qué son los nodos, las aristas y los grafos, y por qué la forma de modelar un dominio como grafo condiciona los problemas que se pueden estudiar. Recorre los tipos de grafos (dirigidos, bipartitos, con pesos o multigrafos), sus formas de representación (matriz de adyacencia, lista de aristas, lista de adyacencia) y las nociones de conectividad. Todo esto sirve de base para aplicar machine learning sobre grafos.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** nodos (vértices) y aristas (enlaces), grafo G=(N,E), grafo dirigido y no dirigido, grado de nodo y grado promedio, grafo bipartito, red proyectada (folded network), matriz de adyacencia, grafo disperso (sparse), lista de aristas y lista de adyacencia, self-loops y multigrafos, componentes conexas, conectividad débil y fuerte

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=4s) | **Nodos, aristas y notación del grafo** | Se definen los dos componentes de una red (nodos y aristas) y la notación G=(N,E). |
| [01:07](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=67s) | **Grafos como lenguaje común y elección de representación** | Se muestra que distintos dominios (actores, personas, proteínas) comparten la misma estructura matemática, y que la forma de definir nodos y enlaces cambia la calidad de la red. |
| [03:46](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=226s) | **Grafos dirigidos y no dirigidos** | Se distinguen relaciones simétricas (amistad, colaboración) de relaciones con dirección (llamadas, transacciones, seguir en Twitter). |
| [04:16](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=256s) | **Grado de nodo y grado promedio** | Se define el grado como cantidad de aristas adyacentes, se deriva que el grado promedio es 2E/N, y se explican los casos de self-loops y de in-degree/out-degree en grafos dirigidos. |
| [05:49](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=349s) | **Grafos bipartitos** | Se presentan grafos cuyos nodos son de dos tipos y solo se conectan entre tipos distintos, con ejemplos como autores-papers, actores-películas y clientes-productos. |
| [06:53](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=413s) | **Proyección de grafos bipartitos** | Se explica cómo proyectar un bipartito a uno de sus lados, conectando dos nodos si comparten al menos un vecino, como en las redes de coautoría. |
| [08:28](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=508s) | **Representación con matriz de adyacencia** | Se describe la matriz binaria de adyacencia, su simetría en grafos no dirigidos, y cómo calcular grados como sumas de filas o columnas. |
| [10:34](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=634s) | **Dispersión de las redes reales** | Se muestra que las redes reales tienen grado promedio muy chico frente a N, por lo que sus matrices de adyacencia son muy dispersas y conviene guardarlas como sparse matrix. |
| [12:42](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=762s) | **Lista de aristas versus lista de adyacencia** | Se comparan la lista de aristas (práctica para deep learning frameworks, pero mala para analizar el grafo) y la lista de adyacencia (eficiente para vecinos y grados en grafos grandes y dispersos). |
| [13:45](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=825s) | **Atributos de nodos, aristas y grafos** | Se explica que nodos, aristas y grafos completos pueden tener atributos (peso, tipo, edad, masa química) y que el modelo debe considerar tanto topología como features. |
| [15:21](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=921s) | **Pesos, self-loops y multigrafos** | Se muestra cómo los pesos pasan a la matriz de adyacencia como valores reales, cómo un self-loop aparece en la diagonal y cómo un multigrafo admite varias aristas entre el mismo par de nodos. |
| [16:56](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=1016s) | **Conectividad en grafos no dirigidos** | Se define cuándo un grafo no dirigido es conexo, se da el ejemplo de tres componentes conexas y se muestra su forma en bloques diagonales en la matriz. |
| [17:59](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=1079s) | **Conectividad débil y fuerte en grafos dirigidos** | Se distingue el grafo débilmente conexo (conexo ignorando direcciones) del fuertemente conexo (con camino dirigido entre todo par de nodos). |
| [19:01](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=1141s) | **Componentes fuertemente conexas** | Se define un componente fuertemente conexo como un conjunto de nodos que se alcanzan entre sí por caminos dirigidos, con ejemplos de ciclos. |
| [19:33](https://www.youtube.com/watch?v=P-m1Qv6-8cI&t=1173s) | **Cierre y resumen de la clase** | Se repasan los temas vistos: tareas de ML en nodos, aristas y grafos, y las decisiones de representación (dirigido, bipartito, pesado, matriz y conectividad). |
