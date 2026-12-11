# Recipe for Training Helpful Chatbots

**CS25 — Transformers United** · Clase 22 de 50 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=mcep6W8oB1I)

## Resumen

La charla presenta H4, el proyecto de Hugging Face para replicar la receta de InstructGPT (SFT, reward model y RLHF) con modelos open source. Repasa cómo se diseñaron los datasets humanos y sintéticos, el modelo Zephyr-7B entrenado con DPO, y cómo evaluar chatbots, incluido el uso de GPT-4 como evaluador y sus sesgos.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Supervised fine-tuning (SFT), RLHF, Reward model, DPO (Direct Preference Optimization), Instruction demonstration data, Datos sintéticos (UltraChat, UltraFeedback), Zephyr-7B, Benchmarks: MT-bench, AlpacaEval, Elo, Sesgo posicional de GPT-4, Red-teaming, Model collapse, Doping entre entrenamiento y evaluación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mcep6W8oB1I) | **Presentación del proyecto H4 y pipeline de InstructGPT** | Se presenta el objetivo de H4 de replicar la receta de alineación de InstructGPT sobre un modelo open source, con sus tres pasos: SFT, reward model y RL. |
| [03:47](https://www.youtube.com/watch?v=mcep6W8oB1I&t=227s) | **Datasets sintéticos para SFT: Self-Instruct, UltraChat y CAMEL** | Se comparan formas de generar datos de instrucciones con modelos, desde el bootstrapping hasta el roleplaying, frente a los datos escritos por humanos. |
| [08:31](https://www.youtube.com/watch?v=mcep6W8oB1I&t=511s) | **Decisión de usar datos humanos y distribución de tareas** | Se justifica el uso de anotadores humanos, el tamaño del dataset SFT y cómo se replicó la distribución de tareas de InstructGPT reemplazando la categoría other por código. |
| [13:46](https://www.youtube.com/watch?v=mcep6W8oB1I&t=826s) | **Ejemplos del dataset SFT y elección del proveedor** | Se comparan Surge, Scale AI y AWS Ground Truth en el piloto, se elige Surge por la menor varianza en la longitud de los prompts y se describe el perfil de los anotadores. |
| [15:54](https://www.youtube.com/watch?v=mcep6W8oB1I&t=954s) | **Dataset de preferencias humanas para RLHF: diseño inicial** | Se define el formato de comparación de respuestas, el piloto con vendors y la dificultad de acuerdo entre anotadores, incluido el propio equipo interno. |
| [20:08](https://www.youtube.com/watch?v=mcep6W8oB1I&t=1208s) | **Multi-turn, guías de OpenAI y escala de ranking** | Se decide un dataset multi-turn de 20.000 diálogos, se priorizan tareas factuales y helpfulness sobre honestidad, y se pasa a una escala de 1 a 4 tras el lanzamiento de LLaMA2. |
| [26:28](https://www.youtube.com/watch?v=mcep6W8oB1I&t=1588s) | **Zephyr-7B: destilación de alineación con datos sintéticos** | Se recrean los pasos de InstructGPT con UltraChat para SFT, UltraFeedback rankeado por GPT-4 y DPO como alternativa a RLHF. |
| [29:04](https://www.youtube.com/watch?v=mcep6W8oB1I&t=1744s) | **Taxonomía de entrenamiento y benchmarks de chatbots** | Se revisan los cuatro tipos de aprendizaje de los LLM y los leaderboards existentes (Elo, AlpacaEval, Chatbot Arena, MT-bench), junto con los vacíos en reward models y red-teaming. |
| [37:29](https://www.youtube.com/watch?v=mcep6W8oB1I&t=2249s) | **Resultados de SFT: benchmarks, longitud y escalado de datos** | Se comparan los resultados de LLaMA2 13B entrenado con el dataset de Surge frente a LIMA y Open Assistant, y se observa la saturación con pocos miles de ejemplos. |
| [42:44](https://www.youtube.com/watch?v=mcep6W8oB1I&t=2564s) | **Ablations de Zephyr: SFT, DPO y combinación** | Se muestra que aplicar DPO sin SFT falla, que SFT solo logra gran parte del rendimiento y que la mejor receta es SFT seguido de DPO con datos sintéticos. |
| [45:21](https://www.youtube.com/watch?v=mcep6W8oB1I&t=2721s) | **GPT-4 como evaluador: sesgos y limitaciones** | Se describen el sesgo posicional hacia la primera respuesta, la preferencia por modelos entrenados con datos de GPT-4 y la baja correlación con humanos en tareas de razonamiento y código. |
| [49:33](https://www.youtube.com/watch?v=mcep6W8oB1I&t=2973s) | **Conclusiones y trabajo del equipo H4** | Se resumen los hallazgos sobre datos, SFT, RLHF y evaluación, y se mencionan publicaciones del equipo y la participación de la speaker en un board de la ONU. |
| [51:44](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3104s) | **Preguntas: temperatura, sampling y red-teaming a escala** | Se responde que conviene variar top-p y top-k en lugar de la temperatura, y se proponen métodos como GPTFUZZER para hacer red-teaming automático con LLM. |
| [55:35](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3335s) | **Amenazas emergentes y publicación de datasets de daño** | Se habla de capacidades emergentes como chain of thought y la manipulación, y de cómo publicar datasets de red-teaming solo después de asegurar los modelos. |
| [57:44](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3464s) | **Model collapse y contaminación por datos sintéticos** | Se discute el riesgo de colapso al entrenar con datos generados por LLM y cómo el doping entre entrenamiento y evaluación puede inflar los benchmarks. |
| [59:18](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3558s) | **Licencias, caso Daxter y costo del proyecto** | Se aclara que el modelo tiene licencia restrictiva, se menciona el caso de Daxter que migró de GPT-4 a Mistral y se estima en medio millón de dólares el costo de comprar los datos humanos. |
| [1:02:02](https://www.youtube.com/watch?v=mcep6W8oB1I&t=3722s) | **Sesgo posicional de GPT-4 y mitigación con shuffling** | Se discute la escala de evaluación usada y se explica que el sesgo posicional se mitiga mostrando cada modelo de forma equitativa a izquierda y derecha. |
| [1:07:17](https://www.youtube.com/watch?v=mcep6W8oB1I&t=4037s) | **Preguntas sobre el reward model y el volumen de datos RLHF** | Se aclara cómo se entrena el reward model con los scores humanos y por qué RLHF requiere unos 100.000 ejemplos de preferencias frente a los 10.000 de SFT. |
