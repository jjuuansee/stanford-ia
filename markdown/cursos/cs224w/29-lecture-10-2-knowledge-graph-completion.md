# Lecture 10.2 - Knowledge Graph Completion

**CS224W — Machine Learning with Graphs** · Clase 29 de 60 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=xop5tC9T5xM)

## Resumen

La clase presenta los knowledge graphs como grafos que guardan conocimiento factual de un dominio mediante entidades, tipos y relaciones, y muestra su uso en buscadores, asistentes y sistemas de question answering. Luego plantea el problema de que estos grafos masivos están incompletos y define la tarea de knowledge graph completion, que consiste en predecir enlaces faltantes, por ejemplo mediante embeddings.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** knowledge graph, entidades y tipos, relaciones entre entidades, grafo heterogéneo, knowledge graph completion, embeddings, enlaces faltantes, Freebase, Wikidata y DBpedia, RGCN, question answering, incompletitud de los datos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xop5tC9T5xM) | **Introducción a knowledge graph completion con embeddings** | Se anuncia el tema de la clase: completar knowledge graphs usando embeddings y ver algunos métodos de completado. |
| [00:37](https://www.youtube.com/watch?v=xop5tC9T5xM&t=37s) | **Qué es un knowledge graph: entidades, tipos y relaciones** | Se define el knowledge graph como un grafo que captura entidades, sus tipos y relaciones, y se dan ejemplos de esquemas bibliográfico y biomédico. |
| [02:10](https://www.youtube.com/watch?v=xop5tC9T5xM&t=130s) | **Uso de knowledge graphs en la industria** | Se repasan knowledge graphs de empresas como Google, Amazon, Facebook, IBM Watson, Microsoft y LinkedIn para mejorar búsquedas, recomendaciones y respuestas. |
| [03:45](https://www.youtube.com/watch?v=xop5tC9T5xM&t=225s) | **Aplicaciones en búsqueda y agentes conversacionales** | Se muestra cómo los knowledge graphs responden consultas como películas de un director y cómo sirven para question answering y agentes de conversación. |
| [04:49](https://www.youtube.com/watch?v=xop5tC9T5xM&t=289s) | **Grafos públicos masivos pero incompletos** | Se mencionan Freebase, Wikidata y DBpedia como grafos enormes que tienen muchas relaciones faltantes, lo que motiva predecir enlaces plausibles. |
| [05:50](https://www.youtube.com/watch?v=xop5tC9T5xM&t=350s) | **Caso Freebase: escala y datos faltantes** | Se dan cifras de Freebase (50.000 entidades, 38.000 tipos de relación, 3.000 millones de aristas) y se muestra que gran parte de las personas no tiene lugar de nacimiento ni nacionalidad, con el problema de escalar RGCN. |
| [06:53](https://www.youtube.com/watch?v=xop5tC9T5xM&t=413s) | **Definición de knowledge graph completion** | Se plantea la pregunta de si se puede inferir automáticamente la nacionalidad o el lugar de nacimiento de una entidad, y se define esa tarea como knowledge graph completion. |
