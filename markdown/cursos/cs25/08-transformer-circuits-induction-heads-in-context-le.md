# Transformer Circuits, Induction Heads, In-Context Learning

**CS25 — Transformers United** · Clase 8 de 50 · 59 min · [Ver en YouTube](https://www.youtube.com/watch?v=pC4zRb_5noQ)

## Resumen

Chris Olah presenta trabajo (en colaboración con colegas de Anthropic, todavía sin publicar) sobre interpretabilidad mecanicista: intenta traducir los pesos de un transformer a algoritmos legibles. Parte de un misterio concreto, el salto repentino de la capacidad de in-context learning durante el entrenamiento, y lo explica con transformers de una y dos capas, circuitos QK y OV y, finalmente, induction heads. Cierra con preguntas del público sobre próximas líneas de investigación y meta-learning.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** interpretabilidad mecanicista, in-context learning, induction heads, circuitos QK y OV, skip trigrams, fase de cambio (phase change) en el entrenamiento, transformer de solo atención, autovalores de matrices OV y QK, heads virtuales, copiado (copying), nearest neighbors en contexto, scaling laws

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pC4zRb_5noQ) | **Motivación: interpretabilidad mecanicista y seguridad** | Se define la interpretabilidad mecanicista como ingeniería inversa de los pesos de una red, con el ejemplo de la neurona de autos, y se explica por qué importa para detectar fallas no anticipadas. |
| [03:45](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=225s) | **Misterio: el salto del in-context learning** | Se presenta el in-context learning como capacidad central de los transformers y se muestra cómo medir la mejora de predicción sobre tokens tardíos del contexto. |
| [07:00](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=420s) | **Qué significa 'aprender' sin actualizar parámetros** | Chris Olah responde preguntas de la audiencia sobre si hay aprendizaje real cuando no cambian los parámetros y cómo distinguirlo de simple condicionamiento sobre el prompt. |
| [10:41](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=641s) | **Curvas de loss y discontinuidad en in-context learning** | Se analiza la curva de in-context learning como un cambio de fase abrupto de unos cientos de pasos de entrenamiento, visible también en la derivada de la loss, y se lo asocia a una hipótesis sobre cambios en los circuitos internos. |
| [14:49](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=889s) | **Transformers de una capa solo atención** | Se plantea reescribir el modelo de una capa solo atención (sin LayerNorm ni biases) como términos de embedding, atención y unembedding, para entender su estructura. |
| [19:29](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=1169s) | **Circuitos QK y OV por separado** | Se muestra que las matrices OV (qué información se lee y escribe) y QK (dónde atiende cada token) son independientes, y se traza cómo un token atendido afecta a los logits. |
| [24:41](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=1481s) | **Skip trigrams en modelos de una capa** | Se ejemplifica que el modelo de una capa aumenta la probabilidad de skip trigrams (tokens separados por otros), con casos como 'perfect', LaTeX o HTML, y se explican sus errores sistemáticos. |
| [29:28](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=1768s) | **Patrones de copia b-a-b y aprendizaje crudo** | Se describen patrones de tipo 'a, b, a' y tokens partidos por el tokenizador, y se argumenta que son un in-context learning muy básico que casi toda la capacidad de atención dedica a copiar. |
| [33:10](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=1990s) | **Autovalores de OV para medir copiado** | Se usan autovalores positivos, imaginarios y negativos de la matriz OV para clasificar cabezas que copian, y se concluye que casi todas lo hacen; también se advierte que el análisis se rompe al introducir capas MLP. |
| [37:51](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=2271s) | **Transformers de dos capas y heads virtuales** | Se descompone el modelo de dos capas en término de bigramas, cabezas de atención individuales y heads virtuales, y se muestra por ablación que las cabezas individuales son las que más importan. |
| [43:01](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=2581s) | **Induction heads: buscar, desplazar y predecir** | Se explica el mecanismo de induction head: busca una copia previa del token actual, mira el token siguiente y predice que se repetirá lo que pasó entonces, con ejemplos de texto de Harry Potter. |
| [48:15](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=2895s) | **Hipótesis: induction heads explican el cambio de fase** | Se propone que el salto de in-context learning coincide con la formación de induction heads, con evidencia de ablación en modelos chicos y correlación temporal en modelos grandes. |
| [50:56](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=3056s) | **Traducción y aprendizaje de funciones arbitrarias** | Se muestran induction heads interlingües que sirven para traducción y un ejemplo de XOR inventado, en el que el modelo aprende la función a partir de pares de ejemplos en el contexto. |
| [55:24](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=3324s) | **Alcance teórico y límites de la hipótesis** | Se discute por qué los transformers escalan mejor que los LSTMs en contextos largos, se relaciona con el trabajo de Hutter sobre scaling laws y se aclara que otros mecanismos también pueden contribuir. |
| [56:58](https://www.youtube.com/watch?v=pC4zRb_5noQ&t=3418s) | **Próximas líneas de investigación y preguntas del público** | Se mencionan los próximos temas (aritmética, MLPs, dinámicas entre múltiples hablantes) y se responde una pregunta sobre formalizar el algoritmo de meta-learning como búsqueda de vecinos cercanos en el contexto. |
