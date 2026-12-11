# Directions to Explore

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 48 de 63 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=OZ1inhh7AgA)

## Resumen

Bill MacCartney analiza un modelo lineal de extracción de relaciones (relation extraction) con features de bag of words, abriéndolo para ver qué aprendió mediante los pesos, las predicciones sobre nuevas triples y el error analysis. Muestra patrones engañosos del corpus, como listas geográficas, casi duplicados y la ambigüedad del apóstrofe s. Cierra con ideas para mejorar las features y el tipo de modelo en la tarea y el bake off.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Relation extraction, Bag of words featurizer, Regresión logística, Pesos de features positivos y negativos, Inspección de pesos del modelo, Descubrimiento de nuevas triples, Probabilidad asignada por el modelo, Error analysis, Near duplicates en el corpus, Ambigüedad del apóstrofe s, Word embeddings (GloVe), LSTM y BERT

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=OZ1inhh7AgA) | **Inspección de pesos por relación** | Se abre el modelo mirando los pesos de las features y se explican ejemplos como author, film performance y adjoins, con el caso de las listas geográficas. |
| [04:50](https://www.youtube.com/watch?v=OZ1inhh7AgA&t=290s) | **Método para descubrir nuevas triples** | Se explica cómo find_new_relation_instances genera pares candidatos fuera de la KB y los ordena por la probabilidad del modelo. |
| [06:25](https://www.youtube.com/watch?v=OZ1inhh7AgA&t=385s) | **Resultados malos para la relación adjoins** | Las predicciones de adjoins con probabilidad 1.0 son mayormente de contains, y la simetría aparente se debe al featurizador, no a que el modelo entienda la relación. |
| [08:28](https://www.youtube.com/watch?v=OZ1inhh7AgA&t=508s) | **Resultados para author y capital** | Author y capital dan predicciones correctas pero con el orden de los argumentos invertido, porque el bag of words ignora el orden. |
| [10:03](https://www.youtube.com/watch?v=OZ1inhh7AgA&t=603s) | **Resultados mixtos para worked_at** | Algunas predicciones de worked_at son razonables, como Stan Lee y Marvel Comics, pero la mayoría son absurdas. |
| [10:36](https://www.youtube.com/watch?v=OZ1inhh7AgA&t=636s) | **Casos Chevrolet-Durant y near duplicates** | Los 12 ejemplos del par Lewis Chevrolet y William Durant casi no difieren, y la palabra founder con peso alto empuja la predicción de worked_at. |
| [12:43](https://www.youtube.com/watch?v=OZ1inhh7AgA&t=763s) | **Peso de la palabra founder en worked_at** | Se inspecciona el peso 2.05 asignado a founder en el modelo de worked_at, que es una de las features más grandes. |
| [14:19](https://www.youtube.com/watch?v=OZ1inhh7AgA&t=859s) | **Ambigüedad del apóstrofe s en Homer e Iliad** | El apóstrofe s domina el contexto entre Homer e Iliad (51 ocurrencias, peso 0.58) y genera confusión entre author y worked_at. |
| [17:26](https://www.youtube.com/watch?v=OZ1inhh7AgA&t=1046s) | **Valor del error analysis y arranque de la tarea** | Se destaca el error analysis como parte indispensable del desarrollo y se presenta la tarea y el bake off para mejorar el baseline. |
| [17:59](https://www.youtube.com/watch?v=OZ1inhh7AgA&t=1079s) | **Ideas para enriquecer las features** | Se proponen word embeddings como GloVe, bag of words direccional, n-gramas, POS tags, WordNet, features sintácticas, tipos de entidad y contexto izquierdo y derecho. |
| [19:02](https://www.youtube.com/watch?v=OZ1inhh7AgA&t=1142s) | **Alternativas al modelo lineal** | Se mencionan SVM, redes feed-forward, LSTM y BERT como reemplazos de la regresión logística, con la advertencia de que hay poco dato de entrenamiento para BERT. |
