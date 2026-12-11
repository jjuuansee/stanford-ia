# Simple Baselines

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 47 de 63 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=70FS4wUJjWQ)

## Resumen

La clase muestra por qué conviene empezar con baselines simples antes de modelos más sofisticados, para extracción de relaciones en un knowledge base. Compara un clasificador aleatorio, un método de phrase matching y un clasificador bag-of-words con logistic regression, usando las métricas por relación del módulo RelExt.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** baselines, random guesser, precision, recall y F0.5, macro-average F-score, phrase matching, middles (frases entre entidades), bag-of-words, featurizer, logistic regression, RelExt: train_models, predict, evaluate_predictions, split tiny para depuración, extracción de relaciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=70FS4wUJjWQ) | **Introducción: baselines antes de modelos complejos** | Se explica que conviene evaluar modelos simples como punto de comparación antes de construir otros más sofisticados. |
| [00:36](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=36s) | **Random guesser como piso de referencia** | Se presenta el clasificador que tira una moneda, por ser fácil de implementar y útil para fijar un piso de desempeño. |
| [01:08](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=68s) | **Función evaluate y métricas por relación** | Se describe la función evaluate de RelExt y las métricas que devuelve: precision, recall, F0.5, support y size. |
| [02:11](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=131s) | **Interpretación de resultados del random guesser** | Se analiza por qué el recall ronda 0.5, la precision se aproxima a la proporción support/size y el macro F-score queda en 9.7%. |
| [03:15](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=195s) | **Phrase matching: middles frecuentes por relación** | Se propone una estrategia de pattern matching que busca las frases más comunes que conectan entidades en cada relación. |
| [04:19](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=259s) | **Middles intuitivos, puntuación y stop words** | Se muestran frases frecuentes como 'starring' o 'son of', y se discute que la puntuación y las stop words aportan información pero son muy ambiguas. |
| [06:31](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=391s) | **Resultados del clasificador de phrase matching** | Se evalúa el clasificador basado en middles: baja el recall, mejoran la precision y el F-score en algunas relaciones, y el macro F-score sube de 9.7% a 11.1%. |
| [08:06](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=486s) | **Featurizer bag-of-words sobre el corpus** | Se explica cómo se generan los features de un triple KB contando palabras de todos los middles del corpus donde aparecen sus dos entidades. |
| [09:40](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=580s) | **Agrupación de ejemplos forward y reverse** | Se discute que el featurizer junta en un mismo contador los ejemplos en ambas direcciones, lo que puede ser cuestionable como diseño. |
| [10:12](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=612s) | **Ejemplo práctico: Brickfields y Kuala Lumpur Sentral** | Se recorre un triple concreto y se verifica por qué aparecen las palabras 'two' y 'the' en el vector de features, al venir de otro ejemplo del corpus. |
| [11:47](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=707s) | **Funciones de RelExt: entrenar, predecir y evaluar** | Se hace un recorrido por train_models, predict y evaluate_predictions, incluyendo el modelo por defecto de logistic regression y su posible reemplazo. |
| [14:57](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=897s) | **Función experiment y uso del split tiny** | Se muestra cómo experiment encadena entrenamiento, predicción y evaluación, y cómo usar el split tiny para experimentos rápidos de depuración. |
| [15:31](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=931s) | **Resultados del bag-of-words con logistic regression** | Se presentan los resultados: el macro F-score sube de 11.1 a 56.7 y mejora la precision en casi todas las relaciones. |
| [16:02](https://www.youtube.com/watch?v=70FS4wUJjWQ&t=962s) | **Margen de mejora pendiente** | Se remarca que el resultado es mucho mejor que el phrase matching, pero todavía está lejos de la perfección y hay mucho espacio para mejorar. |
