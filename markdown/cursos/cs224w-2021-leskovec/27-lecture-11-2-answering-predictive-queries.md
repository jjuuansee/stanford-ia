# Lecture 11.2 - Answering Predictive Queries

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 27 de 47 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=qaRIBNE-4Ho)

## Resumen

El video explica cómo responder consultas predictivas sobre un knowledge graph usando embeddings. Parte de TransE y lo generaliza a path queries multi-hop, donde cada relación es un desplazamiento vectorial desde una entidad ancla. Después plantea consultas con conjunción (AND) y cómo representar conjuntos e intersecciones en el espacio latente.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** knowledge graph completion, TransE, embedding de queries, multi-hop reasoning, path queries, composición de relaciones, consultas con conjunción (AND), intersección de conjuntos, knowledge graph traversal, imputación de enlaces faltantes, embeddings de conjuntos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qaRIBNE-4Ho) | **Predecir respuestas a queries sobre knowledge graphs** | Se presenta la idea de embeber queries aprovechando la estructura del espacio de embeddings, como generalización de TransE. |
| [00:34](https://www.youtube.com/watch?v=qaRIBNE-4Ho&t=34s) | **Repaso de TransE y su función de score** | Se recuerda que TransE desplaza la cabeza h por un vector de relación r y mide la distancia al tail t, con la idea h + r ≈ t. |
| [01:39](https://www.youtube.com/watch?v=qaRIBNE-4Ho&t=99s) | **Embeber una query con TransE: el ejemplo de Obama** | La query se embebe sumando la relación al ancla, buscando que la respuesta (American) quede cerca del punto q y New York quede lejos. |
| [03:13](https://www.youtube.com/watch?v=qaRIBNE-4Ho&t=193s) | **Generalización a consultas multi-hop** | Las path queries se resuelven encadenando vectores de relación desde una entidad ancla, con sumas vectoriales para llegar al embedding de la query. |
| [04:15](https://www.youtube.com/watch?v=qaRIBNE-4Ho&t=255s) | **Ejemplo: efectos adversos de Fulvestrant** | Se aplica la cadena de relaciones causal y associated with para encontrar las proteínas asociadas a eventos adversos del fármaco. |
| [05:49](https://www.youtube.com/watch?v=qaRIBNE-4Ho&t=349s) | **Insights: composición y limitaciones de otros modelos** | TransE optimiza la completion y maneja composición de relaciones, algo que TransR, DistMult y ComplEx no pueden hacer para path queries. |
| [07:24](https://www.youtube.com/watch?v=qaRIBNE-4Ho&t=444s) | **Consultas con conjunción: drogas AND efectos** | Se plantea una query con AND: drogas que causan shortness of breath y tratan enfermedades asociadas a ESR2, resuelta con intersección de conjuntos. |
| [08:28](https://www.youtube.com/watch?v=qaRIBNE-4Ho&t=508s) | **Traversal del grafo e intersección de conjuntos** | Se recorre el grafo desde cada ancla, se obtienen dos conjuntos de entidades y su intersección da las respuestas, como Fulvestrant y Paclitaxel. |
| [10:03](https://www.youtube.com/watch?v=qaRIBNE-4Ho&t=603s) | **Límites del traversal con enlaces faltantes** | Si falta un enlace en el camino, el traversal no encuentra la respuesta, por eso hacen falta embeddings que imputen relaciones faltantes, como ESR2 con breast cancer. |
| [11:07](https://www.youtube.com/watch?v=qaRIBNE-4Ho&t=667s) | **Operadores lógicos en el espacio de embeddings** | Los nodos ancla representan conjuntos de entidades, y surge la pregunta de cómo representar esos conjuntos y definir la intersección en el espacio latente. |
