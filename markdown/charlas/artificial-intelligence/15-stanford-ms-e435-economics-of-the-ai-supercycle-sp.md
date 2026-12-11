# Stanford MS&E435 Economics of the AI Supercycle | Spring 2026 | Enterprise Internal Knowledge

**Artificial Intelligence** · Clase 15 de 58 · 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=LRGX-gTegVA)

## Resumen

Yash Patel, fundador de Applied Compute y ex investigador de post-training en OpenAI, repasa la evolución de los modelos de lenguaje, desde el deep learning y los transformers hasta los modelos de razonamiento. Explica por qué el RL con recompensas verificables, la continual learning y la especialización de modelos en empresas son las próximas fronteras.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** AlexNet y el salto del deep learning con GPUs e ImageNet, Self-attention y arquitectura Transformer, Pre-training con next-token prediction, Scaling laws (Kaplan y Chinchilla), RLHF y preference tuning, Modelos de razonamiento y test-time compute, RL con recompensas verificables (RLVR), Evals como hoja de ruta de entrenamiento, Especialización de modelos para empresas, Continual learning y aprendizaje con recompensas escasas, Datos sintéticos y RL environments, Arquitecturas no-Transformer (Mamba)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=LRGX-gTegVA) | **Presentación de Yash Patel y su trayectoria** | Se presenta al invitado y cuenta su paso de Stanford a OpenAI, el origen de Applied Compute y el gap entre modelos generales y datos empresariales. |
| [01:13](https://www.youtube.com/watch?v=LRGX-gTegVA&t=73s) | **Historia del deep learning desde AlexNet** | Se ubica AlexNet como punto de quiebre del deep learning, con GPUs y ImageNet, y se contrasta con el feature engineering manual previo. |
| [05:52](https://www.youtube.com/watch?v=LRGX-gTegVA&t=352s) | **Transformers, attention y pre-training** | Se explica por qué el Transformer escala mejor que las RNN y LSTM, el entrenamiento por next-token prediction y las scaling laws de Kaplan y Chinchilla. |
| [08:29](https://www.youtube.com/watch?v=LRGX-gTegVA&t=509s) | **Del modelo base al asistente: RLHF y razonamiento** | Se describe cómo el preference tuning convierte un modelo base en asistente y cómo el chain of thought emerge de RL con compute masivo en modelos como o1. |
| [10:36](https://www.youtube.com/watch?v=LRGX-gTegVA&t=636s) | **Cuellos de botella: datos, continual learning y RL** | Se repasa cómo el cuello de botella fue pasando de compute a arquitectura y datos, y se plantea el continual learning como el próximo desafío. |
| [12:10](https://www.youtube.com/watch?v=LRGX-gTegVA&t=730s) | **Por qué código y generación de slides con RLVR** | Se explica que código y matemática son ideales para RLVR porque se pueden verificar, y cómo combinar recompensas funcionales con un reward model de estética. |
| [14:42](https://www.youtube.com/watch?v=LRGX-gTegVA&t=882s) | **Pre-training vs. post-training y escasez de datos** | Se comparan ambas etapas, se discute el agotamiento de datos de internet y el rol de los datos sintéticos y los RL environments. |
| [17:48](https://www.youtube.com/watch?v=LRGX-gTegVA&t=1068s) | **Evals: definir qué es bueno y malo** | Se explica por qué los evals guían la hoja de ruta de los labs, cómo RL optimiza sobre ellos y por qué cada empresa necesita sus propios evals. |
| [21:22](https://www.youtube.com/watch?v=LRGX-gTegVA&t=1282s) | **Applied Compute y el caso DoorDash** | Se cuenta el origen de la empresa y cómo se mejoró la extracción de menús de DoorDash usando un VLM optimizado directamente contra la tasa de error. |
| [23:59](https://www.youtube.com/watch?v=LRGX-gTegVA&t=1439s) | **Especializar modelos vs. esperar al próximo modelo** | Se argumenta que el ROI de entrenar modelos propios con RL es alto aunque salgan modelos más grandes, y se estima el costo relativo de pre-training y post-training. |
| [26:03](https://www.youtube.com/watch?v=LRGX-gTegVA&t=1563s) | **Agentes en productos: Windsurf, Ramp y harness** | Se dan ejemplos de modelos pequeños entrenados con RL para tareas específicas, y se habla de harness, contexto y ensambles de modelos. |
| [29:43](https://www.youtube.com/watch?v=LRGX-gTegVA&t=1783s) | **Continual learning con Cursor y context-based learning** | Se muestra cómo Cursor entrena online con señales implícitas de telemetría y cómo Applied Compute aprende de trazas pasadas sin actualizar pesos. |
| [32:51](https://www.youtube.com/watch?v=LRGX-gTegVA&t=1971s) | **¿Los Transformers seguirán dominando?** | Se debate si la arquitectura Transformer seguirá siendo dominante frente a alternativas como Mamba, con posiciones de Ilya Sutskever y Yann LeCun. |
| [35:59](https://www.youtube.com/watch?v=LRGX-gTegVA&t=2159s) | **Escasez de compute, hardware y mercado de datos** | Se analizan el límite de compute y energía, el margen de Nvidia, la posibilidad de chips propios y la dificultad creciente del mercado de datos para RL. |
| [40:11](https://www.youtube.com/watch?v=LRGX-gTegVA&t=2411s) | **Preguntas rápidas: próxima idea y apuestas** | Se responde qué construiría si no estuviera en Applied Compute, qué apuestas hace a largo plazo y qué tendencias considera sobrevaloradas. |
| [42:46](https://www.youtube.com/watch?v=LRGX-gTegVA&t=2566s) | **Producto favorito y cierre de la charla** | Se comenta el uso de Image GPT como herramienta de visualización y se cierra la charla con agradecimientos. |
