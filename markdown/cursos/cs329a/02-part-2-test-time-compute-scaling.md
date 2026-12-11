# Part 2 · Test-Time Compute Scaling

**CS329A — Self-Improving AI Agents** · Clase 2 de 9 · 1 h 03 min · [Ver en YouTube](https://www.youtube.com/watch?v=-Ggc37xLj_Y)

## Resumen

Clase sobre inference scaling (test-time compute): cómo mejorar un LLM sin cambiar sus parámetros, usando repeated sampling, revisiones secuenciales y reward models. Se presentan los papers Large Language Monkeys, Scaling LLM Test-Time Compute Optimally y Archon, que combina técnicas de inferencia mediante búsqueda de arquitectura.

**Temas:** [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Repeated sampling, Coverage / pass@k, Power law de inference scaling, Long tail de problemas difíciles, Verificadores automáticos, Generation-verification gap, Majority voting, Outcome vs Process Reward Models, Beam search con PRM, Revisiones secuenciales vs muestreo paralelo, Fusion y critic, Archon y Bayesian optimization

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=-Ggc37xLj_Y) | **Las tres etapas y el inference scaling** | Se repasan pre-training, fine-tuning e inferencia, y se plantea mejorar el modelo en inferencia sin tocar sus parámetros. |
| [01:10](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=70s) | **Large Language Monkeys: repeated sampling** | Muestrear muchas veces con un verificador permite que modelos chicos superen a modelos más grandes, también en benchmarks como SWE-bench. |
| [04:56](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=296s) | **Scaling laws en inferencia: coverage y power law** | La coverage en función del número de muestras sigue una power law predecible en distintos modelos y tamaños. |
| [07:41](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=461s) | **Por qué aparece la power law** | Se explica con pass@k por problema y la necesidad de una cola larga de problemas difíciles. |
| [11:34](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=694s) | **Nuevo paradigma: más cómputo en inferencia** | El gasto ya no se concentra solo en pre-training; el cómputo de inferencia puede correr offline para mejorar respuestas. |
| [12:06](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=726s) | **Verificación automática por dominio** | Pruebas formales, unit tests y comparación de salidas (PyTorch vs CUDA en KernelBench) sirven como verificadores. |
| [15:18](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=918s) | **Dominios sin verificador y generation-verification gap** | Majority voting y reward models se estancan lejos de la coverage real, sobre todo en problemas difíciles. |
| [19:35](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=1175s) | **Discusión: mejorar verificadores y extensiones** | Los estudiantes proponen ideas como verificadores múltiples, filtrar respuestas incorrectas y combinar con búsqueda o RAG. |
| [26:58](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=1618s) | **Revisiones secuenciales y reward models** | Se compara muestreo paralelo con revisiones secuenciales y se distinguen outcome reward models y process reward models. |
| [30:09](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=1809s) | **Best-of-n y beam search guiado por PRM** | Un PRM puntúa cada paso para podar el árbol y expandir solo las ramas prometedoras; se discute cómo entrenarlo. |
| [33:19](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=1999s) | **Combinar paralelo y secuencial según dificultad** | Se define dificultad por pass@1 y se ve cómo la proporción óptima secuencial/paralela cambia según el problema. |
| [38:08](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=2288s) | **Test-time compute vs más pre-training** | En problemas fáciles y medios conviene más inferencia, pero en los más difíciles siguen ganando los modelos más grandes. |
| [42:25](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=2545s) | **Discusión: asignar el presupuesto de tokens** | Se debate cómo repartir el cómputo entre exploración paralela, cadenas secuenciales y tree search. |
| [45:43](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=2743s) | **Archon: arquitectura de inferencia optimizada** | Se plantea la búsqueda de arquitecturas que combinan modelos y técnicas de inferencia bajo un presupuesto dado. |
| [48:24](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=2904s) | **Técnicas: generation, fusion, critic y ranker** | Se describen las operaciones de inferencia y se muestra que la fusion supera incluso a la selección con Oracle. |
| [55:01](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=3301s) | **Generación y evaluación de unit tests** | El modelo genera unit tests y evalúa respuestas contra ellos, como en el ejemplo de balanceo de paréntesis. |
| [56:34](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=3394s) | **Arquitecturas encontradas y capas de inferencia** | Apilar capas de generation, critic, ranker y fuser mejora la precisión, como agregar capas en deep learning. |
| [59:43](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=3583s) | **Bayesian optimization y resultados de Archon** | Con un espacio de búsqueda acotado, Archon con modelos open source iguala o supera a modelos cerrados, incluso en versión general-purpose. |
