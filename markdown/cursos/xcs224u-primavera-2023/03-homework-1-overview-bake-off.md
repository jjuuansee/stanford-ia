# Homework 1 · Overview: Bake Off

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 3 de 50 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=PzvvtyK0QOk)

## Resumen

Christopher Potts presenta la Tarea 1 del curso XCS224U (Stanford) y el bakeoff asociado: análisis de sentimiento multi-dominio con tres clases (positive, negative, neutral). Explica los recursos de datos (DynaSent R1 y R2, SST), las reglas de honestidad sobre los test sets, las tres subtareas de clasificadores lineales con scikit-learn, las subtareas de fine-tuning de BERT con Hugging Face, y cómo armar un sistema original y subirlo al leaderboard de Gradescope.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** análisis de sentimiento, clasificación ternaria, DynaSent, Stanford Sentiment Treebank, clasificadores lineales, bag of words, tokenización, fine-tuning de BERT, sistema original, bakeoff, test set y honor code, unit tests y autograder

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=PzvvtyK0QOk) | **Introducción y objetivos de la tarea** | Potts presenta el overview del Assignment 1 y el bakeoff, y explica el tipo de trabajo y de preguntas que se van a encontrar. |
| [00:36](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=36s) | **Material de apoyo y herramientas del curso** | Se recomienda revisar los materiales del sitio (Python, PyTorch, Jupyter, scikit-learn, Hugging Face y sentiment analysis) antes de empezar. |
| [01:40](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=100s) | **Tarea de sentimiento y recursos de datos** | Se define el problema como clasificación ternaria y se describen DynaSent Round 1, Round 2 y el SST como recursos de entrenamiento y desarrollo. |
| [03:11](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=191s) | **Bakeoff, test sets y honor code** | Se explica qué contiene el test del bakeoff, la regla de evaluar una sola vez sin selección de modelos sobre el test y la importancia de la integridad científica. |
| [04:16](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=256s) | **Carga de datos y distribución de etiquetas** | Se muestra cómo cargar los datasets con load_dataset de Hugging Face, reformatear el SST a tres etiquetas y ver la distribución de labels. |
| [04:48](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=288s) | **Estructura de la Pregunta 1: clasificadores lineales** | Se presenta el enfoque de modelos livianos con features dispersas tipo bag of words y el esquema de background más tareas. |
| [05:53](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=353s) | **Feature functions: unigrams_phi y tweetgrams_phi** | Se explica el feature function de ejemplo unigrams_phi y la tarea de escribir tweetgrams_phi usando el tokenizador de NLTK. |
| [06:57](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=417s) | **Unit tests y entrenamiento de modelos lineales** | Se insiste en usar los unit tests como guía y se describe la función train_linear_model y su uso en scikit-learn. |
| [09:04](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=544s) | **Evaluación de modelos lineales** | Se presenta assess_linear_model como herramienta para evaluar modelos entrenados y poder iterar sobre ellos. |
| [09:35](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=575s) | **Pregunta 2: tokenización y representaciones con BERT** | Se pasa a fine-tuning de BERT mini y se describen get_batch_token_ids y get_reps para entender tokenizers y representaciones. |
| [11:09](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=669s) | **Módulo BERTClassifier y classifier interface** | Se explica cómo completar __init__ y forward del nn.Module de clasificación, con la background de masking, y la interfaz de clasificador opcional. |
| [12:40](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=760s) | **Pregunta 3: sistema original y reglas** | Se define la consigna de crear un clasificador original, la prohibición de usar los test sets y la exigencia de originalidad, evaluada por la descripción y el esfuerzo creativo. |
| [14:15](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=855s) | **Celda del sistema original y envío al bakeoff** | Se explica cómo documentar el sistema entre los comentarios start y stop, generar la columna prediction y subir los archivos con los nombres exactos a Gradescope. |
| [16:18](https://www.youtube.com/watch?v=PzvvtyK0QOk&t=978s) | **Cierre: leaderboard y reporte final** | Se cuenta que los scores se revelan al final, el equipo hace un reporte de lo que funcionó y se invita a probar ideas ambiciosas. |
