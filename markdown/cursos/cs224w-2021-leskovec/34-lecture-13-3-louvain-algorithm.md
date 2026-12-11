# Lecture 13.3 - Louvain Algorithm

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 34 de 47 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=0zuiLBOIcsw)

## Resumen

El video presenta el algoritmo de Louvain, un método greedy y escalable para detectar comunidades maximizando la modularity de un grafo. Explica sus dos fases iterativas, cómo calcular de forma eficiente el cambio de modularity al mover un nodo, y cómo se construye una jerarquía de comunidades, con un ejemplo de la red de llamadas telefónicas en Bélgica.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Louvain algorithm, modularity, community detection, fase 1: movimientos locales, fase 2: agregación en super-nodos, ΔQ (delta modularity), Σin y Σtot, jerarquía de comunidades (dendrograma), optimización greedy, super-grafo ponderado, complejidad O(n log n)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=0zuiLBOIcsw) | **Origen de Louvain y sus ventajas** | Se presenta el algoritmo, su escalabilidad O(n log n), su uso masivo y su soporte para grafos ponderados y jerárquicos. |
| [01:08](https://www.youtube.com/watch?v=0zuiLBOIcsw&t=68s) | **Visión general en dos fases** | Se describe cómo cada pasada alterna una fase de optimización local de la modularity con una fase de agregación de comunidades. |
| [02:14](https://www.youtube.com/watch?v=0zuiLBOIcsw&t=134s) | **Fase 1: movimientos locales de nodos** | Cada nodo empieza en su propia comunidad y se evalúa moverlo a la comunidad de sus vecinos según la ganancia de modularity. |
| [03:53](https://www.youtube.com/watch?v=0zuiLBOIcsw&t=233s) | **Cálculo de ΔQ en dos términos** | Se explica que el cambio de modularity al mover un nodo se separa en quitarlo de su comunidad actual y agregarlo a la nueva. |
| [05:27](https://www.youtube.com/watch?v=0zuiLBOIcsw&t=327s) | **Derivación de la modularity con Σin y Σtot** | Se define la modularity de una comunidad usando las estadísticas suficientes Σin (enlaces internos) y Σtot (suma de grados). |
| [07:30](https://www.youtube.com/watch?v=0zuiLBOIcsw&t=450s) | **Fórmula final de ΔQ con ki** | Se reescribe el cambio de modularity en función de Σin, Σtot, el grado ki del nodo y sus enlaces hacia la comunidad destino. |
| [09:38](https://www.youtube.com/watch?v=0zuiLBOIcsw&t=578s) | **Cierre de la fase 1 y criterio de parada** | Se muestra que la fase 1 itera sobre todos los nodos hasta alcanzar un máximo local de modularity, y que el orden de procesamiento casi no importa. |
| [10:40](https://www.youtube.com/watch?v=0zuiLBOIcsw&t=640s) | **Fase 2: contracción en super-nodos** | Cada comunidad encontrada en la fase 1 se contrae en un super-nodo para construir la red del siguiente nivel. |
| [11:44](https://www.youtube.com/watch?v=0zuiLBOIcsw&t=704s) | **Construcción del super-grafo ponderado** | Se definen las aristas entre super-nodos como la suma de pesos entre comunidades, y los self-loops con las aristas internas. |
| [13:17](https://www.youtube.com/watch?v=0zuiLBOIcsw&t=797s) | **Jerarquía de comunidades: ejemplo de Bélgica** | Se muestra cómo las comunidades se subdividen en niveles y cómo una red telefónica belga se separa en comunidades francófonas y neerlandófonas. |
| [14:20](https://www.youtube.com/watch?v=0zuiLBOIcsw&t=860s) | **Resumen y conclusiones del algoritmo** | Se resume la modularity como medida de calidad de la partición y el enfoque greedy de Louvain con su estructura jerárquica. |
