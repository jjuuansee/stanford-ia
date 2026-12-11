# Markov Networks 1 - Overview

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 30 de 60 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=neeaJb3wCYw)

## Resumen

La clase introduce las Markov networks (o Markov random fields) como un modelo basado en variables que extiende los factor graphs con probabilidad, normalizando los pesos de las asignaciones para obtener una distribución conjunta. Explica cómo calcular probabilidades marginales, por qué no coinciden con la asignación de máximo peso, y muestra ejemplos como el modelo de Ising y la eliminación de ruido en imágenes. Cierra comparando Markov networks con los CSP.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** Markov network / Markov random field, Factor graph, Distribución conjunta, Normalización de pesos, Función de partición (partition function), Probabilidad marginal, Asignación de máximo peso (MAP), Modelo de Ising, Observation potential, Factores de transición, Seguimiento de objetos, CSP vs Markov networks

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=neeaJb3wCYw) | **Markov networks como modelo basado en variables** | Se presenta a las Markov networks como el segundo tipo de modelo basado en variables, después de los CSP, y como puente entre factor graphs y probabilidad. |
| [00:36](https://www.youtube.com/watch?v=neeaJb3wCYw&t=36s) | **Factor graphs y seguimiento de objetos** | Se recuerda qué es un factor graph (variables y factores con pesos no negativos) y se modela con un ejemplo de tracking de la trayectoria de un objeto a partir de lecturas ruidosas. |
| [02:13](https://www.youtube.com/watch?v=neeaJb3wCYw&t=133s) | **De pesos a probabilidades: normalización y partition function** | Se explica cómo convertir los pesos de las asignaciones en una distribución conjunta dividiendo por la constante de normalización Z, con el ejemplo numérico donde Z es 26. |
| [04:22](https://www.youtube.com/watch?v=neeaJb3wCYw&t=262s) | **Probabilidades marginales sobre variables** | Se define la probabilidad marginal como la suma de probabilidades de todas las asignaciones consistentes con una variable igual a un valor, y se calcula para x2 en el ejemplo de tracking. |
| [06:58](https://www.youtube.com/watch?v=neeaJb3wCYw&t=418s) | **Asignación de máximo peso vs marginal** | Se muestra que la asignación más probable para x2 según la marginal (1) difiere de la del máximo peso global (2), porque depende del tipo de pregunta que se haga. |
| [08:00](https://www.youtube.com/watch?v=neeaJb3wCYw&t=480s) | **Modelo de Ising y transiciones de fase** | Se describe el modelo de Ising como modelo de ferromagnetismo con espines ±1 y factores que favorecen vecinos con el mismo signo, y cómo el parámetro beta cambia el grado de coherencia del sistema. |
| [10:46](https://www.youtube.com/watch?v=neeaJb3wCYw&t=646s) | **Eliminación de ruido en imágenes con Markov networks** | Se presenta un ejemplo simplificado de denoising en una imagen de 3x5 usando observation potentials como restricciones duras y factores de transición entre píxeles vecinos. |
| [12:27](https://www.youtube.com/watch?v=neeaJb3wCYw&t=747s) | **Resumen y comparación con CSP** | Se resume que las Markov networks son factor graphs con normalización, y se contrasta con los CSP: en CSP se busca el máximo peso, mientras que en Markov networks se analiza la distribución completa y sus marginales. |
