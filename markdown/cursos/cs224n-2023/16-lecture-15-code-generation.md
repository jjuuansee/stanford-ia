# Lecture 15 - Code Generation

**CS224N — NLP with Deep Learning (2023)** · Clase 16 de 23 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=JlK46EzImM8)

## Resumen

La clase presenta la síntesis de programas (program synthesis): generar un programa a partir de una especificación lógica, de ejemplos o de lenguaje natural. Conecta ese problema con la ambigüedad del lenguaje natural, el razonamiento pragmático y la evolución de Codex y AlphaCode, con sus métricas, técnicas de muestreo y límites actuales.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** program synthesis, especificaciones lógicas vs. ejemplos input/output, ambigüedad en síntesis por ejemplos (FlashFill), razonamiento pragmático y RSA, Codex y GitHub como datos de entrenamiento, pass@k y benchmark HumanEval, muestreo, temperatura y reranking por log-probabilidad, AlphaCode: muestreo masivo, GOLD y value conditioning, clustering de programas por comportamiento, composicionalidad como límite de los modelos, uso de herramientas externas (calculadora, Python, Toolformer)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JlK46EzImM8) | **Anuncios y logística del curso** | Se anuncian el milestone del proyecto, el cuidado de costos en Azure y AWS, una charla sobre entrenamiento de LLMs y la primera invited talk. |
| [01:10](https://www.youtube.com/watch?v=JlK46EzImM8&t=70s) | **Qué es program synthesis y cuándo conviene usarla** | Se define la síntesis de programas como un programa que escribe programas a partir de una especificación, y se discute por qué es útil cuando la verificación automática es posible. |
| [05:17](https://www.youtube.com/watch?v=JlK46EzImM8&t=317s) | **Especificaciones lógicas, ejemplos y FlashFill** | Se muestra cómo especificar un sort con fórmulas lógicas y con input/output, se ven sus ambigüedades y el caso de FlashFill en Excel. |
| [14:21](https://www.youtube.com/watch?v=JlK46EzImM8&t=861s) | **Ambigüedad del lenguaje natural y Winograd** | Se explica por qué el lenguaje natural es ambiguo a propósito por eficiencia y cómo el Winograd Schema Challenge pone a prueba el razonamiento sobre el mundo. |
| [16:55](https://www.youtube.com/watch?v=JlK46EzImM8&t=1015s) | **Razonamiento pragmático y modelo RSA** | Se presenta el modelo RSA como un juego recursivo entre hablante y oyente bayesianos, con ejemplos de cooperatividad y de resolución de referencias. |
| [23:46](https://www.youtube.com/watch?v=JlK46EzImM8&t=1426s) | **Síntesis de programas como comunicación pragmática** | Se modela la síntesis por ejemplos como un juego RSA sobre una matriz de programas y ejemplos, y se discute si conviene sesgar hacia programas más cortos. |
| [28:29](https://www.youtube.com/watch?v=JlK46EzImM8&t=1709s) | **Language modeling aplicado a código: de GPT-3 a Codex** | Se muestra que un modelo de lenguaje entrenado en texto también completa funciones de Python, y se presenta Codex como modelo entrenado con mucho código de GitHub. |
| [35:24](https://www.youtube.com/watch?v=JlK46EzImM8&t=2124s) | **Benchmark HumanEval, pass@k y muestreo** | Se describe el benchmark de 164 problemas con tests ocultos, la métrica pass@k, los resultados de Codex y el efecto de muestrear más programas con reranking. |
| [45:43](https://www.youtube.com/watch?v=JlK46EzImM8&t=2743s) | **Docstrings desde código y tipos de error** | Se analiza generar docstrings a partir de código, que resulta más difícil que la tarea inversa, y cómo los errores cambian de sintácticos a semánticos al escalar el modelo. |
| [51:02](https://www.youtube.com/watch?v=JlK46EzImM8&t=3062s) | **AlphaCode: muestreo masivo, GOLD y value conditioning** | Se describe el sistema de DeepMind para competencias de programación, con encoder-decoder, preentrenamiento, fine-tuning con GOLD y condicionamiento por correctitud. |
| [55:18](https://www.youtube.com/watch?v=JlK46EzImM8&t=3318s) | **Filtrado y clustering de soluciones generadas** | Se explica cómo se reducen 100.000 muestras a 10 envíos, filtrando por tests de ejemplo y agrupando programas por su comportamiento sobre inputs generados. |
| [1:01:44](https://www.youtube.com/watch?v=JlK46EzImM8&t=3704s) | **Escalado log-lineal y límites de la composicionalidad** | Se muestran los resultados de AlphaCode en Codeforces y su escalado con muestras y cómputo, y luego que la probabilidad de resolver tareas encadenadas decae exponencialmente. |
| [1:07:03](https://www.youtube.com/watch?v=JlK46EzImM8&t=4023s) | **Razonamiento pragmático de Codex y herramientas externas** | Se muestra que Codex interpreta la intención detrás de ejemplos ambiguos y luego se presenta el uso de calculadoras, intérpretes de Python y Toolformer como representación de herramientas externas. |
| [1:14:02](https://www.youtube.com/watch?v=JlK46EzImM8&t=4442s) | **Qué hacen realmente los programadores y el futuro del oficio** | Se argumenta que escribir código ocupa poco del tiempo de un programador frente a leer código, depurar y decidir qué construir. |
| [1:16:07](https://www.youtube.com/watch?v=JlK46EzImM8&t=4567s) | **Límites finales: código con bugs, seguridad y cierre** | Se señalan los riesgos de entrenar con código con bugs y de introducir vulnerabilidades de seguridad, y se cierra con la relación entre lenguaje natural ambiguo y lenguajes de programación rígidos. |
