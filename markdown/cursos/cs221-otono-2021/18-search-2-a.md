# Search 2 - A*

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 18 de 60 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=HEs1ZCvLH2s)

## Resumen

Clase de repaso y avance sobre search en CS221: se revisan los algoritmos de búsqueda (DFS, BFS, DP y UCS) con el problema de las ciudades, y se prueba la correctitud de uniform cost search. Después se introduce aprendizaje de costos con structured perceptron y, por último, A* con heurísticas consistentes y relajación de problemas.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** State (estado como resumen suficiente del pasado), Uniform cost search, Programación dinámica sobre grafos con ciclos, Prueba de correctitud de UCS, Aprendizaje de costos como problema inverso de search, Structured perceptron, Features de caminos (Collins' algorithm), A* y costo modificado con heurística, Heurística consistente y admisible, Relajación de problemas para generar heurísticas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=HEs1ZCvLH2s) | **Anuncios y plan de la clase** | Se avisa que ya están online las soluciones de exámenes viejos y se propone repasar search antes de pasar a temas de learning. |
| [00:36](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=36s) | **Repaso: problema de las ciudades y algoritmos** | Se plantea viajar de la ciudad 1 a la n yendo hacia adelante y volver hacia atrás con costos no nulos, y se evalúa qué algoritmos sirven (DFS, BFS, DP, UCS). |
| [07:19](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=439s) | **Concepto de state y formalismo de search problems** | Se repasa que el state resume las acciones pasadas necesarias para decidir óptimamente y se recuerda la formalización con s_start, actions, cost, successor y end. |
| [10:59](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=659s) | **Implementación de uniform cost search en código** | Se implementa UCS con una priority queue para la frontera, se verifica que da el mismo valor que DP y se comenta su complejidad O(n log n). |
| [15:40](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=940s) | **Prueba de correctitud de uniform cost search** | Se demuestra por contradicción que el past cost de un estado extraído de la frontera es el costo mínimo, usando que cualquier camino alternativo debe salir del conjunto explorado. |
| [19:25](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=1165s) | **Comparación entre DP y uniform cost search** | DP admite costos negativos pero no ciclos y corre en O(n), mientras UCS admite ciclos con costos no negativos en O(n log n), y se menciona Bellman-Ford para casos con costos negativos. |
| [20:27](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=1227s) | **Aprendizaje de costos como problema inverso** | Se plantea el problema del transporte walk/tram donde se conoce el camino óptimo pero no los costos, y se lo relaciona con aprender funciones de costo a partir de demostraciones. |
| [24:40](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=1480s) | **Structured perceptron: actualización de pesos** | Se enmarca la tarea como predicción de caminos con pesos por acción, y se explica bajar el peso del camino verdadero y subir el del predicho hasta converger. |
| [38:22](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=2302s) | **Implementación del structured perceptron** | Se generan ejemplos de entrenamiento con pesos verdaderos 1 y 2, se corre el perceptrón y se analiza qué pasa con 1-3, 1-4 y 1-5 según los datos disponibles. |
| [51:31](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=3091s) | **Features de caminos y algoritmo de Collins** | Se generaliza el costo como producto w por features del camino, y se menciona el algoritmo de Collins usado en part-of-speech tagging y machine translation, junto con la discusión sobre óptimos locales. |
| [53:06](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=3186s) | **Motivación de A* y costos modificados** | Se contrasta UCS, que explora uniformemente, con A*, que usa past cost más una heurística h(s) para moverse hacia el estado final, redefiniendo el costo como cost + h(s') - h(s). |
| [1:04:09](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=3849s) | **Heurísticas: consistencia, corrección y eficiencia** | Se define la heurística consistente con triangle inequality y h(s_end)=0, se demuestra que A* es correcto y más eficiente que UCS, y se llega a la admisibilidad. |
| [1:16:13](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=4573s) | **Relajación de problemas para construir heurísticas** | Se explica cómo obtener heurísticas quitando restricciones, como derribar paredes para usar distancia Manhattan o permitir solapamiento en el 8-puzzle. |
| [1:21:27](https://www.youtube.com/watch?v=HEs1ZCvLH2s&t=4887s) | **Cierre y diapositivas pendientes** | Se cierra la clase por falta de tiempo y se posponen las últimas diapositivas para la próxima clase. |
