# Behavioral Evaluation of NLU Models, Part 3: Compositionality

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 27 de 50 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=g5zwxUqBzN8)

## Resumen

Charla de Percy Liang... no: el profesor (Stanford XCS224U, parte 3) introduce el principio de composicionalidad: el significado de una frase depende del significado de sus constituyentes y de cómo se combinan. Después conecta ese principio con la sistematicidad de Fodor y Pylyshyn, muestra ejemplos de cómo los modelos actuales pueden fallar en sistematicidad, repasa modelos composicionales históricos y cierra con la pregunta abierta de si los transformers logran soluciones sistemáticas.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** composicionalidad, sistematicidad, constituyentes sintácticos, árbol sintáctico recursivo, cuantificación universal, funciones semánticas, challenge tests, gramáticas simbólicas, recursive tree-structured neural network, Stanford Sentiment Treebank, transformers, generalización composicional

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=g5zwxUqBzN8) | **Presentación y objetivo de la parte 3** | El profesor introduce la serie de behavioral testing y anticipa que la composicionalidad es prerequisito para entender COGS y ReCOGS. |
| [00:35](https://www.youtube.com/watch?v=g5zwxUqBzN8&t=35s) | **Principio de composicionalidad y su recursión** | Se enuncia el principio y se ilustra con el árbol sintáctico de 'Every student admired the idea', mostrando el proceso recursivo que va de los léxicos hacia la oración. |
| [02:11](https://www.youtube.com/watch?v=g5zwxUqBzN8&t=131s) | **Motivaciones lingüísticas y semántica de 'every'** | Se explican por qué los lingüistas adhieren al principio y cómo palabras como 'every' se modelan como funciones que dan lugar a una cuantificación universal. |
| [03:44](https://www.youtube.com/watch?v=g5zwxUqBzN8&t=224s) | **Creatividad lingüística y capacidad finita** | Se matiza la idea de 'infinita capacidad' de los humanos y se propone la creatividad con recursos finitos como explicación de la composicionalidad. |
| [04:49](https://www.youtube.com/watch?v=g5zwxUqBzN8&t=289s) | **Sistematicidad según Fodor y Pylyshyn** | Se presenta la noción de sistematicidad como idea cognitiva más general que la composicionalidad, con el ejemplo de 'Sandy loves the puppy'. |
| [06:22](https://www.youtube.com/watch?v=g5zwxUqBzN8&t=382s) | **Sistematicidad como guía de los challenge tests** | Se conecta la sistematicidad con los tests basados en hipótesis, mostrando que muchas preocupaciones sobre modelos son falta de sistematicidad. |
| [06:54](https://www.youtube.com/watch?v=g5zwxUqBzN8&t=414s) | **Caso de fallo: 'a mean apple pie' en sentiment** | Un modelo de clasificación de sentimiento acierta con 'They' pero falla con 'She' y 'He', lo que revela una falta de sistematicidad. |
| [08:28](https://www.youtube.com/watch?v=g5zwxUqBzN8&t=508s) | **Composicionalidad en la historia de la IA** | Se repasan sistemas simbólicos como SHRDLU y Chat-80, y los parsers semánticos probabilísticos que mantenían gramáticas composicionales. |
| [09:29](https://www.youtube.com/watch?v=g5zwxUqBzN8&t=569s) | **Redes recursivas en el Stanford Sentiment Treebank** | Se describe la recursive tree-structured neural network, que compone vectores por árbol y es composicional aunque no sea simbólica. |
| [10:00](https://www.youtube.com/watch?v=g5zwxUqBzN8&t=600s) | **Transformers y la pregunta abierta de composicionalidad** | Se plantea que los transformers no tienen garantías de composicionalidad y que hay que diseñar behavioral tests para verificar si aprenden soluciones sistemáticas. |
