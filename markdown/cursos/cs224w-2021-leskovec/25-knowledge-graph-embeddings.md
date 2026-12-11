# Knowledge Graph Embeddings

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 25 de 47 · 1 h 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=isI_TUMoP60)

## Resumen

La clase presenta los knowledge graphs como grafos de entidades y relaciones tipadas, y la tarea de knowledge graph completion, que consiste en predecir enlaces faltantes. Después compara cuatro métodos de embeddings shallow (TransE, TransR, DistMult y ComplEx) según qué patrones de relación puede modelar cada uno.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Knowledge graph, Knowledge graph completion, Link prediction, Shallow embeddings, TransE, TransR, DistMult, ComplEx, Pérdida contrastiva (triplet loss), Muestreo de negativos, Relaciones simétricas y antisimétricas, Relaciones inversas, composición y 1-a-N

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=isI_TUMoP60) | **Recap: GNNs para grafos heterogéneos** | Repaso de la clase anterior sobre relational GCN y grafos con múltiples tipos de nodos y relaciones, mientras el profesor corrige unas slides equivocadas. |
| [03:17](https://www.youtube.com/watch?v=isI_TUMoP60&t=197s) | **Qué es un knowledge graph y sus aplicaciones** | Definición de knowledge graph como grafo heterogéneo de entidades y relaciones, con ejemplos bibliográficos, biomédicos y de buscadores y asistentes como Google, Amazon, Facebook, Bing y Siri. |
| [07:59](https://www.youtube.com/watch?v=isI_TUMoP60&t=479s) | **Knowledge graphs generales y su incompletitud** | Ejemplos de KGs generales como FreeBase, Wikidata y DBpedia, por qué son masivos e incompletos, y estadísticas de FreeBase. |
| [10:41](https://www.youtube.com/watch?v=isI_TUMoP60&t=641s) | **Jerarquía de relaciones y datasets de benchmark** | Discusión sobre cómo manejar decenas de miles de tipos de relación y qué datasets académicos como FB15k se usan para evaluar. |
| [12:47](https://www.youtube.com/watch?v=isI_TUMoP60&t=767s) | **Tarea de knowledge graph completion** | Definición de la tarea: dado un head y una relación, predecir los tails faltantes, con el ejemplo de J.K. Rowling y el género. |
| [14:20](https://www.youtube.com/watch?v=isI_TUMoP60&t=860s) | **Shallow embeddings para triples head-relación-tail** | Se plantea aprender embeddings de entidades y relaciones sin GNNs, usando triples y geometría Euclídea, y se anuncian los cuatro métodos de la clase. |
| [17:30](https://www.youtube.com/watch?v=isI_TUMoP60&t=1050s) | **TransE: intuición de traslación h + r ≈ t** | Explicación de TransE como una traslación en el espacio, con la analogía de los word embeddings (rey, reina, capitales) y preguntas sobre grafos dirigidos. |
| [21:46](https://www.youtube.com/watch?v=isI_TUMoP60&t=1306s) | **Entrenamiento de TransE con pérdida contrastiva** | Pseudocódigo del entrenamiento con triples positivos y negativos corruptos, y la recomendación de que el tail negativo sea del mismo tipo que el real. |
| [23:52](https://www.youtube.com/watch?v=isI_TUMoP60&t=1432s) | **Patrones de relaciones: simétricas, inversas, composición y 1-a-N** | Definición de las propiedades de relaciones (simétricas, antisimétricas, inversas, composición y 1-a-N) que se usan para comparar los métodos. |
| [26:33](https://www.youtube.com/watch?v=isI_TUMoP60&t=1593s) | **Qué modela TransE y dónde falla** | TransE captura antisimetría, inversas y composición, pero no puede modelar relaciones simétricas ni 1-a-N porque obliga a colapsar entidades en el mismo punto. |
| [29:47](https://www.youtube.com/watch?v=isI_TUMoP60&t=1787s) | **TransR: proyección a un espacio por relación** | TransR aprende embeddings de entidades, vectores de relación y una matriz de proyección específica por relación, con una función de distancia similar a TransE. |
| [33:30](https://www.youtube.com/watch?v=isI_TUMoP60&t=2010s) | **TransR: simétricas, 1-a-N, MLP y composición** | La matriz de proyección le permite a TransR modelar simetría y 1-a-N, y se discute por qué usar una transformación lineal en vez de un MLP, con el argumento de la composición de mapas lineales. |
| [41:28](https://www.youtube.com/watch?v=isI_TUMoP60&t=2488s) | **DistMult: scoring bilineal y relaciones 1-a-N** | DistMult usa un producto coordenada a coordenada entre head, relación y tail, similar a una similitud coseno, y se analiza si puede modelar relaciones 1-a-N. |
| [45:23](https://www.youtube.com/watch?v=isI_TUMoP60&t=2723s) | **DistMult: simétricas sí, antisimétricas e inversas no** | Como el score no depende del orden de head y tail, DistMult modela relaciones simétricas pero no puede capturar antisimetría ni relaciones inversas. |
| [47:31](https://www.youtube.com/watch?v=isI_TUMoP60&t=2851s) | **DistMult: límites en composición e hiperplanos** | Argumento geométrico con hiperplanos que muestra por qué DistMult no puede expresar la transitividad entre relaciones, aunque en algunos grafos funcione muy bien. |
| [51:47](https://www.youtube.com/watch?v=isI_TUMoP60&t=3107s) | **Pregunta: función de scoring y composición** | Discusión sobre cómo la elección de la función de scoring habilita o limita propiedades como la composición, y sobre el compromiso entre métodos. |
| [53:20](https://www.youtube.com/watch?v=isI_TUMoP60&t=3200s) | **Escalabilidad del enfoque transductivo** | Se discuten las limitaciones de aprender un embedding por entidad en grafos masivos y se recomienda PyTorch-BigGraph de Facebook para escalar. |
| [55:58](https://www.youtube.com/watch?v=isI_TUMoP60&t=3358s) | **ComplEx: embeddings complejos y conjugado** | Introduce ComplEx con embeddings en el espacio complejo y un score que toma la parte real de h · r · conjugado(t). |
| [58:07](https://www.youtube.com/watch?v=isI_TUMoP60&t=3487s) | **ComplEx: qué relaciones modela y cuáles no** | Se muestra que ComplEx captura antisimetría, simetría e inversas gracias al conjugado, pero no puede modelar composición ni relaciones 1-a-N. |
| [1:02:19](https://www.youtube.com/watch?v=isI_TUMoP60&t=3739s) | **Resumen comparativo de los cuatro métodos** | Tabla comparativa de cómo cada método define embeddings, distancia o score y qué patrones modela, con una pregunta sobre la antisimetría en ComplEx. |
| [1:04:57](https://www.youtube.com/watch?v=isI_TUMoP60&t=3897s) | **Consejos prácticos: elegir método según el grafo** | Cada knowledge graph tiene patrones de relación distintos, así que conviene analizarlos y empezar con TransE por su simplicidad antes de probar modelos más complejos como RotatE. |
| [1:06:36](https://www.youtube.com/watch?v=isI_TUMoP60&t=3996s) | **Cierre: KGs como scaffold para GNNs** | Repaso de la clase y uso de un knowledge graph como base para conectar datos externos, como pacientes en biomedicina, mediante GNNs, con adelanto de la próxima clase sobre consultas lógicas multi-salto. |
