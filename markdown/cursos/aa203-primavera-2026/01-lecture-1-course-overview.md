# Lecture 1: Course Overview

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 1 de 19 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=Au2stLALZew)

## Resumen

Primera clase del curso AA203 de Stanford, dictada por Marco Pavone. Presenta la logística y evaluación del curso, motiva el control óptimo y basado en aprendizaje, y recorre el temario (open loop, closed loop, MPC, imitation learning y reinforcement learning). Luego formaliza el problema de optimal control (modelo, restricciones, performance measure) y adelanta el paso a la optimización clásica.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** optimal control, closed loop vs open loop, ecuaciones diferenciales ordinarias (ODE), performance measure (terminal cost + stage cost), trayectoria admisible, policy, dynamic programming, Hamilton-Jacobi-Bellman, model predictive control (MPC), imitation learning, reinforcement learning, condiciones necesarias de optimalidad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Au2stLALZew) | **Presentación del instructor y evaluación** | Marco Pavone se presenta y explica la estructura de notas: cuatro problem sets (80%), examen final (20%) y puntos extra por participar en Ed. |
| [01:40](https://www.youtube.com/watch?v=Au2stLALZew&t=100s) | **Late days, materiales y recitaciones** | Se explican los seis late days, los apuntes y referencias del curso y las recitaciones de los viernes durante las primeras cuatro semanas. |
| [03:17](https://www.youtube.com/watch?v=Au2stLALZew&t=197s) | **Prerrequisitos y homework 0** | Se detallan los conocimientos previos (cálculo, álgebra lineal, optimización, ML, control), el homework 0 como autodiagnóstico y la dificultad del curso, que prioriza amplitud sobre profundidad. |
| [06:27](https://www.youtube.com/watch?v=Au2stLALZew&t=387s) | **Preguntas sobre la mecánica del curso** | Respuestas breves sobre el calendario de entrega de las tareas. |
| [07:33](https://www.youtube.com/watch?v=Au2stLALZew&t=453s) | **Qué es un sistema de control en lazo cerrado** | Se presenta el esquema de sistema, sensor, referencia y controlador, con ejemplos como el auto, la temperatura de una habitación y la ducha, y la idea de modelar de forma pragmática. |
| [11:45](https://www.youtube.com/watch?v=Au2stLALZew&t=705s) | **Desiderata del control clásico y sus límites** | Se repasan estabilidad, tracking, rechazo de perturbaciones y robustez, y se señala lo que falta: performance, planning y learning. |
| [15:23](https://www.youtube.com/watch?v=Au2stLALZew&t=923s) | **Historia del control óptimo: Bellman y Pontryagin** | Se introduce el control óptimo y basado en aprendizaje, con su origen en la Guerra Fría y los dos pioneros. |
| [16:57](https://www.youtube.com/watch?v=Au2stLALZew&t=1017s) | **Temario: open loop, closed loop y MPC** | Se recorre la primera mitad del curso: métodos open loop (directos e indirectos), dynamic programming, HJB y reachability, y MPC como puente entre ambos. |
| [21:11](https://www.youtube.com/watch?v=Au2stLALZew&t=1271s) | **Segunda mitad: control basado en datos** | Se presentan identificación de modelos, imitation learning y reinforcement learning (model-based y model-free), y cómo se combinan en la práctica. |
| [24:18](https://www.youtube.com/watch?v=Au2stLALZew&t=1458s) | **Objetivos del curso y noción de optimalidad** | Se plantea un marco unificado para elegir la herramienta correcta, y una pregunta sobre cómo se define optimalidad y cómo se hace el trade-off entre objetivos. |
| [27:00](https://www.youtube.com/watch?v=Au2stLALZew&t=1620s) | **Ingredientes del problema de optimal control** | Se enuncian los tres componentes: modelo matemático del sistema, restricciones y criterio de performance. |
| [28:34](https://www.youtube.com/watch?v=Au2stLALZew&t=1714s) | **Modelo dinámico: ODEs y predicción del futuro** | Se define el estado y el control, y se muestra por discretización que una ODE permite predecir el estado futuro, con notación vectorial y dependencia explícita del tiempo. |
| [34:01](https://www.youtube.com/watch?v=Au2stLALZew&t=2041s) | **Ejemplo del double integrator** | Se muestra cómo pasar un sistema de segundo orden a primer orden agregando estados y cómo escribirlo en forma matricial lineal. |
| [38:15](https://www.youtube.com/watch?v=Au2stLALZew&t=2295s) | **Restricciones y trayectorias admisibles** | Se describen restricciones iniciales, terminales, de estado y de control, y los conceptos de control y trayectoria admisibles. |
| [40:52](https://www.youtube.com/watch?v=Au2stLALZew&t=2452s) | **Performance measure: costo terminal y por etapa** | Se explica el costo como suma de un término terminal y una integral de costo por etapa, con ejemplos de tracking y esfuerzo de control, y el rol del tiempo final libre. |
| [48:21](https://www.youtube.com/watch?v=Au2stLALZew&t=2901s) | **Problema de optimización de dimensión infinita** | Se formula el problema como minimizar sobre funciones del tiempo, se justifica la estructura aditiva y se discuten existencia, unicidad y mínimos locales. |
| [53:07](https://www.youtube.com/watch?v=Au2stLALZew&t=3187s) | **Notación: control vs ciencias de la computación** | Se aclara la equivalencia entre minimizar costo y maximizar reward, y entre x/u/J y s/a/r. |
| [55:15](https://www.youtube.com/watch?v=Au2stLALZew&t=3315s) | **Control open loop vs closed loop (policy)** | Se distingue entre optimizar u(t) ciegamente y optimizar una policy que depende del estado, con la idea de receding horizon. |
| [59:33](https://www.youtube.com/watch?v=Au2stLALZew&t=3573s) | **Formulación en tiempo discreto** | Se presenta la versión discreta con ecuaciones de actualización y sumatoria, y su vínculo con los Markov decision processes. |
| [1:01:09](https://www.youtube.com/watch?v=Au2stLALZew&t=3669s) | **Preguntas sobre open loop y perturbaciones** | Se aclara la diferencia entre open y closed loop, el uso de MPC y cómo modelar disturbances de forma estocástica o de peor caso. |
| [1:04:48](https://www.youtube.com/watch?v=Au2stLALZew&t=3888s) | **Juegos diferenciales: el homicidal chauffeur** | Se adelanta el problema del peatón y el auto como ejemplo de perturbación de peor caso que se resolverá más adelante. |
| [1:06:53](https://www.youtube.com/watch?v=Au2stLALZew&t=4013s) | **Optimización clásica sin restricciones** | Se plantea retomar la optimización clásica, con mínimos locales y globales y la condición necesaria de gradiente nulo, como paso previo al control óptimo. |
