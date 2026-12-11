# Lecture 6 – Sentiment Analysis 2

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 6 de 15 · 1 h 03 min · [Ver en YouTube](https://www.youtube.com/watch?v=6-4pJt1M18s)

## Resumen

La clase arranca con anuncios sobre el bake-off y proyectos, y una charla de Moritz Sudhof que muestra cómo usar métodos de espacio vectorial para analizar encuestas políticas. Después retoma el análisis de sentimiento sobre el Stanford Sentiment Treebank: hyperparameter search, tests de comparación de clasificadores, features basadas en árboles y modelos neuronales como RNN y tree-structured networks. Cierra con las consignas del homework y del bake-off.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Análisis de sentimiento, Stanford Sentiment Treebank, Hyperparameter search, Grid search con cross-validation, Test de Wilcoxon signed-rank, Test de McNemar, Bag of bigrams y features de frases, Alcance de la negación en árboles, Selección de features y correlación, Embeddings combinados (suma, promedio), RNN y LSTM, Tree-structured networks

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6-4pJt1M18s) | **Anuncios sobre bake-off, datasets y proyectos** | Se comentan los envíos al bake-off, dos oportunidades de proyecto (datos de Gridspace y el proyecto de Vinay Chaudhri) y se presenta a Moritz Sudhof. |
| [03:16](https://www.youtube.com/watch?v=6-4pJt1M18s&t=196s) | **Encuestas políticas y análisis de opiniones** | Moritz describe el trabajo con datos de encuestas electorales y cómo entender por qué los votantes apoyan a un candidato. |
| [09:39](https://www.youtube.com/watch?v=6-4pJt1M18s&t=579s) | **VSM como punto de partida y preguntas de la audiencia** | Se argumenta que el código de vector space models es una buena primera herramienta para datasets nuevos, y se responde sobre la confiabilidad de las respuestas de encuestas, el estilo y el rendimiento de GloVe frente a PMI. |
| [12:52](https://www.youtube.com/watch?v=6-4pJt1M18s&t=772s) | **Repaso del framework de sst.py** | Se resume la unidad anterior: el flujo de sst_experiment, las feature functions sobre árboles, los model wrappers y el uso de dict vectorizers. |
| [16:36](https://www.youtube.com/watch?v=6-4pJt1M18s&t=996s) | **Motivación de la búsqueda de hiperparámetros** | Se distingue entre parámetros e hiperparámetros y se explica por qué cada modelo debe evaluarse con sus mejores configuraciones para evitar selección oportunista. |
| [22:55](https://www.youtube.com/watch?v=6-4pJt1M18s&t=1375s) | **Grid search con cross-validation en scikit-learn** | Se muestra cómo definir un param grid para logistic regression (C, tipo de regularización) y ejecutar fit_classifier_with_cross_validation. |
| [26:04](https://www.youtube.com/watch?v=6-4pJt1M18s&t=1564s) | **Comparación de clasificadores: Wilcoxon y McNemar** | Se explica cuándo usar el test de Wilcoxon sobre corridas repetidas, cuándo McNemar con una sola corrida y cómo interpretar la significancia práctica. |
| [31:51](https://www.youtube.com/watch?v=6-4pJt1M18s&t=1911s) | **Feature functions: bigramas, frases y negación** | Se presentan bag of bigrams, features de frases a partir de los árboles, el alcance de la negación y otras ideas como hedges, thwarted expectations e hipérbole. |
| [38:16](https://www.youtube.com/watch?v=6-4pJt1M18s&t=2296s) | **Selección de features y riesgo de correlaciones** | Se advierte que evaluar features por separado con chi-cuadrado puede sobrestimar algunas, y se discute el uso de PCA y ablation en el contexto del modelo completo. |
| [42:26](https://www.youtube.com/watch?v=6-4pJt1M18s&t=2546s) | **Embeddings como features: combinación por suma** | Se propone representar cada oración sumando o promediando sus vectores de GloVe como entrada densa de 50 a 300 dimensiones para un clasificador. |
| [47:47](https://www.youtube.com/watch?v=6-4pJt1M18s&t=2867s) | **RNN y LSTM para clasificar sentimiento** | Se describe el RNN que procesa la secuencia de embeddings, por qué captura el contexto como la negación y por qué se usan LSTM para secuencias largas. |
| [54:40](https://www.youtube.com/watch?v=6-4pJt1M18s&t=3280s) | **Tree-structured networks sobre el SST** | Se explica cómo combinar recursivamente los nodos hijos hasta la raíz, las variantes de Socher et al. y Tai et al., y la supervisión en los subárboles. |
| [1:00:08](https://www.youtube.com/watch?v=6-4pJt1M18s&t=3608s) | **Consignas del homework y del bake-off** | Se describen las tres partes del homework (sentiment words, vector summing y sistema personalizado), la evaluación en ternary class con dev y test, y el informe informal que deben entregar. |
