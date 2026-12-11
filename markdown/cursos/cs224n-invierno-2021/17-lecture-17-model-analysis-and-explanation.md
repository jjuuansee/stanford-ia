# Lecture 17 - Model Analysis and Explanation

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 17 de 23 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=f_qmSSBWV_E)

## Resumen

Es la clase de Chris Manning sobre análisis y explicación de modelos de NLP, con el argumento de que el accuracy sobre un test set no alcanza para entender qué aprende un modelo. Recorre pruebas fuera de dominio como HANS, minimal pairs, saliency maps, adversarial examples, probing y ablaciones, cada una con sus límites. Cierra señalando que ninguna técnica da una comprensión total, así que hay que combinar niveles de análisis.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** análisis de modelos, out-of-domain evaluation, HANS y heurísticas sintácticas en NLI, minimal pairs (concordancia sujeto-verbo), unit tests para NLP (CheckList), saliency maps y simple gradients, reducción de inputs (input reduction), adversarial examples y robustez al ruido, attention heads interpretables, probing de representaciones, dependency parse y distancias en el espacio de BERT, ablación de heads y reordenamiento de arquitectura

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=f_qmSSBWV_E) | **Logística del curso y entregas finales** | Se repasan las fechas de las reacciones a las charlas de invitados y la entrega del proyecto final, con su deadline duro. |
| [01:37](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=97s) | **Por qué analizar modelos: caja negra y sesgos** | Se motiva el análisis como forma de entender qué aprende un modelo, por qué falla y qué sesgos incorpora, con el ejemplo del analogy solver que responde homemaker. |
| [07:30](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=450s) | **Preguntas a largo plazo sobre los modelos de lenguaje** | Se plantea qué pueden y qué no pueden aprender los modelos preentrenados, qué modelos los reemplazarán y cómo afectan el poder entre grupos. |
| [09:04](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=544s) | **Niveles de abstracción para analizar un modelo** | Se distinguen tres niveles de análisis: el modelo como distribución de probabilidad, las capas de representaciones y los parámetros con el grafo de cómputo. |
| [11:09](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=669s) | **Evaluación in-domain y sus límites** | Se revisa el test set IID como análisis de comportamiento y se advierte que un solo número resume un sistema muy complejo. |
| [12:42](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=762s) | **Out-of-domain y heurísticas en NLI con HANS** | Con Multi-NLI y el dataset HANS se muestra que modelos con alto accuracy en dominio fallan en casos construidos con heurísticas léxicas y sintácticas (lexical overlap, subsequence, subtree). |
| [20:08](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=1208s) | **Concordancia sujeto-verbo con minimal pairs** | Se evalúan modelos de lenguaje comparando la probabilidad de frases gramaticales y agramaticales según la cantidad de attractors, y se analizan errores concretos. |
| [31:50](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=1910s) | **Unit tests para NLP y límites de generalización** | Se propone CheckList como tests de funcionalidad mínima para modelos de sentimiento, y se concluye que el accuracy in-domain no garantiza buen desempeño fuera de dominio. |
| [37:41](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=2261s) | **Contexto largo en LSTMs con shuffle y remoción** | Mediante Khandelwal et al. se mide cuántas palabras de historia usa un LSTM midiendo el aumento de loss al alterar el contexto lejano. |
| [40:19](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=2419s) | **Saliency maps y simple gradients** | Se explica cómo estimar la importancia de cada palabra con la norma del gradiente del score respecto del embedding y se señalan sus limitaciones, como los mínimos locales. |
| [46:04](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=2764s) | **Preguntas sobre atención y reducción de inputs** | Se discute si los pesos de atención sirven como medida de importancia y se muestra cómo en SQuAD el modelo mantiene la respuesta aunque se reduzca la pregunta a 'did'. |
| [50:47](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=3047s) | **Adversarial examples y robustez al ruido** | Se muestran cambios inocuos en pasajes y preguntas (typos, 'what's' en vez de 'what') que alteran la predicción de un QA, y el efecto del ruido de caracteres en traducción automática. |
| [55:59](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=3359s) | **Attention heads y neuronas interpretables** | Se analizan heads de BERT que agregan globalmente, van al siguiente token o modifican sustantivos, y neuronas de LSTM que rastrean posición en la línea, comillas o el alcance del sujeto. |
| [1:02:53](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=3773s) | **Probing y estructura de dependencias en BERT** | Se entrenan probes lineales congelando BERT para leer POS, sintaxis y NER, y se muestra que la distancia en el árbol de dependencias aparece como distancia en el espacio de embeddings. |
| [1:12:52](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=4372s) | **Límites del probing: correlación no es causalidad** | Se advierte que los probes pueden lograr alta accuracy con etiquetas aleatorias, por lo que la accesibilidad de una propiedad no prueba que el modelo la use. |
| [1:13:54](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=4434s) | **Ablaciones y reordenamiento de arquitectura como análisis** | Se muestra que se pueden quitar muchas attention heads en test sin reentrenar y que reordenar las capas de un Transformer mejora la perplejidad, lo que sirve para entender la arquitectura. |
| [1:16:35](https://www.youtube.com/watch?v=f_qmSSBWV_E&t=4595s) | **Cierre: múltiples niveles de interpretabilidad** | Se resume que ningún método da una explicación completa y se pide evaluar críticamente cualquier afirmación de interpretabilidad, antes de los consejos para los proyectos finales. |
