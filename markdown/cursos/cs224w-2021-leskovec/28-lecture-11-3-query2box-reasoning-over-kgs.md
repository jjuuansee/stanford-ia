# Lecture 11.3 - Query2box: Reasoning over KGs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 28 de 47 · 38 min · [Ver en YouTube](https://www.youtube.com/watch?v=Nt66M2OsbCw)

## Resumen

La clase presenta Query2box, un método para responder consultas lógicas complejas sobre knowledge graphs incompletos usando box embeddings: entidades como puntos, relaciones como proyecciones de cajas y conjunciones como intersecciones de cajas. Explica cómo manejar uniones (OR) mediante forma normal disjuntiva, cómo entrenar el modelo con muestreo de consultas y cierra con un ejemplo visual en FB15k.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** box embeddings, razonamiento sobre knowledge graphs, operador de proyección, intersección de cajas, operador de intersección aprendido, consultas AND-OR, forma normal disjuntiva (DNF), distancia caja-punto, backward walking, negative sampling, TransE, FB15k

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Nt66M2OsbCw) | **Motivación y box embeddings para consultas complejas** | Se plantea la necesidad de responder consultas con conjunciones sobre grafos y se introduce la idea de representar conjuntos de entidades como cajas, cuya intersección sigue siendo una caja. |
| [03:44](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=224s) | **Entidades, relaciones e intersección como operadores** | Se define qué se aprende: entidades como cajas de volumen cero, relaciones como vectores que mueven y expanden cajas, y un operador de intersección con parámetros propios. |
| [05:22](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=322s) | **Operador de proyección y ejemplo ESR2** | Se explica el operador de proyección por relación que desplaza el centro y cambia el offset de la caja, ilustrado con la consulta de fármacos asociados a ESR2 y a shortness of breath. |
| [08:01](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=481s) | **Diseño aprendido del operador de intersección** | El centro de la intersección se calcula como suma ponderada de los centros de entrada con softmax, y el offset como el mínimo de los offsets pasado por una función aprendida con sigmoid para asegurar que la caja se achique. |
| [12:11](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=731s) | **Distancia entre caja y punto** | Se define una distancia caja-punto que penaliza menos los puntos dentro de la caja que los de afuera, mediante un factor alpha menor que uno, para tolerar ruido e inconsistencias en el grafo. |
| [14:15](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=855s) | **Uniones (OR) y límite de dimensionalidad** | Se muestra que embeber uniones arbitrarias en espacios de baja dimensión no es posible: con M respuestas no solapadas hacen falta dimensiones del orden de M, lo que resulta inviable en grafos de miles de entidades. |
| [19:36](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=1176s) | **Forma normal disjuntiva y distancia mínima** | Se reescribe la consulta como disjunción de consultas conjuntivas para aplicar la unión al final, con la distancia mínima entre las cajas como score, y se resume el pipeline de inferencia. |
| [24:18](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=1458s) | **Entrenamiento con respuestas y no respuestas** | El modelo se entrena como una tarea tipo knowledge graph completion: se maximiza el score de una respuesta y se minimiza el de una no respuesta, usando una pérdida con sigmoid y consultas de distintas estructuras. |
| [28:07](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=1687s) | **Muestreo de consultas por backward walking** | Se generan consultas de entrenamiento partiendo de una entidad respuesta y caminando hacia atrás por el grafo, cuidando que la consulta tenga respuestas y que los negativos no lo sean. |
| [30:50](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=1850s) | **Ejemplo en FB15k: instrumentos de cuerda** | Se presenta la consulta de músicos masculinos que tocan instrumentos de cuerda sobre FB15k, proyectando los embeddings a dos dimensiones para visualizar el plan de consulta y la caja de instrumentos de cuerda. |
| [33:59](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=2039s) | **Ejemplo en FB15k: músicos y hombres** | La caja de instrumentos de cuerda se transforma para cubrir a los músicos que los tocan, cerca del 98 % de los instrumentistas, y luego se construye la caja de todas las instancias de hombres, de unas 3.500 entidades. |
| [35:36](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=2136s) | **Resultado de la intersección en FB15k** | Se aplica la intersección entre la caja de músicos de cuerda y la de hombres, obteniendo unas 400 entidades que casi coinciden con la respuesta correcta. |
| [36:40](https://www.youtube.com/watch?v=Nt66M2OsbCw&t=2200s) | **Resumen y conclusiones** | Se repasa el enfoque de responder consultas como una tarea predictiva en el espacio de embeddings, con ventajas de escalabilidad y robustez, y el uso de proyecciones, intersecciones y DNF para las uniones. |
