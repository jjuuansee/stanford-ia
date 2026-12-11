# Behavioral Evaluation of NLU Models, Part 4: COGS and ReCOGS

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 28 de 50 · 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=tOh-1GYaDl8)

## Resumen

Chris Potts presenta COGS y reCOGS, dos benchmarks para medir la generalización composicional de modelos de NLU a partir de oraciones en inglés y sus logical forms. Explica por qué los splits estructurales daban resultados casi nulos en la literatura y muestra que la causa estaba en artefactos de la representación (longitud, numeración de variables y distribuciones de posiciones), no en la recursión que se quería medir. Cierra con preguntas abiertas sobre qué significa realmente probar significado y qué es un test de generalización justo.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** COGS, reCOGS, generalización composicional, logical forms (semántica de eventos), splits de generalización estructural, numeración de variables por posición, tokens redundantes, probabilidades condicionales (bigramas), longitud de secuencia y generalización, recursión (CP y PP), augmentación de datos que preserva significado, nombres arbitrarios de variables

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tOh-1GYaDl8) | **Tarea de COGS y diferencias con reCOGS** | Se presenta la tarea de pasar oraciones en inglés a logical forms de estilo event semantics y cómo reCOGS simplifica esas representaciones. |
| [02:42](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=162s) | **Motivación: composicionalidad y preguntas de investigación** | Se explica por qué estos benchmarks se apoyan en la composicionalidad y qué preguntas buscan responder sobre si los modelos encuentran soluciones composicionales. |
| [04:15](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=255s) | **Eventos, roles y numeración de variables en COGS** | Se muestra cómo los verbos definen eventos con roles agente y tema, y cómo la numeración de variables depende de la posición lineal en la oración. |
| [05:49](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=349s) | **Variables ligadas y estructura de los splits** | Se aclara que todas las variables están existencialmente ligadas y que los definite descriptions usan el operador estrella, y se describe el conjunto de entrenamiento, dev, test y los 21 splits de generalización. |
| [06:53](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=413s) | **Categorías de los splits de generalización** | Se repasan las categorías de splits: frases familiares en posiciones nuevas, primitivos, combinaciones de modificadores, recursión profunda, alternancias sintácticas y clases verbales. |
| [08:59](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=539s) | **Leaderboard sintético y columnas en cero** | Se comparan resultados de la literatura y se muestra que los modelos llegan a los 80 en overall y en lexical, pero dan cero en los splits estructurales. |
| [10:35](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=635s) | **Tokens redundantes y probabilidades condicionales** | Se explica que reemplazar los nombres de variable por un 1 no cambia la semántica pero sí cambia las probabilidades locales de bigramas, lo que ayuda sobre todo en la generalización léxica. |
| [12:41](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=761s) | **Hipótesis de longitud: recursión frente a generalización de longitud** | Se muestra que los ejemplos de test son mucho más largos que los de entrenamiento y que esto confunde el efecto de la recursión, por lo que se desacoplan concatenando ejemplos y reindexando variables. |
| [15:50](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=950s) | **Hipótesis sobre los ceros en modificadores PP** | Se propone que el entrenamiento enseña que los PP aparecen solo en ciertas posiciones y variables, así que los modelos fallan cuando la generalización contradice esa distribución. |
| [16:54](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=1014s) | **Augmentación con topicalización, interjecciones y participios** | Se describen transformaciones que preservan el significado (topicalización, ums y participios) para cubrir más posiciones y nombres de variables, y se muestra una gran mejora en LSTMs y transformers. |
| [18:27](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=1107s) | **Cambios de reCOGS: nombres arbitrarios de variables** | Se resume cómo se construye reCOGS a partir de COGS: remoción de tokens redundantes, augmentación y nombres de variables asignados de forma arbitraria pero consistente. |
| [19:31](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=1171s) | **Resultados: mejora en splits estructurales** | Se muestra que la augmentación y el renombrado mejoran mucho los splits estructurales y equilibran el rendimiento, aunque reCOGS no es necesariamente más fácil. |
| [20:39](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=1239s) | **Limitaciones de predecir logical forms para medir significado** | Se plantea que los logical forms son expresiones sintácticas con arbitrariedades propias, lo que complica evaluar si el modelo entiende realmente el significado. |
| [21:12](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=1272s) | **Qué cuenta como generalización composicional justa** | Se discute cuándo un test es justo, porque los splits retienen ejemplos de entrenamiento y a veces el modelo debe aprender una restricción y otras veces no. |
| [22:45](https://www.youtube.com/watch?v=tOh-1GYaDl8&t=1365s) | **Límites de la composicionalidad humana y preguntas abiertas** | Se propone usar el comportamiento humano como ground truth para diseñar tests, se reconocen límites a la composicionalidad y se cierra con preguntas sin respuesta definitiva. |
