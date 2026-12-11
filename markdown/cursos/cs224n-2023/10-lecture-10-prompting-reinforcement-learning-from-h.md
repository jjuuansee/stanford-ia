# Lecture 10 - Prompting, Reinforcement Learning from Human Feedback

**CS224N — NLP with Deep Learning (2023)** · Clase 10 de 23 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=SXpJ9EmG3s4)

## Resumen

La clase explica cómo se pasa de un modelo de lenguaje que solo predice la siguiente palabra a asistentes como ChatGPT. Recorre GPT-1, GPT-2 y GPT-3, el prompting con zero-shot, few-shot y chain-of-thought, el instruction fine-tuning y el RLHF con sus límites, como el reward hacking.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** next-token prediction, zero-shot learning, few-shot learning, in-context learning, chain-of-thought prompting, instruction fine-tuning, RLHF, reward model, policy gradient, penalización KL, reward hacking, Constitutional AI

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SXpJ9EmG3s4) | **Logística del curso y apertura de la clase** | Se repasan entregas del proyecto, la assignment 5 y la encuesta de feedback antes de presentar el tema de la clase. |
| [01:40](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=100s) | **Modelos de lenguaje como world models y asistentes** | Se argumenta que entrenar un LM sobre todo el texto del mundo lo lleva a modelar agentes, creencias y conocimiento, y se plantea la brecha hasta un asistente general. |
| [05:23](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=323s) | **GPT-1 y GPT-2: escalado de modelo y de datos** | Se comparan GPT-1 (117M parámetros, 4.6 GB de libros) y GPT-2 (1.5B parámetros, WebText de 40 GB filtrado con upvotes de Reddit). |
| [07:30](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=450s) | **Zero-shot en GPT-2: prompting sin entrenamiento** | Se muestra cómo forzar QA, clasificación por probabilidad de secuencias (Winograd) y resumen con el token TL;DR, sin gradient updates. |
| [11:37](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=697s) | **GPT-3 y few-shot como aprendizaje en contexto** | Se presenta GPT-3 con 175B parámetros y se muestra cómo dar ejemplos en el prompt mejora el desempeño, incluso emergente con la escala, en tareas como unscrambling de palabras. |
| [16:23](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=983s) | **Límites del prompting y chain-of-thought** | Se discuten los límites de la ventana de contexto y de las tareas difíciles, y se introduce chain-of-thought mostrando razonamiento paso a paso en los ejemplos. |
| [20:34](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=1234s) | **Zero-shot chain-of-thought con 'let's think step by step'** | Se muestra que agregar una frase simple como 'let's think step by step' hace que el modelo razone sin ejemplos, con mejoras fuertes en benchmarks aritméticos. |
| [22:08](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=1328s) | **Prompt engineering y balance del prompting** | Se describe el prompt engineering como práctica emergente (jailbreaking, arte con IA) y se resumen beneficios y límites del prompting frente al fine-tuning. |
| [25:16](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=1516s) | **Instruction fine-tuning para alinear con la intención del usuario** | Se explica que el objetivo de predecir texto de internet no coincide con ayudar al usuario, y que hace falta fine-tuning multitarea con pares instrucción-respuesta. |
| [27:25](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=1645s) | **Benchmarks multitarea y resultados de FLAN-T5** | Se presentan Super-NaturalInstructions, MMLU y BIG-Bench como evaluación multitarea, y se muestra que FLAN-T5 mejora más cuanto más grande es el modelo. |
| [31:37](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=1897s) | **Limitaciones del instruction fine-tuning y de la loss de LM** | Se analizan el costo de las etiquetas humanas, el desacuerdo entre anotadores y el hecho de que la loss de LM penaliza igual todos los errores de token. |
| [35:22](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=2122s) | **Introducción a RLHF y el objetivo de maximizar reward** | Se plantea maximizar el reward esperado de las muestras del modelo y se explica por qué el RL con LMs tardó en funcionar. |
| [38:27](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=2307s) | **Policy gradient: estimación Monte Carlo e intuición** | Se deriva el gradiente de la expectativa con el log-derivative trick, se estima con muestras Monte Carlo y se interpreta como reforzar acciones de alto reward. |
| [45:16](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=2716s) | **Reward model entrenado con comparaciones pareadas** | Se entrena un reward model con comparaciones humanas pareadas en lugar de puntajes absolutos, y se chequea que alcance cerca del acuerdo de un humano. |
| [51:27](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=3087s) | **Pipeline de RLHF y penalización KL** | Se describen los tres componentes (modelo preentrenado, reward model y policy gradient) y el término KL que evita que el modelo diverja del original. |
| [53:35](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=3215s) | **RLHF frente a supervised learning en summarization** | Se muestra con datos de Daily Mail que solo RLHF logra resúmenes preferidos sobre los de referencia, mientras el fine-tuning supervisado no alcanza. |
| [55:08](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=3308s) | **InstructGPT y el ciclo iterativo de datos** | Se explica cómo InstructGPT escala RLHF a miles de prompts reales de usuarios de la API, iterando entre muestreo, ratings y entrenamiento. |
| [58:46](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=3526s) | **ChatGPT: fases de entrenamiento y costo de datos** | Se repasa el blog de OpenAI sobre supervised fine-tuning, comparaciones para el reward model y PPO, y se discute el costo de datos y el overoptimization. |
| [1:03:31](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=3811s) | **Reward hacking y límites del RLHF** | Se ilustra el reward hacking con el ejemplo del barco de OpenAI y el hallucination en chatbots, y se muestra con el gráfico de KL cómo el reward sobreoptimizado colapsa la calidad real. |
| [1:10:16](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=4216s) | **RLAIF y Constitutional AI de Anthropic** | Se presenta usar feedback de IA en vez de humano y el método Constitutional AI, en el que el modelo critica y revisa sus propias respuestas para generar datos de fine-tuning. |
| [1:12:55](https://www.youtube.com/watch?v=SXpJ9EmG3s4&t=4375s) | **Self-improvement, jailbreaks y cierre de la clase** | Se discuten el fine-tuning con outputs propios, cómo mitigar jailbreaks en un juego de ataque y defensa, y se cierra con la incertidumbre sobre los límites de escalar RLHF. |
