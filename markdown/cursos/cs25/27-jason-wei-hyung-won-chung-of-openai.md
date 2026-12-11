# Jason Wei & Hyung Won Chung of OpenAI

**CS25 — Transformers United** · Clase 27 de 50 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=3gb-ZkVRemQ)

## Resumen

Jason Wei (OpenAI) explica por qué los language models funcionan tan bien: el next word prediction funciona como multitask learning, y el escalado de compute mejora la loss de forma predecible, aunque algunas tareas aparecen de golpe (habilidades emergentes). Después, Hyung Won Chung analiza la historia de la arquitectura transformer, compara encoder-decoder, encoder-only y decoder-only, y argumenta con la bitter lesson que los sesgos inductivos de diseño suelen frenar el escalado.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md)

**Conceptos:** next word prediction, multitask learning implícito, scaling laws, loss vs compute, habilidades emergentes, inverse scaling, Big Bench, bitter lesson, sesgos inductivos, encoder-decoder, decoder-only, atención causal y cross-attention, BERT, RLHF y máxima verosimilitud

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3gb-ZkVRemQ) | **Presentación de los oradores y estructura de la charla** | Se presenta a Jason Wei y Hyung Won Chung, y se explica que cada uno habla unos 30 minutos seguidos de preguntas. |
| [00:36](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=36s) | **Por qué funcionan los language models y el análisis manual de datos** | Jason plantea la pregunta central y recomienda inspeccionar datos a mano, con la anécdota de su trabajo de clasificación de cáncer de pulmón. |
| [02:13](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=133s) | **Next word prediction como massively multitask learning** | Se explica el objetivo de predecir la siguiente palabra y cómo, a gran escala, aprende gramática, conocimiento del mundo, sentimiento, traducción, razonamiento espacial y matemática. |
| [08:43](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=523s) | **Scaling laws: loss en función del compute** | Se presenta la relación entre compute, tamaño del modelo y loss, con la idea de que la tendencia es predecible en siete órdenes de magnitud. |
| [11:23](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=683s) | **Por qué escalar mejora la loss: memorización y heurísticas** | Jason ofrece dos explicaciones informales: los modelos grandes memorizan más hechos de cola larga y aprenden heurísticas de orden superior. |
| [13:08](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=788s) | **Habilidades emergentes y escalado por tarea en Big Bench** | Se muestra que la loss general mejora suavemente mientras algunas tareas pasan de cero a buen desempeño de golpe, y se clasifican las 202 tareas de Big Bench por forma de curva. |
| [19:34](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1174s) | **Inverse scaling y descomposición en subtareas** | Con el ejemplo de 'all that glisters is not glib', se muestra cómo una tarea puede empeorar con el tamaño porque el modelo chico sigue la instrucción equivocada. |
| [24:11](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1451s) | **Graficar curvas de escalado y preguntas del público** | Jason recomienda graficar curvas de escalado para decidir cuántos datos o cómputo conviene usar, y responde preguntas sobre calidad de datos, emergencia y cuellos de botella. |
| [30:25](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=1825s) | **La fuerza dominante del cambio en la investigación en IA** | Hyung Won propone estudiar la historia para predecir tendencias, usando la analogía de la caída de un lápiz para explicar cuándo una predicción es posible. |
| [37:12](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=2232s) | **Compute cada vez más barato y la bitter lesson** | Se argumenta que el costo del compute baja exponencialmente y que la bitter lesson de Sutton indica que los métodos generales con más datos y cómputo ganan a los que modelan el pensamiento humano. |
| [42:03](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=2523s) | **Sesgos inductivos que conviene quitar a medida que escala** | Se explica que cada estructura añadida ayuda en el corto plazo pero limita el escalado, y que el diseño de estructura suele premiarse más que su eliminación. |
| [45:11](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=2711s) | **Variantes del transformer y bloques básicos de atención** | Se presentan las tres variantes (encoder-decoder, encoder-only como BERT y decoder-only), la idea de secuencia como vectores y la atención como producto punto entre elementos. |
| [53:05](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=3185s) | **Decoder-only y las cuatro diferencias con encoder-decoder** | Se muestra cómo el decoder-only puede hacer supervised learning con una sola pila y se transforma el encoder-decoder en él, paso a paso, para comparar sus diferencias. |
| [57:18](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=3438s) | **Sesgos del encoder-decoder: parámetros separados, longitud y bidireccionalidad** | Hyung Won cuestiona los supuestos del encoder-decoder (parámetros separados, atención de capa final, atención bidireccional) y muestra por qué ya no tienen sentido con modelos grandes y chats multi-turno. |
| [1:05:54](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=3954s) | **Preguntas sobre MoE, Mamba e invariances** | Hyung Won responde preguntas sobre si las arquitecturas se pueden leer como más o menos estructuradas, sobre state space models como Mamba y sobre las invariances de las CNN. |
| [1:11:51](https://www.youtube.com/watch?v=3gb-ZkVRemQ&t=4311s) | **Máxima verosimilitud frente a RLHF y el límite del cómputo** | Se critica el objetivo de máxima verosimilitud por tener una única respuesta correcta, se propone RLHF con un reward model, y se discute si la Ley de Moore alcanza para sostener la tendencia del cómputo. |
