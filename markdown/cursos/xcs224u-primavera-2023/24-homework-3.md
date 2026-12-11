# Homework 3

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 24 de 50 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=e73Ch08XhX0)

## Resumen

El video presenta el Assignment 3 del curso XCS224U, centrado en la generalización composicional y el benchmark ReCOGS, una tarea de semantic parsing que traduce oraciones simples a formas lógicas. Explica los splits de generalización, las preguntas de análisis de datos y evaluación, el interludio con los componentes de modelado, las ideas para un sistema original y las instrucciones para el bakeoff.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** generalización composicional, semantic parsing, formas lógicas, COGS y ReCOGS, splits de generalización, nombres propios en posiciones nuevas, equivalencia semántica de formas lógicas, in-context learning, DSP, fine-tuning de T5, tokenizer de Hugging Face, bakeoff

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=e73Ch08XhX0) | **Composicionalidad y la tarea ReCOGS** | Se introduce la generalización composicional, la diferencia entre COGS y ReCOGS y cómo las oraciones sintéticas se traducen a formas lógicas. |
| [02:38](https://www.youtube.com/watch?v=e73Ch08XhX0&t=158s) | **Splits de generalización de ReCOGS** | Se describen el train set, el dev set IID y las 21 categorías de generalización con ejemplos como nombres propios en posiciones nuevas y recursión CP. |
| [04:43](https://www.youtube.com/watch?v=e73Ch08XhX0&t=283s) | **Pregunta 1: nombres propios y roles semánticos** | Se pide escribir funciones de análisis de datos que extraigan pares nombre-rol y descubran qué roles juegan los nombres en train frente a los splits de generalización. |
| [06:17](https://www.youtube.com/watch?v=e73Ch08XhX0&t=377s) | **Interludio: componentes para entrenar ReCOGS** | Se presentan el tokenizer de Hugging Face, el dataset de PyTorch, el modelo preentrenado de Zhen, la loss, el wrapper y la interfaz ReCOGSModel. |
| [08:23](https://www.youtube.com/watch?v=e73Ch08XhX0&t=503s) | **Pregunta 2: explorar predicciones del modelo** | Se usa el modelo preentrenado tal cual para implementar category_assess y comprobar que falla con nombres en posiciones desconocidas. |
| [09:24](https://www.youtube.com/watch?v=e73Ch08XhX0&t=564s) | **Evaluación por equivalencia semántica** | Se explica que los nombres de variables ligadas no importan y el orden de las conjunciones tampoco, pero la consistencia de los nombres de variables sí. |
| [11:31](https://www.youtube.com/watch?v=e73Ch08XhX0&t=691s) | **Pregunta 3: in-context learning con DSP** | Se propone escribir un primer programa DSP con demostraciones para generar formas lógicas y se advierte que los LLM casi aciertan pero no son exactos. |
| [13:05](https://www.youtube.com/watch?v=e73Ch08XhX0&t=785s) | **Pregunta 4: sistema original y restricciones** | Se fijan las reglas de no entrenar con ejemplos de los splits de generalización y se listan opciones como DSP, más entrenamiento, T5 o entrenamiento desde cero. |
| [15:49](https://www.youtube.com/watch?v=e73Ch08XhX0&t=949s) | **Bakeoff: entrega del archivo de predicciones** | Se explica cómo agregar la columna prediction al TSV de test de generalización y escribir el archivo para subirlo al autograder de Gradescope. |
