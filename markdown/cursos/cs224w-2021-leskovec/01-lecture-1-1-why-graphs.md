# Lecture 1.1 - Why Graphs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 1 de 47 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=JAB_plj2rbA)

## Resumen

Jure Leskovec presenta CS224W y explica por qué modelar datos como grafos (nodos y relaciones) permite construir modelos más precisos que tratar los datos como puntos aislados. Muestra ejemplos de dominios naturalmente relacionales, las limitaciones de las redes neuronales tradicionales para grafos, la idea de representation learning y el temario y la logística del curso.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** grafos como lenguaje de entidades y relaciones, grafos naturales (redes sociales, biológicas, computacionales), estructura relacional, limitaciones de deep learning para grafos (sin localidad espacial ni orden fijo), representation learning, feature engineering, embeddings de nodos, enlaces y grafos, predicción a nivel de nodo, enlace o grafo, graph neural networks (GNNs), knowledge graphs, modelos generativos para grafos, temario de 10 semanas y 20 clases

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JAB_plj2rbA) | **Bienvenida e introducción al curso** | El instructor se presenta y anuncia que la primera clase busca motivar el uso de machine learning sobre datos con estructura de grafo. |
| [00:37](https://www.youtube.com/watch?v=JAB_plj2rbA&t=37s) | **Grafos como lenguaje para entidades y relaciones** | Se explica que modelar un dominio como red de entidades conectadas permite capturar mejor los fenómenos subyacentes que tratar los datos como puntos aislados. |
| [01:10](https://www.youtube.com/watch?v=JAB_plj2rbA&t=70s) | **Ejemplos de dominios representables como grafos** | Se enumeran ejemplos como redes de computadoras, vías de enfermedades, redes sociales, redes neuronales del cerebro, scene graphs, código, moléculas y formas 3D. |
| [03:21](https://www.youtube.com/watch?v=JAB_plj2rbA&t=201s) | **Grafos naturales frente a datos relacionales** | Se distinguen dos tipos de datos: redes que son grafos por naturaleza (sociales, biomédicas, financieras) y dominios con estructura relacional que se modelan como grafos (conocimiento, similitud entre datos, física de partículas). |
| [05:28](https://www.youtube.com/watch?v=JAB_plj2rbA&t=328s) | **Limitaciones del deep learning actual con grafos** | Se explica que las herramientas actuales están pensadas para secuencias y grillas con localidad espacial, mientras que los grafos tienen tamaño arbitrario, topología compleja y no tienen orden fijo de nodos. |
| [07:34](https://www.youtube.com/watch?v=JAB_plj2rbA&t=454s) | **Redes neuronales end-to-end sobre grafos** | Se plantea diseñar redes que reciban un grafo como entrada y predigan a nivel de nodo, de enlace o de grafo completo, sin ingeniería manual de features. |
| [08:38](https://www.youtube.com/watch?v=JAB_plj2rbA&t=518s) | **Representation learning frente al feature engineering** | Se introduce el representation learning como aprendizaje automático de embeddings d-dimensionales donde los nodos parecidos quedan cerca en el espacio vectorial. |
| [09:42](https://www.youtube.com/watch?v=JAB_plj2rbA&t=582s) | **Temario: métodos clásicos, embeddings y GNNs** | Se repasa el contenido del curso: graphlets y graph kernels, DeepWalk y Node2Vec, GNNs como GCN, GraphSAGE y GAT, expresividad, escalado, grafos heterogéneos, knowledge graphs y modelos generativos. |
| [11:15](https://www.youtube.com/watch?v=JAB_plj2rbA&t=675s) | **Logística: 10 semanas y 20 clases** | Se indica que el curso dura 10 semanas hasta mediados de marzo, con 20 clases, y que el foco principal son las graph neural networks y el representation learning en grafos. |
