# Contextual Word Representations, Part 3: Positional Encoding

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 6 de 50 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=JERXX2Byr90)

## Resumen

El video explica por qué el transformer necesita codificar la posición de las palabras y repasa tres esquemas: el absoluto, el de frecuencia sinusoidal y el relativo. Evalúa cada uno según dos preguntas: si hay que fijar las posiciones de antemano y si dificulta la generalización a posiciones nuevas. El docente defiende el relative positional encoding con una ventana deslizante como la mejor opción.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** positional encoding, orden de palabras en el transformer, positional encoding absoluto, encoding sinusoidal por frecuencia, relative positional encoding, vectores de clave y valor posicionales, ventana posicional de tamaño fijo, generalización a nuevas posiciones, dot product attention, length generalization, BERT y premisa/hipótesis

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JERXX2Byr90) | **Por qué el transformer necesita información de posición** | Se explica que la atención por dot products es simétrica y no distingue el orden, así que el positional encoding es necesario para diferenciar secuencias como ABC y CBA. |
| [01:07](https://www.youtube.com/watch?v=JERXX2Byr90&t=67s) | **Usos secundarios y las dos preguntas guía** | Se mencionan los usos jerárquicos de la posición, como premisa e hipótesis en BERT, y se fijan las preguntas sobre posiciones predefinidas y generalización, dejando de lado el límite de longitud máxima. |
| [02:10](https://www.youtube.com/watch?v=JERXX2Byr90&t=130s) | **Positional encoding absoluto: sumar vectores de posición** | Cada palabra se representa sumando su embedding con un vector de posición aprendido de dimensión fija. |
| [03:14](https://www.youtube.com/watch?v=JERXX2Byr90&t=194s) | **Límites del encoding absoluto: posiciones fijas** | El esquema absoluto exige decidir las posiciones de antemano, así que una posición fuera del rango, como la 513 con un máximo de 512, no tiene representación; además, frases como 'the Rock' cambian según dónde aparezcan. |
| [04:17](https://www.youtube.com/watch?v=JERXX2Byr90&t=257s) | **Encoding por frecuencia con funciones sinusoidales** | Se presenta el esquema del paper original del transformer, que genera un vector para cualquier posición usando senos y cosenos con oscilaciones de distinta frecuencia. |
| [05:19](https://www.youtube.com/watch?v=JERXX2Byr90&t=319s) | **Límites del encoding sinusoidal en la generalización** | El esquema por frecuencia resuelve la cuestión de las posiciones fijas, pero sigue sumando posición y palabra como socios iguales, lo que dificulta reconocer la misma frase en lugares distintos. |
| [05:50](https://www.youtube.com/watch?v=JERXX2Byr90&t=350s) | **Relative positional encoding: vectores de clave y valor** | Se introduce el esquema relativo, que agrega vectores aprendidos de clave y de valor dentro del cálculo de atención en lugar de sumarlos al embedding. |
| [07:23](https://www.youtube.com/watch?v=JERXX2Byr90&t=443s) | **Ventana posicional de tamaño 2** | Con una ventana de tamaño 2, las distancias relativas mayores se agrupan en los vectores de los extremos, así que el modelo usa pocos vectores para cualquier posición de la secuencia. |
| [09:57](https://www.youtube.com/watch?v=JERXX2Byr90&t=597s) | **Colapso de posiciones y reutilización de vectores** | Se ilustra cómo las posiciones 4 y 3 comparten vectores como w0, w-1 y w1 según su distancia relativa, y cómo el mismo cálculo se aplica a los valores. |
| [11:32](https://www.youtube.com/watch?v=JERXX2Byr90&t=692s) | **Relativo dentro de la atención y respuesta a las preguntas** | Se aclara que la posición relativa se introduce en la capa de atención y no en el embedding, y que con esto no hace falta fijar las posiciones de antemano ni se limita la generalización. |
| [12:05](https://www.youtube.com/watch?v=JERXX2Byr90&t=725s) | **Constancia de 'the Rock' e hipótesis final** | El docente muestra que 'the Rock' usa siempre los mismos vectores relativos (0, 1, -1) sin importar su ubicación, y concluye que el relative positional encoding es una buena opción general para los transformers, respaldada por resultados del campo. |
