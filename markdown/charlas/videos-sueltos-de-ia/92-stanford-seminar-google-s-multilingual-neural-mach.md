# Stanford Seminar: Google's Multilingual Neural Machine Translation System

**Videos sueltos de IA** · Clase 92 de 98 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=nR74lBO5M3s)

## Resumen

Charla de Melvin (equipo de Google Translate) sobre GNMT, el sistema de traducción neuronal multilingüe de Google, con el repaso histórico de la traducción automática y la motivación del proyecto. Explica cómo un único modelo traduce entre muchos idiomas, cómo logra zero-shot translation y qué muestran las visualizaciones sobre una posible representación interlingua.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** Traducción automática neuronal (NMT), Encoder-decoder, Attention (soft vs. hard), RNN y LSTM, Word pieces (subword segmentation), Token de idioma destino, Zero-shot translation, Bridging por inglés, Interlingua, Evaluación humana 0-6 y BLEU, Sobremuestreo de datos por idioma, TPUs y latencia de decodificación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=nR74lBO5M3s) | **Motivación y alcance de Google Translate** | Se presenta el proyecto y se muestra por qué importa la traducción, con datos sobre el peso del inglés en la web y el volumen de uso del servicio. |
| [02:18](https://www.youtube.com/watch?v=nR74lBO5M3s&t=138s) | **Historia de la traducción automática hasta NMT** | Se repasa la evolución desde Weaver y los sistemas estadísticos basados en frases hasta los primeros modelos neuronales y su rápido avance entre 2014 y 2017. |
| [05:57](https://www.youtube.com/watch?v=nR74lBO5M3s&t=357s) | **Modelado de secuencias, RNN y LSTM** | Se define el modelado de secuencias como estimar probabilidades de texto y se introducen las RNN y las LSTM para manejar secuencias de longitud variable, junto con sus problemas de gradientes. |
| [09:33](https://www.youtube.com/watch?v=nR74lBO5M3s&t=573s) | **Encoder-decoder y mecanismo de attention** | Se explica la arquitectura seq2seq con encoder y decoder, el cuello de botella del vector único y cómo el attention suave permite mirar toda la entrada al generar cada palabra. |
| [14:11](https://www.youtube.com/watch?v=nR74lBO5M3s&t=851s) | **Arquitectura GNMT y segmentación en word pieces** | Se describe la arquitectura profunda de GNMT paralelizada en GPUs y el problema del vocabulario grande, resuelto con segmentación estadística en subpalabras. |
| [17:52](https://www.youtube.com/watch?v=nR74lBO5M3s&t=1072s) | **Latencia, TPUs y primer despliegue en producción** | Se muestra cómo los TPUs redujeron el tiempo de decodificación y por qué la latencia era un bloqueo, lo que llevó a reemplazar el sistema phrase-based. |
| [22:01](https://www.youtube.com/watch?v=nR74lBO5M3s&t=1321s) | **Lanzamiento silencioso y resultados en Japón** | Se cuenta el lanzamiento en japonés, el caso del texto de Hemingway y cómo la mejora de calidad generó repercusión pública. |
| [25:10](https://www.youtube.com/watch?v=nR74lBO5M3s&t=1510s) | **Evaluación humana y métricas de calidad** | Se describe el protocolo de evaluación con bilingües en escala 0-6, los sesgos de presentación detectados y las ganancias frente al sistema anterior. |
| [28:18](https://www.youtube.com/watch?v=nR74lBO5M3s&t=1698s) | **Modelo multilingüe con token de idioma destino** | Se presenta la idea de un único modelo para todos los pares de idiomas, agregando un token al inicio que indica el idioma de salida, con vocabulario y datos balanceados. |
| [32:59](https://www.youtube.com/watch?v=nR74lBO5M3s&t=1979s) | **Datos web, BLEU y contaminación por traducciones automáticas** | Se explica cómo se minan oraciones paralelas de la web, se usa BLEU como métrica y se discuten los problemas de textos generados por traductores automáticos. |
| [34:34](https://www.youtube.com/watch?v=nR74lBO5M3s&t=2074s) | **Multilingüismo: tipos, resultados y escalado** | Se comparan configuraciones many-to-one, one-to-many y many-to-many, se muestran los resultados frente a modelos individuales y el efecto de aumentar el tamaño del modelo. |
| [41:16](https://www.youtube.com/watch?v=nR74lBO5M3s&t=2476s) | **Zero-shot translation, bridging y fine-tuning** | Se muestra que el modelo traduce pares nunca vistos en el entrenamiento, se compara con bridging por inglés y se evalúa un ajuste fino con pocos ejemplos. |
| [46:28](https://www.youtube.com/watch?v=nR74lBO5M3s&t=2788s) | **Visualización del espacio interlingua** | Se analizan las representaciones internas del modelo mediante t-SNE, mostrando clusters de oraciones con el mismo significado en distintos idiomas y su relación con la calidad zero-shot. |
| [51:10](https://www.youtube.com/watch?v=nR74lBO5M3s&t=3070s) | **Mezcla de idiomas en origen y en destino** | Se muestra que el modelo procesa oraciones con code-switching en el origen y cómo la interpolación de tokens de idioma produce salidas intermedias entre dos idiomas. |
| [54:50](https://www.youtube.com/watch?v=nR74lBO5M3s&t=3290s) | **Mantenimiento del modelo y bucle de retroalimentación** | Se discute cómo actualizar los modelos con datos nuevos, el riesgo de que el sistema aprenda de sus propias traducciones y el control de formalidad y género mediante tokens. |
| [59:30](https://www.youtube.com/watch?v=nR74lBO5M3s&t=3570s) | **Decodificación con beam search y errores típicos** | Se responde sobre la función de costo, la normalización por longitud, la omisión de artículos y los problemas de dominio y estabilidad en la traducción de ida y vuelta. |
| [1:03:37](https://www.youtube.com/watch?v=nR74lBO5M3s&t=3817s) | **Idiomas intermedios, datos y correcciones de usuarios** | Se debate si conviene usar otro idioma como puente, se explica por qué no se usa Google Books y cómo las correcciones de la comunidad alimentan el entrenamiento. |
| [1:08:50](https://www.youtube.com/watch?v=nR74lBO5M3s&t=4130s) | **Embeddings, palabras raras y dialectos** | Se discuten la representación con embeddings frente a one-hot, el tratamiento de palabras raras con subwords y las limitaciones con dialectos, emojis y lenguas con poco dato. |
| [1:13:06](https://www.youtube.com/watch?v=nR74lBO5M3s&t=4386s) | **Conclusiones y preguntas sobre calidad y poesía** | Se resumen los logros de GNMT y la hipótesis de un interlingua, y se responde sobre comparaciones con otros sistemas, Esperanto y la traducción de poesía. |
| [1:16:11](https://www.youtube.com/watch?v=nR74lBO5M3s&t=4571s) | **Debate sobre comprensión, dominios y aplicaciones** | Se discute si el sistema realmente entiende el lenguaje a partir del argumento de la habitación china, el valor de los dominios específicos y la posible aplicación a otras secuencias como genes. |
