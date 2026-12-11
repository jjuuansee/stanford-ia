# Contextual Word Representations, Part 1: Guiding Ideas

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 4 de 50 · 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=FEFeeRONEdw)

## Resumen

El profesor Chris Potts presenta la introducción a la unidad de representaciones contextuales de palabras. Repasa la evolución desde vectores dispersos y estáticos hasta modelos como ELMo, BERT y GPT, y muestra con ejemplos lingüísticos por qué el significado de una palabra depende de su contexto. También cubre ideas clave como la atención, la tokenización por subpalabras, el positional encoding y el fine-tuning.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** representaciones contextuales, representaciones dispersas y features hechas a mano, distributional hypothesis, PMI y TF-IDF, reducción de dimensionalidad (PCA, SVD), polisemia según contexto, sesgo inductivo de la arquitectura, dot-product attention, tokenización por subpalabras (WordPiece), positional encoding, pretraining a gran escala, fine-tuning y in-context learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=FEFeeRONEdw) | **Introducción a la unidad de representaciones contextuales** | Chris Potts da la bienvenida y explica que el curso pasa directo a representaciones contextuales, sin dedicar semanas a vectores estáticos. |
| [00:36](https://www.youtube.com/watch?v=FEFeeRONEdw&t=36s) | **Representaciones léxicas clásicas basadas en features** | Se describen los vectores dispersos armados con funciones de features hechas a mano, como sentimiento, categoría gramatical o sufijos. |
| [01:09](https://www.youtube.com/watch?v=FEFeeRONEdw&t=69s) | **Métodos basados en conteo y distributional hypothesis** | Se presentan PMI y TF-IDF como métodos que parten de matrices de conteo y obtienen representaciones a partir de información distribucional. |
| [02:14](https://www.youtube.com/watch?v=FEFeeRONEdw&t=134s) | **Reducción de dimensionalidad clásica** | Se explica cómo PCA, SVD y LDA comprimen las matrices de conteo para obtener representaciones densas e informativas. |
| [03:19](https://www.youtube.com/watch?v=FEFeeRONEdw&t=199s) | **Embeddings aprendidos y recursos del curso** | Se mencionan autoencoders, word2vec y GloVe como representaciones densas aprendidas, y se indica dónde encontrar notebooks de apoyo. |
| [04:21](https://www.youtube.com/watch?v=FEFeeRONEdw&t=261s) | **Polisemia de 'break' según el contexto** | Con ejemplos como 'the vase broke', 'dawn broke' o 'Sandy broke the record', se muestra cómo el sentido de 'break' cambia según sujeto, objeto y partículas. |
| [05:55](https://www.youtube.com/watch?v=FEFeeRONEdw&t=355s) | **Sentido de 'flat' y 'throw' según el complemento** | Se muestra que adjetivos y verbos cambian de sentido según el sustantivo que modifican o el objeto directo, con relaciones metafóricas entre esos sentidos. |
| [07:00](https://www.youtube.com/watch?v=FEFeeRONEdw&t=420s) | **Ambigüedad y elipsis resueltas por el contexto** | Los ejemplos de 'crane' y de 'I didn't see any' muestran que la interpretación depende del contexto ambiental, discursivo y del conocimiento del mundo. |
| [08:01](https://www.youtube.com/watch?v=FEFeeRONEdw&t=481s) | **Límites de los vectores estáticos por palabra** | Se argumenta que asignar un único vector a cada palabra no puede capturar la malleabilidad del significado que muestra el lenguaje real. |
| [08:33](https://www.youtube.com/watch?v=FEFeeRONEdw&t=513s) | **Historia del preentrenamiento contextual: de Dai & Le a BERT** | Se repasa la línea temporal desde Dai & Le 2015 y CoVe hasta ELMo, GPT y BERT, con el preentrenamiento de language models como eje. |
| [10:40](https://www.youtube.com/watch?v=FEFeeRONEdw&t=640s) | **Sesgos inductivos: suma, RNN y estructura de árboles** | Se comparan modelos que suman embeddings, RNN y redes recursivas sobre árboles, según cuánto sesgo estructural imponen a priori. |
| [13:48](https://www.youtube.com/watch?v=FEFeeRONEdw&t=828s) | **Arquitecturas abiertas y el rol de la atención** | Se plantea que el enfoque 'anything goes' con suficientes datos es la idea central detrás del transformer, y que la atención es clave para conectar posiciones. |
| [14:19](https://www.youtube.com/watch?v=FEFeeRONEdw&t=859s) | **Atención dot-product sobre estados de una RNN** | Se explica con un ejemplo cómo calcular scores por producto punto, normalizarlos con softmax y armar un vector de contexto para el clasificador. |
| [16:55](https://www.youtube.com/watch?v=FEFeeRONEdw&t=1015s) | **Modelado de subpalabras en ELMo con CNN de caracteres** | Se describe cómo ELMo construye representaciones de palabra a partir de caracteres, filtros convolucionales y max-pooling. |
| [17:57](https://www.youtube.com/watch?v=FEFeeRONEdw&t=1077s) | **Problema del vocabulario fijo y los tokens UNK** | Aunque el vocabulario sea grande, en texto real la mayoría de las palabras quedan fuera, lo que limita el enfoque de palabra completa. |
| [18:28](https://www.youtube.com/watch?v=FEFeeRONEdw&t=1108s) | **WordPiece con el tokenizer de BERT** | Se muestra con código cómo BERT parte palabras como 'encode' o 'snuffleupagus' en subpalabras, con un vocabulario de menos de 30.000 entradas. |
| [20:02](https://www.youtube.com/watch?v=FEFeeRONEdw&t=1202s) | **Positional encoding para capturar el orden** | Como el transformer no registra el orden de las palabras, se suma a cada embedding un vector de posición, con sus limitaciones que se verán después. |
| [21:07](https://www.youtube.com/watch?v=FEFeeRONEdw&t=1267s) | **Pretraining masivo como idea rectora** | Se conecta el distributional hypothesis con el aprendizaje desde corpus no etiquetados, que escala con word2vec, GloVe, ELMo y GPT. |
| [22:11](https://www.youtube.com/watch?v=FEFeeRONEdw&t=1331s) | **GPT-3 y el aprendizaje in-context** | Se destaca que GPT-3 inauguró un cambio de fase al aprender tareas a partir de prompts, sin actualizar sus parámetros. |
| [22:41](https://www.youtube.com/watch?v=FEFeeRONEdw&t=1361s) | **Fine-tuning: de representaciones estáticas a contextuales** | Se compara el preentrenamiento de 2016-2018 con RNN y vectores estáticos frente al fine-tuning de modelos contextuales como BERT para clasificación. |
| [23:44](https://www.youtube.com/watch?v=FEFeeRONEdw&t=1424s) | **Futuro del fine-tuning: APIs frente a código propio** | Potts anticipa que buena parte del fine-tuning pasará por APIs sobre modelos grandes no accesibles, aunque todavía vale la pena escribir código propio. |
