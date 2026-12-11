# Homework 1: Word Relatedness

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 3 de 63 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=egEzcwbej1E)

## Resumen

El video es una guía del Homework 1 del curso CS224U sobre word relatedness: predecir qué tan relacionados están pares de palabras con scores alineados con juicios humanos, medido con correlación de Spearman. Explica el dataset de desarrollo y de test, la evaluación, los baselines (PPMI, LSA, t-test reweighting, BERT pooling, kNN) y cómo funciona el bake-off y la entrega en Gradescope.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** word relatedness, Spearman correlation, dataset de desarrollo, solapamiento de vocabulario, PPMI, LSA y dimensionalidad, t-test reweighting, BERT pooling y representaciones estáticas, kNN como función de distancia aprendida, baseline aleatorio y count, error analysis, bake-off y entrega en Gradescope

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=egEzcwbej1E) | **Introducción al Homework 1 y la tarea** | Se presenta el objetivo del homework: predecir scores de relatedness entre palabras que correlacionen con los humanos, medidos con Spearman. |
| [00:35](https://www.youtube.com/watch?v=egEzcwbej1E&t=35s) | **Dataset de desarrollo y uso libre** | Se describe el dev set como DataFrame de pares con scores humanos escalados a 0-1, usable para entrenar y explorar. |
| [01:38](https://www.youtube.com/watch?v=egEzcwbej1E&t=98s) | **Relación entre dev set y test set** | Se aclara que no hay pares repetidos entre dev y test, aunque sí solapamiento de palabras individuales, y el vocabulario de test es distinto. |
| [02:10](https://www.youtube.com/watch?v=egEzcwbej1E&t=130s) | **Cobertura de vocabulario y distribución de scores** | Se muestra cómo verificar que los VSMs cubran todas las palabras del test y cómo la distribución de scores del test se parece a la del dev. |
| [02:44](https://www.youtube.com/watch?v=egEzcwbej1E&t=164s) | **Pares repetidos con scores inconsistentes** | Se muestra cómo rankear pares por varianza de sus scores para decidir si filtrarlos o conservarlos, y que el test no tiene pares repetidos. |
| [03:15](https://www.youtube.com/watch?v=egEzcwbej1E&t=195s) | **Función de evaluación y baselines simples** | Se explica word_relatedness_evaluation, que devuelve predicciones y Spearman, y se comparan un count baseline y un sistema aleatorio. |
| [04:17](https://www.youtube.com/watch?v=egEzcwbej1E&t=257s) | **Análisis de errores con mejores y peores predicciones** | Se presentan funciones para ver los casos con mejores y peores predicciones frente a los scores humanos y así iterar el sistema. |
| [04:50](https://www.youtube.com/watch?v=egEzcwbej1E&t=290s) | **Pregunta 1: baseline con PPMI positivo** | Se pide implementar positive PMI como baseline fuerte, con un test que verifica la implementación. |
| [05:53](https://www.youtube.com/watch?v=egEzcwbej1E&t=353s) | **Pregunta 2: LSA y elección de dimensionalidad** | Se pide implementar una función para probar distintas dimensionalidades de LSA sobre un espacio dado y elegir la mejor. |
| [06:24](https://www.youtube.com/watch?v=egEzcwbej1E&t=384s) | **Pregunta 3: reweighting con t-test** | Se pide implementar la función de reweighting t-test, similar en espíritu a PMI, sin necesidad de la versión más optimizada. |
| [07:26](https://www.youtube.com/watch?v=egEzcwbej1E&t=446s) | **Pregunta 4: pooled BERT representations** | Se propone derivar representaciones estáticas desde BERT siguiendo a Bommasani et al. (2020), con código base y un test. |
| [07:58](https://www.youtube.com/watch?v=egEzcwbej1E&t=478s) | **Pregunta 5: funciones de distancia aprendidas con kNN** | Se plantea entrenar un k-nearest neighbors sobre los datos de desarrollo para predecir scores y reemplazar coseno o Euclidean. |
| [08:30](https://www.youtube.com/watch?v=egEzcwbej1E&t=510s) | **Sistema original y reporte textual** | Se explica que el sistema original vale tres puntos, puede combinar cualquier parte previa, y requiere descripción y mejor score de desarrollo. |
| [09:33](https://www.youtube.com/watch?v=egEzcwbej1E&t=573s) | **Bake-off: submission y entrega en Gradescope** | Se muestra cómo usar Create Bake-off Submission con un VSM y una función de distancia, generar el archivo y subirlo a Gradescope para evaluación automática. |
