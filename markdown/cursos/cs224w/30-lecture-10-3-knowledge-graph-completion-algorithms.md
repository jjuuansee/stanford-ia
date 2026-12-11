# Lecture 10.3 - Knowledge Graph Completion Algorithms

**CS224W — Machine Learning with Graphs** · Clase 30 de 60 · 34 min · [Ver en YouTube](https://www.youtube.com/watch?v=Xm5VrxZYhu4)

## Resumen

La clase presenta la tarea de knowledge graph completion, que consiste en predecir la entidad faltante de una tripleta (head, relation, tail) usando embeddings superficiales. Luego compara cuatro métodos: TransE, TransR, DistMult y ComplEx, analizando qué patrones relacionales puede modelar cada uno (simetría, antisimetría, inversas, composición y relaciones 1-to-N).

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Knowledge graph completion, Tripletas (head, relation, tail), Shallow embeddings, TransE y traslación en el espacio, Tripletas corruptas para entrenamiento, TransR y matrices de proyección por relación, DistMult y scoring bilineal, ComplEx y conjugado complejo, Patrones relacionales: simetría, antisimetría, inversas, composición, Relaciones 1-to-N

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Xm5VrxZYhu4) | **Introducción a la completación de grafos de conocimiento** | Se anuncia que la clase cubre métodos de knowledge graph completion, con TransE, TransR, DistMult y ComplEx como ejemplos a estudiar. |
| [00:34](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=34s) | **Tarea de completación frente a link prediction** | Se explica que, dado un head y una relación, el objetivo es predecir el tail faltante, a diferencia de la predicción de enlaces sobre todo el grafo. |
| [01:38](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=98s) | **Embeddings superficiales y representación en tripletas** | Se describe que cada entidad y relación recibe un embedding aprendido, sin usar GNNs, y que el grafo se representa como un conjunto de tripletas. |
| [03:14](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=194s) | **Idea general de cercanía entre head, relación y tail** | Se plantea que, en una tripleta verdadera, el embedding de head combinado con la relación debe quedar cerca del embedding del tail, y que los métodos difieren en cómo definen esa cercanía. |
| [03:47](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=227s) | **TransE: traslación y función de score** | Se presenta TransE como un modelo donde la relación es un vector de traslación y el score mide la distancia entre h + r y t. |
| [06:25](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=385s) | **Entrenamiento de TransE con tripletas corruptas** | Se explica que el modelo se entrena comparando tripletas verdaderas con tripletas corruptas, cambiando el tail por uno falso para que la distancia verdadera sea menor. |
| [08:28](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=508s) | **Patrones relacionales: simetría, inversas y transitividad** | Se definen los cuatro tipos de patrones que se van a evaluar: simétricos y antisimétricos, inversos, composicionales y 1-to-N, con ejemplos como roommate, advisor/advisee o student of. |
| [10:37](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=637s) | **Patrones que TransE sí puede capturar** | Se muestra que TransE modela antisimetría, relaciones inversas (r2 = -r1) y composición (r3 = r1 + r2). |
| [13:20](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=800s) | **Limitaciones de TransE en simetría y 1-to-N** | Se argumenta que TransE no puede modelar relaciones simétricas, porque obligaría a r = 0 y colapsar entidades distintas, ni relaciones 1-to-N, porque los tails quedarían en el mismo punto. |
| [15:26](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=926s) | **TransR: espacios y matrices de proyección por relación** | Se presenta TransR, que proyecta las entidades a un espacio específico de cada relación mediante una matriz M antes de aplicar la traslación. |
| [20:18](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=1218s) | **Limitaciones de TransR en composición** | Se explica que TransR no puede modelar relaciones composicionales porque cada relación tiene un espacio distinto y no hay una forma natural de conectarlos. |
| [21:24](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=1284s) | **DistMult: scoring bilineal y producto coordenada a coordenada** | Se introduce DistMult, que calcula el score como el producto elemento a elemento de h, r y t sumado, interpretándolo como un hiperplano en el espacio de embeddings. |
| [25:42](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=1542s) | **Limitaciones de DistMult: antisimetría, inversas y composición** | Se señala que DistMult es simétrico por la conmutatividad del producto, por lo que no modela antisimetría ni inversas distintas, y tampoco composición. |
| [27:51](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=1671s) | **ComplEx: embeddings complejos y conjugado** | Se presenta ComplEx, que usa embeddings en un espacio complejo, toma la parte real del score y aprovecha el conjugado complejo para modelar asimetría. |
| [31:01](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=1861s) | **Expresividad de ComplEx y sus límites** | Se analiza que ComplEx sí modela antisimetría, simetría (parte imaginaria cero) e inversas (r2 como conjugado de r1), pero no composición ni 1-to-N por compartir el score de DistMult. |
| [31:33](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=1893s) | **Comparación de los cuatro métodos** | Se resume que TransE y TransR operan en espacios reales, mientras DistMult cambia la función de score y ComplEx usa espacio complejo, y que cada uno tiene distinta expresividad. |
| [32:36](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=1956s) | **Cómo elegir un método según el grafo** | Se explica que no hay un método universal, que la elección depende de qué patrones relacionales interesan, y que TransR y ComplEx son los más expresivos, mientras TransE es un buen punto de partida. |
| [34:10](https://www.youtube.com/watch?v=Xm5VrxZYhu4&t=2050s) | **Cierre y resumen de la completación de grafos** | Se resume que la completación de grafos de conocimiento es una tarea central y se mencionan RotatE como variante de TransE con embeddings complejos y un paper de referencia para profundizar. |
