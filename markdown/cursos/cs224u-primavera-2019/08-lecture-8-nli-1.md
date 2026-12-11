# Lecture 8 – NLI 1

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 8 de 15 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=M_VPUF9ResU)

## Resumen

La clase repasa los resultados del bake-off 3 de análisis de sentimiento y sus enfoques ganadores, con BERT como protagonista. Después presenta la tarea 4 (entailment a nivel de palabras) y el tema de Natural Language Inference (NLI), con los datasets SNLI y MultiNLI, baselines con features y el framework de experimentos del curso.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** Macro F1, Fine-tuning de BERT, Natural Language Inference (NLI), Entailment a nivel de palabras, Particiones edge_disjoint vs word_disjoint, GloVe embeddings, Hypothesis-only baseline, SNLI, MultiNLI, Natural logic, Feature functions (word overlap, cross-product, WordNet), Dropout

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=M_VPUF9ResU) | **Repaso de resultados del bake-off de sentimiento** | Se revisan la métrica Macro F1, la distribución de puntajes del bake-off y qué tokens distinguen a los mejores sistemas. |
| [02:10](https://www.youtube.com/watch?v=M_VPUF9ResU&t=130s) | **Equipos ganadores y enfoques basados en BERT** | Se presentan los equipos 13, 51 y 9, sus preprocesamientos, el fine-tuning de BERT y el uso de una formulación seq2seq. |
| [05:51](https://www.youtube.com/watch?v=M_VPUF9ResU&t=351s) | **Comparación con el bake-off del año pasado y feature engineering** | Se contrastan los sistemas ganadores del año anterior, basados en features manuales y logistic regression, con el predominio actual de representaciones preentrenadas. |
| [06:54](https://www.youtube.com/watch?v=M_VPUF9ResU&t=414s) | **Preguntas sobre los sistemas top y la implementación de BERT** | Se discute si los dos primeros equipos usaron sistemas muy parecidos y cómo se ajustaron las capas finales del modelo BERT. |
| [08:31](https://www.youtube.com/watch?v=M_VPUF9ResU&t=511s) | **Logística: créditos de AWS, bake-off 3 y tutorial** | Se anuncian los códigos de AWS para el equipo ganador, la publicación del bake-off 3 y el tutorial de PyTorch y numpy. |
| [10:08](https://www.youtube.com/watch?v=M_VPUF9ResU&t=608s) | **Tarea 4 y bake-off 4: entailment a nivel de palabras** | Se presenta la tarea como una versión reducida de NLI, con pares de palabras, embeddings y decisiones de representación y modelo. |
| [13:20](https://www.youtube.com/watch?v=M_VPUF9ResU&t=800s) | **Particiones edge_disjoint y word_disjoint** | Se explica por qué word_disjoint es más difícil y por qué los embeddings aleatorios fallan en esa condición pero GloVe funciona. |
| [15:59](https://www.youtube.com/watch?v=M_VPUF9ResU&t=959s) | **Baseline con GloVe y concatenación; consignas de la tarea** | Se muestra el baseline con GloVe, concatenación y TorchShallowNeuralClassifier, y se listan las extensiones pedidas: hypothesis-only, otras combinaciones y dropout. |
| [17:33](https://www.youtube.com/watch?v=M_VPUF9ResU&t=1053s) | **Hypothesis-only baseline y regularización con dropout** | Se explica por qué el baseline con solo la hipótesis es fuerte, se propone explorar otras combinaciones de vectores y se introduce dropout como regularización. |
| [21:18](https://www.youtube.com/watch?v=M_VPUF9ResU&t=1278s) | **Panorama de NLI y su historia (RTE, SNLI)** | Se motiva NLI como problema central de NLU, se cuenta cómo pasó de RTE a NLI y cómo Sam Bowman creó SNLI. |
| [24:31](https://www.youtube.com/watch?v=M_VPUF9ResU&t=1471s) | **Plan de la clase y lecturas recomendadas** | Se describe el recorrido de la semana (features, modelos secuenciales, atención, error analysis) y las lecturas centrales como Bowman 2015 y Rocktäschel. |
| [27:11](https://www.youtube.com/watch?v=M_VPUF9ResU&t=1631s) | **Ejemplos de NLI y ambigüedad de las etiquetas** | Se analizan ejemplos como turtle/linguist y Mitsubishi, y la tensión entre lógica estricta y razonamiento de sentido común. |
| [36:09](https://www.youtube.com/watch?v=M_VPUF9ResU&t=2169s) | **NLI como tarea genérica según Dagan** | Se presenta la idea de que NLI sirve para reducir paráfrasis, resumen, recuperación y QA a un único problema de inferencia. |
| [39:28](https://www.youtube.com/watch?v=M_VPUF9ResU&t=2368s) | **Paisaje de enfoques: lógica, natural logic y deep learning** | Se compara la fidelidad y la escalabilidad de la lógica, la natural logic, los grafos semánticos y los modelos de deep learning desde 2015. |
| [42:07](https://www.youtube.com/watch?v=M_VPUF9ResU&t=2527s) | **Datasets de NLI y sus familias** | Se repasan FraCaS, SemEval, SNLI, MedNLI, XNLI, MultiNLI, SciTail y GLUE como ecosistema de datasets en formato similar. |
| [44:44](https://www.youtube.com/watch?v=M_VPUF9ResU&t=2684s) | **Por qué funciona el baseline de solo hipótesis** | Se argumenta que conceptos específicos tienden a ser premisas y conceptos generales hipótesis, por lo que el artefacto refleja una propiedad semántica real. |
| [48:23](https://www.youtube.com/watch?v=M_VPUF9ResU&t=2903s) | **SNLI: construcción, tamaño y criterios de etiquetado** | Se describe SNLI con captions de Flickr30K, hipótesis escritas por crowdworkers y ejemplos de contradicción y neutralidad según el mismo evento. |
| [54:08](https://www.youtube.com/watch?v=M_VPUF9ResU&t=3248s) | **MultiNLI, captions, anotaciones y lectura de datasets** | Se presentan los géneros de MultiNLI con evaluación fuera de dominio, las limitaciones de las captions, las anotaciones lingüísticas y el código para leer los datos. |
| [59:31](https://www.youtube.com/watch?v=M_VPUF9ResU&t=3571s) | **Baselines de features: word overlap y cross-product** | Se definen dos feature functions clásicas, con overlap de palabras y producto cruzado, y se comparan sus tamaños de espacio de features. |
| [1:01:43](https://www.youtube.com/watch?v=M_VPUF9ResU&t=3703s) | **Features desde WordNet y otras ideas de ingeniería** | Se muestran features de hiperónimos e hipónimos con WordNet y otras ideas como diferencias de palabras, negación, cuantificadores y entidades nombradas. |
| [1:04:53](https://www.youtube.com/watch?v=M_VPUF9ResU&t=3893s) | **Framework de experimentos y muestreo de datos** | Se explica el uso del framework con readers, sample_percentage para desarrollar sobre subconjuntos y la estructura del experimento. |
| [1:07:01](https://www.youtube.com/watch?v=M_VPUF9ResU&t=4021s) | **Selección de hiperparámetros en subconjuntos y con pocas iteraciones** | Se comparan dos estrategias para ajustar la regularización: usar un subconjunto de datos o pocas iteraciones, con sus supuestos y costos. |
| [1:11:44](https://www.youtube.com/watch?v=M_VPUF9ResU&t=4304s) | **Baseline de solo hipótesis y cierre de la clase** | Se corre el baseline hypothesis-only con un DummyClassifier de referencia, se discute cómo definirlo para distintos modelos y se anuncia la próxima clase. |
