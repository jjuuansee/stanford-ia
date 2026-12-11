# Stanford Sentiment Treebank | Stanford CS224U Natural Language Understanding | Spring 2021

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 14 de 63 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=DxnXVbHGeBg)

## Resumen

Christopher Potts presenta el Stanford Sentiment Treebank (SST), un corpus de oraciones de reseñas de películas de Rotten Tomatoes con etiquetas de sentimiento para cada subconstituyente del árbol sintáctico. Explica por qué estas anotaciones son útiles para entrenar modelos, cómo se pasa de cinco niveles a una formulación ternaria o binaria, y qué opciones hay para entrenar solo con oraciones completas o con todos los nodos.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Stanford Sentiment Treebank (SST), Análisis de sentimiento supervisado, Anotación por subconstituyentes, Parse sintáctico (constituency parse), Etiquetas de 5 niveles (0 a 4), Clasificación ternaria, Clasificación binaria, Evaluación a nivel root vs. all nodes, Composicionalidad del sentimiento, Crowdsourcing de etiquetas, Deduplicación de ejemplos, Costo computacional del entrenamiento

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=DxnXVbHGeBg) | **Presentación general del corpus SST** | Potts ubica el SST como parte de una serie sobre análisis de sentimiento supervisado, menciona el paper de Socher et al. 2013 y el sitio con código, datos y API. |
| [00:34](https://www.youtube.com/watch?v=DxnXVbHGeBg&t=34s) | **Origen de las oraciones y anotación por subconstituyentes** | Explica que las oraciones vienen de Pang y Lee (2005) y que el SST amplía el corpus etiquetando, con crowdsourcing, todos los subconstituyentes según un parse sintáctico. |
| [01:05](https://www.youtube.com/watch?v=DxnXVbHGeBg&t=65s) | **Etiquetas de 5 niveles obtenidas de sliders** | Describe cómo las respuestas de los trabajadores en sliders se agregan en cinco etiquetas y cómo luego se colapsan a una formulación más simple. |
| [01:37](https://www.youtube.com/watch?v=DxnXVbHGeBg&t=97s) | **Ejemplo de árbol con etiquetas en 'NLU is enlightening'** | Muestra un parse constituyente con etiquetas por palabra y por frase, y cómo 'is enlightening' resulta positivo aunque 'NLU' sea neutral. |
| [02:40](https://www.youtube.com/watch?v=DxnXVbHGeBg&t=160s) | **Composición del sentimiento en casos difíciles** | Analiza ejemplos como 'they said it would be great' y 'they were wrong' para mostrar que el modelo capta cómo el sentimiento se desplaza o se impone por la cláusula final. |
| [03:43](https://www.youtube.com/watch?v=DxnXVbHGeBg&t=223s) | **Formulaciones de 5 clases, ternaria y binaria** | Discute los problemas de la escala de 5 niveles (no es totalmente ordenada, no da crédito parcial) y justifica la formulación ternaria por sobre la binaria, que descarta datos y fuerza una polaridad. |
| [05:48](https://www.youtube.com/watch?v=DxnXVbHGeBg&t=348s) | **Tareas root y all nodes, y protocolo de evaluación** | Diferencia evaluar solo la predicción en la raíz de evaluar todos los nodos, y fija que dev y test se hacen sobre oraciones completas con etiquetas ternarias. |
| [06:49](https://www.youtube.com/watch?v=DxnXVbHGeBg&t=409s) | **Entrenamiento con subconstituyentes, duplicados y cierre** | Explica que por defecto se entrena solo con oraciones completas, que entrenar con subconstituyentes da más ejemplos y costo computacional, y cierra recomendando el notebook enlazado. |
