# Lecture 5 – Sentiment Analysis 1

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 5 de 15 · 1 h 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=O1Xh3H1uEYY)

## Resumen

La clase arranca con las instrucciones del Bake-off 1 y luego introduce el análisis de sentimiento como problema de NLU, con sus ambigüedades y decisiones de preprocesamiento (tokenización, stemming, POS tagging y marcado de negación). Después presenta el Stanford Sentiment Treebank y el framework sst.py para correr experimentos con feature functions, model wrappers y evaluación con macro F1.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** análisis de sentimiento, Stanford Sentiment Treebank, tokenización sensible a sentimiento, stemming (Porter, Lancaster, WordNet), part-of-speech tagging, marcado de negación con _NEG, clasificación ternaria, macro F1, feature functions, model wrappers, SST.experiment, DictVectorizer, léxicos de sentimiento, Bake-off (honor code)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=4s) | **Procedimiento para el Bake-off 1** | Se explican los pasos para descargar los datos de test, cargar los lectores nuevos en el notebook y correr la evaluación una sola vez respetando el honor code. |
| [04:15](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=255s) | **Plan de la unidad de sentiment y materiales** | Se presenta la organización de la unidad, los notebooks, el código del repo y las lecturas recomendadas como Socher et al., Pang y Lee y Goldberg. |
| [08:30](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=510s) | **Sentiment como problema conceptual ambiguo** | A partir de ejemplos con perspectiva, ironía y frases neutrales, se muestra que definir polaridad es más difícil de lo que parece y que depende del contexto. |
| [13:44](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=824s) | **Dimensiones afectivas y usos del análisis** | Se discuten las emociones como espacio de muchas dimensiones y se plantea que el análisis de negocio debería responder el por qué, no solo medir positivo o negativo. |
| [16:28](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=988s) | **Tareas adyacentes a sentiment y preguntas** | Se listan problemas cercanos como hate speech, con papers y datasets asociados, y se responde una pregunta sobre análisis por aspectos en reseñas. |
| [18:34](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=1114s) | **Datasets y lexicones de sentimiento** | Se repasan datasets grandes de reseñas y redes sociales, y lexicones como Opinion Lexicon, SentiWordNet, MPQA, Harvard General Inquirer y LIWC. |
| [23:54](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=1434s) | **Tokenización sensible a sentimiento** | Se compara whitespace, Treebank y un tokenizador pensado para redes sociales, mostrando que preservar emoticones, hashtags y URLs mejora el desempeño de un clasificador. |
| [29:46](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=1786s) | **Stemming y pérdida de distinciones de sentimiento** | Se muestra que Porter y Lancaster colapsan palabras con polaridad distinta, mientras que el stemmer de WordNet es más preciso, y se concluye que stemming suele perjudicar en sentiment. |
| [33:20](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=2000s) | **Part-of-speech tagging y ambigüedad léxica** | Se argumenta que el POS tag ayuda a distinguir algunas palabras, pero que muchas diferencias de sentimiento no se resuelven solo con la categoría gramatical. |
| [38:05](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=2285s) | **Marcado de negación con _NEG** | Se explica el heurístico que marca con _NEG los tokens después de una negación hasta un signo de puntuación, y se muestra con resultados que mejora el clasificador en todos los tamaños de entrenamiento. |
| [41:47](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=2507s) | **Stanford Sentiment Treebank: construcción del corpus** | Se presenta el SST como corpus de oraciones de reseñas con etiquetas crowdsourced para cada subárbol, y se muestran predicciones del modelo sobre frases de ejemplo. |
| [46:33](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=2793s) | **Formulaciones del problema: 5 clases, ternaria y binaria** | Se comparan las versiones de cinco clases, ternaria y binaria del SST, y se justifica usar la ternaria para el homework y el bake-off, además de discutir etiquetas multidimensionales. |
| [51:18](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=3078s) | **sst.py: lectores y objetos Tree** | Se muestran los lectores con el argumento class_func y cómo manipular árboles NLTK con label, subtrees y hijos izquierdo y derecho. |
| [54:39](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=3279s) | **Feature functions y model wrappers** | Se define una feature function de bag of words sobre las hojas del árbol y un wrapper de regresión logística que ajusta el modelo sobre pares X, y. |
| [57:51](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=3471s) | **SST.experiment y el uso de macro F1** | Se muestra cómo SST.experiment entrena y evalúa con pocas líneas de código, y por qué se prioriza el macro F1 frente a accuracy o micro F1 dado el desbalance de clases. |
| [1:00:35](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=3635s) | **Información guardada por el experimento** | Se explica que el objeto devuelto conserva modelo, feature function, datos de entrenamiento y evaluación, predicciones y métricas, para facilitar el análisis de errores. |
| [1:02:42](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=3762s) | **DictVectorizer: de diccionarios a matrices** | Se ilustra cómo DictVectorizer convierte diccionarios de features en matrices alineadas, y por qué transform en test descarta features no vistas en entrenamiento en lugar de crear columnas nuevas. |
| [1:07:34](https://www.youtube.com/watch?v=O1Xh3H1uEYY&t=4054s) | **Cierre: homework 2 y reglas del bake-off 2** | Se resumen las tres preguntas del homework 2, la estructura de la tarea con baselines y las reglas del bake-off 2 sobre sistemas originales y evaluación en el set de dev. |
