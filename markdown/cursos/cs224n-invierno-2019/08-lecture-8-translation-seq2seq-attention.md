# Lecture 8 – Translation, Seq2Seq, Attention

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 8 de 22 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=XXtpJxZBa2c)

## Resumen

La clase de Stanford CS224N recorre la traducción automática, desde los sistemas basados en reglas y la SMT estadística hasta la NMT con arquitecturas seq2seq de dos RNNs. Cierra presentando attention como solución al cuello de botella del encoder, con su mecánica, sus ventajas y sus variantes.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Traducción automática (MT), Statistical MT (SMT), Modelo de traducción y modelo de lenguaje (regla de Bayes), Alineación (alignment) y corpus paralelos, Neural MT (NMT), Arquitectura seq2seq (encoder-decoder), Greedy decoding vs. beam search, Entrenamiento end-to-end con cross-entropy, BLEU como métrica de evaluación, Cuello de botella de información, Attention: query, values y distribución de atención

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XXtpJxZBa2c) | **Anuncios de logística y agenda de la clase** | Se informa sobre la toma de asistencia, la encuesta de mitad de cuatrimestre y el Assignment 4, y se presenta el plan: MT, seq2seq y attention. |
| [01:40](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=100s) | **Definición de MT y ambigüedad al traducir** | Se define la traducción automática como mapear una oración fuente x a una oración destino y, usando la cita de Rousseau como ejemplo de las decisiones de traducción. |
| [02:42](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=162s) | **Historia temprana de MT basada en reglas** | Se muestra un video de 1954 sobre traducción ruso-inglés con diccionarios bilingües, y se discute el hype excesivo de la época. |
| [04:46](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=286s) | **SMT: modelo de traducción y modelo de lenguaje** | Se descompone argmax P(y\|x) con Bayes en un modelo de traducción P(x\|y) y un modelo de lenguaje P(y), con la división de tareas entre ambos. |
| [06:17](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=377s) | **Corpus paralelos, alineaciones y palabras fértiles** | Se explica el corpus paralelo (con la Piedra de Rosetta como antecedente) y los tipos de alineación: uno a uno, muchos a uno, uno a muchos y muchos a muchos. |
| [12:40](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=760s) | **Decoding en SMT con búsqueda heurística** | Se explica que enumerar todas las traducciones es inviable, por lo que se usa búsqueda heurística con poda de hipótesis de baja probabilidad. |
| [15:20](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=920s) | **Limitaciones y complejidad de los sistemas SMT** | Se describen los muchos subcomponentes separados, el feature engineering y los recursos que había que mantener para cada idioma. |
| [16:59](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=1019s) | **NMT 2014 y arquitectura seq2seq con dos RNNs** | Se introduce NMT como una única red neuronal, con un encoder RNN que produce un vector de la oración fuente y un decoder RNN que genera la traducción. |
| [18:33](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=1113s) | **Generación en test time y otras tareas seq2seq** | Se muestra cómo el decoder genera palabra por palabra realimentando la salida, y se propone seq2seq para resumen, diálogo, parsing y generación de código. |
| [22:12](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=1332s) | **Seq2seq como modelo de lenguaje condicional** | Se muestra que NMT modela directamente P(y\|x) descomponiéndolo en productos de probabilidades de la siguiente palabra condicionadas a la fuente. |
| [23:46](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=1426s) | **Entrenamiento NMT end-to-end y preguntas del público** | Se explica el entrenamiento con cross-entropy sobre la oración objetivo del corpus, el backpropagation de extremo a extremo, el padding y la posibilidad de preentrenar el decoder. |
| [30:44](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=1844s) | **Greedy decoding y su problema de no retroceder** | Se muestra con un ejemplo cómo elegir siempre el argmax en cada paso puede llevar a una traducción peor, porque no hay forma de volver atrás. |
| [32:23](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=1943s) | **Beam search: hipótesis y puntajes** | Se explica beam search manteniendo las K hipótesis más probables, con un ejemplo paso a paso usando log-probabilidades como puntaje. |
| [38:14](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=2294s) | **Criterio de parada y normalización por longitud** | Se explica cuándo detener beam search al llegar a END o a un umbral, y por qué hay que normalizar por longitud para evitar sesgo hacia oraciones cortas. |
| [42:27](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=2547s) | **Ventajas de NMT frente a SMT y su rápida adopción** | Se listan mejores fluidez, generalización y simplicidad end-to-end, y se muestra cómo NMT superó a SMT y Google Translate la adoptó en 2016. |
| [45:06](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=2706s) | **Desventajas de NMT: interpretabilidad y control** | Se discute que NMT es difícil de depurar, de controlar con reglas y de volver seguro, frente a los sistemas SMT con subcomponentes más interpretables. |
| [47:13](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=2833s) | **Evaluación de MT con BLEU** | Se explica BLEU como similitud basada en precisión de n-gramas frente a traducciones humanas, con penalización por brevedad y sus limitaciones. |
| [53:31](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=3211s) | **Problemas abiertos de NMT** | Se mencionan palabras fuera de vocabulario, cambio de dominio, contexto de textos largos y pares de idiomas con pocos datos. |
| [55:37](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=3337s) | **Errores de NMT: sentido común, sesgos y entradas sin sentido** | Se muestran ejemplos como paper jam traducido literalmente, sesgo de género en ocupaciones y la alucinación de texto bíblico con entradas sin sentido en somalí. |
| [1:00:58](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=3658s) | **Motivación de attention: el cuello de botella** | Se argumenta que un único vector de encoder obliga a comprimir toda la oración fuente, y que attention da al decoder conexiones directas a todos los estados del encoder. |
| [1:02:42](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=3762s) | **Mecánica de attention: scores, softmax y suma ponderada** | Se describe paso a paso cómo el decoder calcula el producto punto con los estados del encoder, aplica softmax y combina la salida con el estado oculto, con sus ecuaciones. |
| [1:08:01](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=4081s) | **Ventajas de attention: alineación aprendida y gradientes** | Se resalta que attention mejora el rendimiento, mitiga el vanishing gradient con conexiones de atajo y da interpretabilidad, con alineación aprendida sin supervisión explícita. |
| [1:11:37](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=4297s) | **Attention generalizada: query y values** | Se define attention como una suma ponderada de values donde los pesos dependen de una query, y se compara con los gates de las LSTM. |
| [1:14:19](https://www.youtube.com/watch?v=XXtpJxZBa2c&t=4459s) | **Variantes de scoring y cierre de la clase** | Se comparan dot-product, multiplicative y additive attention, y se cierra con un resumen de la historia de MT, seq2seq y attention. |
