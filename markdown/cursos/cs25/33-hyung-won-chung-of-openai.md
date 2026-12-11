# Hyung Won Chung of OpenAI

**CS25 — Transformers United** · Clase 33 de 50 · 36 min · [Ver en YouTube](https://www.youtube.com/watch?v=orDKvo8h71o)

## Resumen

Hyung Won Chung (OpenAI) propone estudiar el cambio en IA identificando la fuerza dominante, que es el compute cada vez más barato y el escalado asociado. Con esa idea, revisa la historia de los transformers y analiza qué supuestos estructurales del encoder-decoder original siguen siendo útiles y cuáles conviene eliminar a medida que crece la escala.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** scaling (escalado), bitter lesson, inductive biases, compute exponencialmente más barato, encoder-decoder, decoder-only, encoder-only (BERT), self-attention, cross-attention, causal attention, instruction fine-tuning (Flan), caché KV en chat multi-turno

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=orDKvo8h71o) | **Presentación y objetivo de la charla** | Se presenta al speaker, investigador de OpenAI con trabajo en pretraining, instruction fine-tuning y RLHF, y se plantea el objetivo de estudiar el cambio mirando la historia temprana de los transformers. |
| [00:36](https://www.youtube.com/watch?v=orDKvo8h71o&t=36s) | **Estudiar el cambio: identificar fuerzas dominantes** | Se propone un método de tres pasos para entender el cambio: identificar la fuerza dominante, entenderla bien y proyectarla hacia el futuro. |
| [03:18](https://www.youtube.com/watch?v=orDKvo8h71o&t=198s) | **Por qué cuesta predecir el futuro** | Con el ejemplo de la lapicera que cae se muestra que predecir es fácil con una sola fuerza dominante, pero se vuelve imposible cuando intervienen muchas fuerzas, como en la investigación en IA. |
| [07:38](https://www.youtube.com/watch?v=orDKvo8h71o&t=458s) | **Compute cada vez más barato: la fuerza dominante** | A partir del gráfico de Rich Sutton se argumenta que el poder de cómputo por dólar crece exponencialmente y que esa escala domina la investigación en IA. |
| [08:46](https://www.youtube.com/watch?v=orDKvo8h71o&t=526s) | **Lección amarga: métodos generales y escala** | Se resume la bitter lesson como la tendencia de 70 años a usar métodos cada vez más generales, con menos supuestos y más datos y compute. |
| [10:23](https://www.youtube.com/watch?v=orDKvo8h71o&t=623s) | **Inductive biases: útiles hoy, lastre mañana** | Se explica que agregar estructura da ventaja con poco compute pero limita el escalado después, y que la comunidad suele sumar estructura y casi nunca la quita. |
| [14:41](https://www.youtube.com/watch?v=orDKvo8h71o&t=881s) | **Plan: historia del transformer y sus variantes** | Se anuncia el recorrido por las tres variantes de arquitectura, encoder-decoder, encoder-only y decoder-only, y el objetivo de analizar sus diferencias. |
| [15:43](https://www.youtube.com/watch?v=orDKvo8h71o&t=943s) | **Transformer como modelo de secuencias y encoder** | Se define el transformer como un modelo de secuencias que tokeniza, representa cada elemento como vector y modela interacciones con atención, y se describe el encoder con atención bidireccional y capas MLP. |
| [18:31](https://www.youtube.com/watch?v=orDKvo8h71o&t=1111s) | **Decoder y cross-attention en encoder-decoder** | Se explica el decoder con atención causal, que solo mira tokens previos, y la cross-attention que conecta el decoder con la salida final del encoder. |
| [20:35](https://www.youtube.com/watch?v=orDKvo8h71o&t=1235s) | **Encoder-only (BERT) y la tarea GLUE** | Se muestra cómo BERT produce un único vector para clasificación, por qué se popularizó con GLUE y por qué renunciar a generar simplifica el problema pero no es útil a largo plazo. |
| [22:16](https://www.youtube.com/watch?v=orDKvo8h71o&t=1336s) | **Decoder-only: una sola pila de atención** | Se describe la arquitectura decoder-only, que usa una sola pila donde la self-attention cumple el rol de cross-attention y se concatena el input con el target. |
| [23:53](https://www.youtube.com/watch?v=orDKvo8h71o&t=1433s) | **Comparación: cuatro diferencias entre arquitecturas** | Se transforma gradualmente el encoder-decoder en decoder-only, identificando cuatro diferencias: cross-attention, parámetros compartidos, atención a la última capa y bidireccionalidad. |
| [27:03](https://www.youtube.com/watch?v=orDKvo8h71o&t=1623s) | **Parámetros separados: traducción frente a conocimiento** | Se discute el supuesto de parámetros separados para input y target, útil para traducción, pero poco natural para modelos de lenguaje que aprenden conocimiento combinable entre idiomas. |
| [29:13](https://www.youtube.com/watch?v=orDKvo8h71o&t=1753s) | **Instruction fine-tuning: Flan-T5 vs PaLM** | Se compara el fine-tuning con Flan en T5 (encoder-decoder) y PaLM (decoder-only), y se propone que la diferencia se debe a la distribución de largos de input y target en datasets académicos. |
| [31:29](https://www.youtube.com/watch?v=orDKvo8h71o&t=1889s) | **Cross-attention a la última capa: cuello de botella** | Se cuestiona que todas las capas del decoder atiendan solo a la salida final del encoder, lo que puede ser un cuello de botella al escalar en profundidad, aunque en la experiencia del speaker no hizo diferencia. |
| [33:05](https://www.youtube.com/watch?v=orDKvo8h71o&t=1985s) | **Bidireccionalidad y caché en chat multi-turno** | Se argumenta que la atención bidireccional de BERT fue clave en 2018 pero hoy no hace falta, y que la atención unidireccional permite cachear el contexto en conversaciones de varios turnos. |
| [35:20](https://www.youtube.com/watch?v=orDKvo8h71o&t=2120s) | **Conclusión: revisar supuestos a la luz de la escala** | Se cierra proponiendo revisar qué supuestos de un problema siguen siendo relevantes, y si conviene resolverlos con un método más general y escalarlo. |
