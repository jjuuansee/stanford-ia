# Lecture 7 - Translation, Seq2Seq, Attention

**CS224N — NLP with Deep Learning (Invierno 2021)** · Clase 7 de 23 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=wzfWHP6SXxY)

## Resumen

Clase de CS224N sobre traducción automática: recorre la historia desde los sistemas basados en reglas hasta la traducción estadística, y de ahí a la traducción neuronal con arquitecturas seq2seq (encoder-decoder). Cierra con decodificación (greedy y beam search), evaluación con BLEU, problemas abiertos y la introducción de la atención como solución al cuello de botella de un único estado oculto.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** traducción automática (MT), modelo de traducción y modelo de lenguaje (regla de Bayes), alineamiento (alignment) en traducción estadística, sequence-to-sequence (seq2seq), encoder-decoder con RNN/LSTM, modelo de lenguaje condicional, entrenamiento end-to-end y teacher forcing, greedy decoding vs. beam search, normalización por longitud, BLEU, cuello de botella del estado oculto, attention

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wzfWHP6SXxY) | **Organización de la semana y del assignment 4** | Se presenta el plan de la clase, la entrega del assignment 3 y los detalles del assignment 4, con dos días extra de plazo. |
| [02:16](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=136s) | **Prehistoria de la traducción automática** | Se define la tarea de traducción y se repasan los primeros intentos de los años 50 con motivación de la Guerra Fría, el fracaso de los sistemas basados en reglas y el informe ALPAC. |
| [07:05](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=425s) | **Traducción estadística: modelo de traducción y alineamientos** | Se explica la descomposición con la regla de Bayes en modelo de traducción y modelo de lenguaje, el uso de corpus paralelos y los alineamientos como variables latentes. |
| [14:54](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=894s) | **Decodificación en traducción estadística** | Se muestra por qué enumerar todas las traducciones es inviable y cómo se construye la traducción por piezas con una búsqueda guiada por el modelo de lenguaje. |
| [19:15](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=1155s) | **Auge de la traducción estadística y su reemplazo** | Se describe la complejidad de los sistemas estadísticos de 1997 a 2013, sus componentes separados y el estancamiento de las mejoras antes del salto a redes neuronales. |
| [20:48](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=1248s) | **Neural machine translation y arquitectura seq2seq** | Se presenta la NMT como un único modelo end-to-end con un encoder RNN que alimenta el estado inicial de un decoder RNN que genera la traducción. |
| [25:02](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=1502s) | **Usos de seq2seq y modelos de lenguaje condicionales** | Se muestran aplicaciones fuera de la traducción como resúmenes, diálogo, parsing y generación de código, y se explica por qué la perplejidad condicional es tan baja. |
| [29:51](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=1791s) | **Entrenamiento end-to-end del modelo seq2seq** | Se describe el entrenamiento con corpus paralelo mediante teacher forcing, la pérdida por palabra y la propagación del gradiente hasta el encoder. |
| [32:31](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=1951s) | **RNN multicapa y profundidad en NMT** | Se explica por qué apilar capas de LSTM da representaciones más ricas, con reglas prácticas de profundidad y una pregunta de estudiante sobre features de bajo y alto nivel. |
| [39:34](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=2374s) | **Decodificación: greedy y beam search** | Se contrasta la decodificación greedy, que no permite deshacer decisiones, con beam search, que mantiene k hipótesis parciales y define el criterio de parada. |
| [49:36](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=2976s) | **Normalización por longitud en beam search** | Se justifica dividir el log-probability por la longitud porque las hipótesis largas quedan penalizadas de forma sistemática. |
| [51:40](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=3100s) | **Ventajas y limitaciones de NMT frente a SMT** | Se comparan la fluidez, el uso de contexto, la menor ingeniería manual y la optimización end-to-end con la menor interpretabilidad y el difícil control del sistema. |
| [54:52](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=3292s) | **Evaluación de traducciones con BLEU** | Se explica la evaluación humana frente a la automática, y BLEU como medida basada en n-gramas con penalización por traducciones cortas. |
| [57:29](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=3449s) | **Historia del salto a la traducción neuronal** | Se cuenta cómo en 2014 una investigación incipiente superó en pocos años a sistemas construidos durante una década, y cómo Google migró a NMT. |
| [1:02:18](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=3738s) | **Problemas abiertos y sesgos en traducción automática** | Se revisan los desafíos pendientes como out-of-vocabulary, cambios de dominio, pronombres y sesgos de género, con ejemplos de errores de Google Translate. |
| [1:07:03](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=4023s) | **Assignment 4: traducción cherokee-inglés** | Se presenta el assignment 4 con un idioma de bajos recursos, el uso de traducciones bíblicas como corpus paralelo y la estructura silábica de la escritura cherokee. |
| [1:12:55](https://www.youtube.com/watch?v=wzfWHP6SXxY&t=4375s) | **Atención: motivación y mecanismo básico** | Se plantea el cuello de botella de un único estado oculto y se describe la atención como pesos softmax sobre los estados del encoder que generan un contexto promedio para cada paso del decoder. |
