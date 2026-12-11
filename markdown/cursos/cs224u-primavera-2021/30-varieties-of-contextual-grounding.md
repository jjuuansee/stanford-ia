# Varieties of contextual grounding

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 30 de 63 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=3CTttlN8l4o)

## Resumen

El video es la parte 4 de una serie sobre comprensión del lenguaje con grounding. Christopher Potts sostiene que los hablantes buscan ser informativos en contexto y muestra ejemplos en referencia de colores, etiquetado y captioning de imágenes, traducción automática, navegación, robótica y OCR. La idea central es que el lenguaje se diseña para distinguir entre alternativas posibles.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** grounded language understanding, informatividad en contexto, referencia de colores en contexto, distractores, etiquetado discriminativo de imágenes, image captioning contextual, traducción automática pragmática, instrucciones de navegación pragmáticas, speaker y listener racional, inverse semantics, ambigüedad para el oyente, OCR con contraste contextual

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=3CTttlN8l4o&t=4s) | **Introducción: hablar de forma informativa en contexto** | Potts presenta la serie y plantea que los hablantes deberían ser informativos según el contexto en el que se comunican. |
| [00:35](https://www.youtube.com/watch?v=3CTttlN8l4o&t=35s) | **Referencia de colores en contexto** | Se explica la tarea en la que un hablante debe indicar un parche de color objetivo entre tres, y por qué decir solo 'blue' puede ser poco informativo. |
| [01:06](https://www.youtube.com/watch?v=3CTttlN8l4o&t=66s) | **Etiquetado discriminativo y captioning de imágenes** | Se muestra que etiquetar dos perros como 'dog' no los distingue, y que las descripciones deberían cambiar según los distractores del contexto. |
| [02:40](https://www.youtube.com/watch?v=3CTttlN8l4o&t=160s) | **Traducción automática e invarianza semántica** | Cohn-Gordon y Goodman proponen que las traducciones inglés-francés deben permitir recuperar la oración original, para distinguir 'chopped up' de 'chopped down'. |
| [03:45](https://www.youtube.com/watch?v=3CTttlN8l4o&t=225s) | **Instrucciones de navegación con pragmática** | Fried et al. comparan speakers y listeners base con versiones racionales que usan informatividad para dar y seguir instrucciones. |
| [04:48](https://www.youtube.com/watch?v=3CTttlN8l4o&t=288s) | **Robots y ambigüedad: inverse semantics** | Tellex y colegas muestran que un robot debe generar descripciones que reduzcan la ambigüedad para el humano, como 'hand me the white leg on the table'. |
| [05:50](https://www.youtube.com/watch?v=3CTttlN8l4o&t=350s) | **OCR de dígitos y contraste en contexto** | Potts muestra que dos 1 y 7 idénticos se leen distinto según cómo escribe cada persona, lo que sugiere usar el contraste contextual para clasificar. |
