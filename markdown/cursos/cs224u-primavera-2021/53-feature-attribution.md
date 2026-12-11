# Feature Attribution

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 53 de 63 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=RFE6xdfJvag)

## Resumen

La clase presenta los métodos de atribución de features para entender por qué un modelo hace cada predicción, con foco en integrated gradients y en la librería Captum. Se comparan con el baseline input×gradiente, se muestran ejemplos de análisis de errores sobre SST con bag of words y con un modelo tipo RoBERTa, y se cierra con pruebas de desafío sintácticas.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** Feature attribution, Captum, Integrated gradients, Input×gradient, Axioma de sensibilidad, Axioma de invarianza de implementación, Baseline de ceros, Análisis de errores con atribuciones, Bag of words, Modelos tipo BERT y capas de embedding, Visualización de atribuciones por token, Ejemplos de desafío (adversariales)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RFE6xdfJvag) | **Motivación del análisis de atribución de features** | Se plantea por qué el modelo predice lo que predice y para qué sirve entenderlo: sistematicidad, robustez, sesgos y vulnerabilidades. |
| [01:39](https://www.youtube.com/watch?v=RFE6xdfJvag&t=99s) | **Captum y el marco de Sundararajan et al.** | Se presenta la librería Captum, el notebook del curso y el paper que introdujo integrated gradients. |
| [02:10](https://www.youtube.com/watch?v=RFE6xdfJvag&t=130s) | **Axiomas de sensibilidad e invarianza de implementación** | Se explican los dos axiomas que guían la discusión y se ilustra la sensibilidad con un ejemplo de entrada de tres dimensiones. |
| [03:12](https://www.youtube.com/watch?v=RFE6xdfJvag&t=192s) | **Baseline input×gradient y su definición** | Se define input×gradient como el producto del gradiente por el valor de la feature, con dos implementaciones en PyTorch y Captum. |
| [03:45](https://www.youtube.com/watch?v=RFE6xdfJvag&t=225s) | **Experimento sintético con input×gradient** | Se muestra el método sobre un problema de clasificación sintético con TorchShallowNeuralClassifier y se compara usar gradientes respecto de etiquetas o de predicciones. |
| [04:48](https://www.youtube.com/watch?v=RFE6xdfJvag&t=288s) | **Falla de sensibilidad de input×gradient** | Con el modelo ReLU del paper, input×gradient da atribución cero para entradas con predicciones distintas, lo que muestra su debilidad. |
| [05:51](https://www.youtube.com/watch?v=RFE6xdfJvag&t=351s) | **Intuición y cálculo de integrated gradients** | Se explica interpolar entre el baseline de ceros y la entrada, promediar los gradientes y reescalar el resultado. |
| [07:23](https://www.youtube.com/watch?v=RFE6xdfJvag&t=443s) | **Integrated gradients cumple la sensibilidad** | Se muestra que, en el mismo ejemplo ReLU, integrated gradients asigna atribución distinta de cero a la entrada 2, cumpliendo el axioma. |
| [08:27](https://www.youtube.com/watch?v=RFE6xdfJvag&t=507s) | **Experimento SST con bag of words y feed-forward** | Se arma un experimento sobre Stanford Sentiment Treebank con bag of words sin stop words y se configura integrated gradients sobre el modelo. |
| [09:28](https://www.youtube.com/watch?v=RFE6xdfJvag&t=568s) | **Análisis de errores con atribuciones a predicciones** | Se buscan casos neutral predichos como positive y se ve que el modelo usa puntuación y la palabra 'best' sin entender el contexto. |
| [10:30](https://www.youtube.com/watch?v=RFE6xdfJvag&t=630s) | **Capas objetivo en modelos tipo BERT** | Se describe qué capas de un BERT pueden usarse como objetivo de integrated gradients y se carga un RoBERTa de sentimiento desde HuggingFace. |
| [11:02](https://www.youtube.com/watch?v=RFE6xdfJvag&t=662s) | **Setup de RoBERTa y atribución sobre embeddings** | Se codifican el ejemplo y el baseline, se define un forward personalizado y se calcula la atribución sobre la capa de embedding. |
| [12:36](https://www.youtube.com/watch?v=RFE6xdfJvag&t=756s) | **Compresión de atribuciones por token subword** | Se reducen los vectores de 6 por 768 sumándolos y normalizándolos con z-score para obtener una atribución por subword. |
| [13:39](https://www.youtube.com/watch?v=RFE6xdfJvag&t=819s) | **Visualización de atribuciones en el ejemplo 'illuminating'** | Se muestra la tabla de visualización con colores por token y se interpreta que la predicción positiva depende de 'illuminating' y del signo de exclamación. |
| [14:10](https://www.youtube.com/watch?v=RFE6xdfJvag&t=850s) | **Desafío con 'right' y 'wrong' en el análisis** | Se prueban frases con cambios de sentido y se verifica que el modelo predice correctamente y atribuye a las piezas relevantes. |
| [14:42](https://www.youtube.com/watch?v=RFE6xdfJvag&t=882s) | **Variaciones sintácticas y casos con 'stellar' e 'incorrect'** | Se verifica si el modelo depende de la posición de las palabras y aparece un caso fallido donde predice neutral con atribuciones dudosas. |
| [15:13](https://www.youtube.com/watch?v=RFE6xdfJvag&t=913s) | **Conclusión: atribución combinada con ejemplos de desafío** | Se resume que combinar feature attribution con ejemplos de desafío permite medir qué tan sistemáticas son las predicciones del modelo. |
