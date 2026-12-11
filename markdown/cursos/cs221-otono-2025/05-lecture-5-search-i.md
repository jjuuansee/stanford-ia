# Lecture 5: Search I

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 5 de 20 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=fPESauMaJYA)

## Resumen

Clase introductoria a search como forma de razonamiento en un mundo determinístico. Se formalizan los search problems (estado inicial, successors, is end, costos) y se comparan algoritmos exactos (exhaustive search, dynamic programming) y aproximados (best of n, beam search), cerrando con una aplicación a test-time compute en language models.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** search problem, start state, successors, is end, future cost, exhaustive search, dynamic programming, memoization, best of n, beam search, policy y rollout, test-time compute

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fPESauMaJYA) | **Repaso de ML y por qué estudiar search** | Se contrasta el predictor reflexivo del ML con problemas que requieren razonamiento y planificación, y se cita la Bitter Lesson de Sutton: search y learning son los métodos que escalan con cómputo. |
| [05:19](https://www.youtube.com/watch?v=fPESauMaJYA&t=319s) | **Definición de un search problem** | Con el ejemplo de la calle con tram se definen start state, successors (acción, costo, estado siguiente) e is end, y el objetivo de minimizar el costo total. |
| [11:06](https://www.youtube.com/watch?v=fPESauMaJYA&t=666s) | **Diseño del estado: tickets y restricciones** | Se extiende el problema con tickets limitados y la prohibición de usar el tram dos veces seguidas, mostrando que el estado debe contener la información necesaria y mantenerse chico. |
| [18:00](https://www.youtube.com/watch?v=fPESauMaJYA&t=1080s) | **Modelado versus algoritmo** | Se enfatiza que el modelado es formalizar el problema (de forma lossy) y delegar la solución a un algoritmo general, respondiendo preguntas sobre restricciones. |
| [20:41](https://www.youtube.com/watch?v=fPESauMaJYA&t=1241s) | **Future cost y recurrencia de exhaustive search** | Se define el future cost como el mínimo sobre los successors de costo inmediato más future cost, y se lo ilustra en el pizarrón. |
| [26:10](https://www.youtube.com/watch?v=fPESauMaJYA&t=1570s) | **Implementación y complejidad de exhaustive search** | Se recorre el código recursivo, se ve que explora estados repetidos, con tiempo exponencial y memoria lineal en el largo de la solución. |
| [33:10](https://www.youtube.com/watch?v=fPESauMaJYA&t=1990s) | **Ciclos, umbral de pasos y costos infinitos** | Se muestra cómo evitar ciclos agregando el número de pasos al estado, con un umbral en is end y costo infinito para estados inválidos. |
| [37:21](https://www.youtube.com/watch?v=fPESauMaJYA&t=2241s) | **Dynamic programming: exhaustive search con caché** | Se introduce la memoización con tres líneas de código nuevas, se resuelve el problema para 100 ubicaciones y se ve el caché con las soluciones de cada estado. |
| [44:52](https://www.youtube.com/watch?v=fPESauMaJYA&t=2692s) | **Cuándo conviene usar dynamic programming** | Funciona si los estados caben en memoria y hay muchos caminos hacia un mismo estado (estructura tipo lattice); si cada camino es independiente no ayuda. |
| [50:00](https://www.youtube.com/watch?v=fPESauMaJYA&t=3000s) | **Búsqueda aproximada y best of n** | Cuando el espacio de estados es intractable se usan heurísticas; best of n hace rollouts con una policy uniforme y se queda con el mejor, siendo embarrassingly parallel. |
| [57:50](https://www.youtube.com/watch?v=fPESauMaJYA&t=3470s) | **Beam search** | Se mantienen beam width candidatos parciales, se expanden todas sus acciones y se podan a los mejores, con el código y un ejemplo con ancho 2. |
| [1:08:14](https://www.youtube.com/watch?v=fPESauMaJYA&t=4094s) | **Elección del beam width y comparación** | Se discute qué beam width usar, el caso greedy y exhaustivo, y se compara beam search con best of n y particle filtering. |
| [1:11:27](https://www.youtube.com/watch?v=fPESauMaJYA&t=4287s) | **Test-time compute con language models** | Se plantea la generación de un LLM como search problem (estado = prompt más prefijo, costo = -log prob) y se aplica best of n con un verifier usando Qwen3 0.6B. |
| [1:19:54](https://www.youtube.com/watch?v=fPESauMaJYA&t=4794s) | **Resumen y conexión con learning** | Se resumen los algoritmos exactos y aproximados, la sinergia entre costos aprendidos y search, y se adelanta el tratamiento de ciclos en la próxima clase. |
