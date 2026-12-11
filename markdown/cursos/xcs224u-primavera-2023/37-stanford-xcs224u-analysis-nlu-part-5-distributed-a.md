# Stanford XCS224U: Analysis NLU, Part 5: Distributed Alignment Search (DAS) & Conclusion I Spring 23

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 37 de 50 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=fSx1Vj0BZj0)

## Resumen

El video presenta Distributed Alignment Search (DAS), un método nuevo que extiende la abstracción causal aprendiendo una matriz de rotación para encontrar estructura interpretable en representaciones que no están en la base estándar. Se muestra con un ejemplo de conjunción booleana y resultados sobre tareas jerárquicas, lexical entailment y Alpaca (7B). Cierra con reflexiones sobre la necesidad de explicaciones causales e interpretables para LLMs instruct-trained y la posibilidad de que los modelos induzcan una semántica.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Distributed Alignment Search (DAS), Abstracción causal, Interchange intervention, Matriz de rotación aprendida, Base estándar vs. base no estándar, Búsqueda de alineaciones (alignment search), Conjunción booleana (ejemplo de juguete), Modelo causal vs. modelo neuronal, Contrafactuales, Entailment léxico y negación, Alpaca (7B), Explicabilidad causal vs. humana, Semántica inducida

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fSx1Vj0BZj0) | **Introducción a DAS y su lugar en la serie** | Se presenta el quinto y último screencast de la serie y se anuncia DAS como un método nuevo que supera limitaciones de la abstracción causal. |
| [00:36](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=36s) | **Limitaciones de la abstracción causal clásica** | Se señalan dos problemas: la búsqueda de alineaciones es astronómicamente costosa y el supuesto de trabajar en la base estándar puede ocultar estructura causal real. |
| [02:11](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=131s) | **Ejemplo de juguete: conjunción booleana** | Se introduce un modelo causal y una red neuronal que resuelven la conjunción booleana, como caso sencillo para ilustrar el método. |
| [02:43](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=163s) | **Alineación subóptima que parece correcta** | Se muestra una alineación intuitiva (V1 con H1 y V2 con H2) que es conductualmente perfecta pero no abstrae el modelo neuronal, porque el orden correcto es el inverso. |
| [03:44](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=224s) | **Intervención fallida que prueba la no abstracción** | Una interchange intervention produce salidas contrafactuales distintas en el modelo causal y en el neuronal, lo que demuestra que no hay relación de abstracción con esa alineación. |
| [04:50](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=290s) | **La rotación revela la alineación correcta** | Rotando H1 y H2 con una matriz adecuada, la red queda conductualmente perfecta y satisface la abstracción causal, lo que indica que la base estándar no era la correcta. |
| [05:53](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=353s) | **Cómo DAS aprende la matriz de rotación** | Se explica el procedimiento: se rotan las representaciones, se hacen intervenciones copiando algunas variables y se deshace la rotación, optimizando la matriz R con el modelo congelado. |
| [07:26](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=446s) | **DAS como mezcla de IIT y abstracción causal** | Se aclara que DAS combina técnicas tipo IIT con la abstracción causal clásica, manteniendo el modelo congelado para poder interpretarlo. |
| [07:57](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=477s) | **Hallazgos: jerarquía, entailment léxico y Alpaca** | Se resumen tres resultados: soluciones jerárquicas en una tarea de igualdad, un entailment léxico frágil que preserva identidades de ítems y un algoritmo numérico implementado en Alpaca de 7B. |
| [09:00](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=540s) | **Cierre: objetivos del campo y garantías analíticas** | Se conecta el análisis de modelos con objetivos como uso aprobado, corrección de sesgos y seguridad, argumentando que las garantías requieren entender causalmente los mecanismos. |
| [10:05](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=605s) | **Explicaciones causales e interpretables para humanos** | Se argumenta que no alcanza con explicaciones mecanicistas de bajo nivel; hacen falta explicaciones que las personas puedan interpretar para dar garantías de seguridad. |
| [10:38](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=638s) | **Escalar el análisis a LLMs instruct-trained** | Se plantea aplicar estos métodos a modelos grandes entrenados por instrucciones, que son los más relevantes hoy, y la necesidad de más innovación para explorar sin restricciones. |
| [11:09](https://www.youtube.com/watch?v=fSx1Vj0BZj0&t=669s) | **Semántica inducida y composicionalidad en modelos** | Se vincula la unidad anterior sobre COGS y reCOGS con la evidencia de que los modelos inducen una semántica, lo que podría dar garantías de comportamiento sistemático. |
