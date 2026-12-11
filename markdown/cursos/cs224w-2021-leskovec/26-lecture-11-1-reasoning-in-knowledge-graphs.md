# Lecture 11.1 - Reasoning in Knowledge Graphs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 26 de 47 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=X9yl0pTP9fY)

## Resumen

La clase presenta el razonamiento en knowledge graphs usando embeddings, extendiendo la completion de enlaces a consultas de varios saltos y consultas lógicas. Se usa un grafo biomédico pequeño como ejemplo y se plantea que responder consultas sobre grafos incompletos debe tratarse como una tarea de predicción.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** knowledge graph completion, multi-hop reasoning, path queries, conjunctive queries, Query2box, anchor node, query plan, link prediction, grafos incompletos, imputación implícita, predictive queries, explosión exponencial de caminos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=X9yl0pTP9fY) | **Repaso de knowledge graphs y completion** | Se recuerda la definición de knowledge graph con nodos y relaciones tipadas, y la tarea de predecir links faltantes dado un head y una relación. |
| [01:07](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=67s) | **Objetivo: razonamiento multi-hop y lógico** | Se plantea generalizar la completion hacia consultas de varios saltos y lógicas, con dos enfoques: path queries y conjunctive queries con Query2box. |
| [02:08](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=128s) | **Grafo biomédico de ejemplo** | Se presenta un knowledge graph biomédico chico con drogas, enfermedades, efectos adversos y proteínas, que sirve de base para los ejemplos. |
| [03:11](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=191s) | **Ejemplos de consultas: un salto, caminos y lógicas** | Se muestran consultas de un salto, de caminos y con conjunciones (drogas que tratan cáncer de mama y causan migraña), escritas en lenguaje natural, como fórmula o como grafo. |
| [05:50](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=350s) | **Consultas de un salto como link prediction** | Se muestra que las consultas de un salto equivalen a predecir enlaces, es decir, a la completion de grafos, y que el desafío real es responder sobre grafos incompletos. |
| [07:26](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=446s) | **Path queries: definición y query plan** | Se formaliza una path query con un anchor node y una secuencia de relaciones, representada como query plan, con el ejemplo de proteínas asociadas a efectos causados por Fulvestrant. |
| [09:33](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=573s) | **Respuesta por recorrido en grafo completo** | Si el grafo estuviera completo, la respuesta se obtiene recorriendo el grafo según el plan, desde Fulvestrant hasta llegar a las proteínas. |
| [11:07](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=667s) | **El problema de la incompletitud del grafo** | Como los grafos biomédicos están incompletos, un recorrido directo pierde respuestas válidas, como BIRC2, que no es alcanzable por falta de una arista. |
| [12:41](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=761s) | **Por qué no conviene completar todo el grafo** | Aplicar completion a todos los triples agrega aristas probabilísticas y hace que el número de caminos crezca exponencialmente con la longitud de la consulta. |
| [14:21](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=861s) | **Predictive queries: responder prediciendo entidades** | Se propone tratar las consultas como tareas de predicción que imputen implícitamente la información faltante, sin materializar las aristas antes de recorrer. |
| [15:26](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=926s) | **Propiedades deseadas y generalización de link prediction** | El método debe responder consultas de cualquier estructura en test sin haberlas entrenado, ser robusto al ruido del grafo y generalizar la predicción de enlaces a varios pasos. |
| [16:32](https://www.youtube.com/watch?v=X9yl0pTP9fY&t=992s) | **Cierre: consultas como predicción de entidades** | Se resume que responder consultas deja de ser recorrer el grafo y pasa a predecir qué entidades son respuesta a la consulta. |
