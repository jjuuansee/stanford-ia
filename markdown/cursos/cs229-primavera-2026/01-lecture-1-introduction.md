# Lecture 1: Introduction

**CS229 — Machine Learning (Primavera 2026)** · Clase 1 de 17 · 36 min · [Ver en YouTube](https://www.youtube.com/watch?v=DATnpGoGhM8)

## Resumen

Primera clase del curso CS229 de Stanford (primavera 2026). Cubre la logística, los prerrequisitos y la política de uso de herramientas de AI, y presenta una visión general del machine learning: definiciones clásicas y la taxonomía en supervised learning, unsupervised learning y reinforcement learning, con ejemplos y un adelanto de los temas del curso.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** supervised learning, unsupervised learning, reinforcement learning, regresión vs. clasificación, ImageNet y AlexNet, backpropagation, clustering, word embeddings, LLMs y next-token prediction, diffusion models, policy gradient, RLHF / RLVR

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=DATnpGoGhM8) | **Presentación del curso y equipo docente** | El profesor presenta la clase como una introducción liviana, al equipo docente y su propio trabajo en AI for science y entrenamiento de LLMs. |
| [01:07](https://www.youtube.com/watch?v=DATnpGoGhM8&t=67s) | **Prerrequisitos y enfoque matemático** | Se piden probabilidad y álgebra lineal, hay sesiones de repaso los viernes y el curso se centra en derivaciones y modelado más que en programación. |
| [02:41](https://www.youtube.com/watch?v=DATnpGoGhM8&t=161s) | **Política de uso de herramientas de AI** | Se permite usar AI como colaborador, pero no copiar sus resultados a las entregas, porque el objetivo es entrenar el propio cerebro y no un agente. |
| [04:17](https://www.youtube.com/watch?v=DATnpGoGhM8&t=257s) | **Enfoque tradicional frente a la era de los LLMs** | Aunque hoy se usan los modelos con prompts, el curso se enfoca en la tecnología fundamental para entrenarlos. |
| [05:26](https://www.youtube.com/watch?v=DATnpGoGhM8&t=326s) | **Definiciones de Arthur Samuel y Tom Mitchell** | Se comentan las definiciones de 1959 y 1998 de machine learning, con experiencia, tareas y medida de desempeño. |
| [08:04](https://www.youtube.com/watch?v=DATnpGoGhM8&t=484s) | **Taxonomía: supervised, unsupervised y RL** | Se propone una clasificación razonable del campo en tres paradigmas que se superponen, vistos más como métodos que como objetivos finales. |
| [09:40](https://www.youtube.com/watch?v=DATnpGoGhM8&t=580s) | **Supervised learning: predicción de precios de casas** | Con el ejemplo de precio según metros cuadrados se introducen notación, features, labels, ajuste lineal o cuadrático y entradas multidimensionales. |
| [12:23](https://www.youtube.com/watch?v=DATnpGoGhM8&t=743s) | **Regresión versus clasificación** | Se distingue salida continua de salida discreta y se conecta la clasificación con la predicción del próximo token en los LLMs. |
| [15:04](https://www.youtube.com/watch?v=DATnpGoGhM8&t=904s) | **ImageNet, AlexNet y otras tareas supervisadas** | Se cuenta el origen de la era actual de AI con ImageNet y AlexNet, y se mencionan bounding boxes y traducción automática. |
| [18:13](https://www.youtube.com/watch?v=DATnpGoGhM8&t=1093s) | **Deep learning y backpropagation** | Se introduce la idea de redes neuronales con millones de parámetros y cómo se entrenan calculando gradientes con backpropagation. |
| [19:47](https://www.youtube.com/watch?v=DATnpGoGhM8&t=1187s) | **Unsupervised learning y clustering** | Se explica el aprendizaje sin labels, la búsqueda de estructura en los datos y ejemplos de clustering de genes y de documentos con LSA. |
| [23:57](https://www.youtube.com/watch?v=DATnpGoGhM8&t=1437s) | **Word embeddings y relaciones semánticas** | Se muestra cómo las palabras se representan como vectores donde las direcciones capturan relaciones, como país y capital. |
| [25:31](https://www.youtube.com/watch?v=DATnpGoGhM8&t=1531s) | **LLMs, prompting y modelos de difusión** | Se presentan los LLMs como modelos de propósito general entrenados con datos sin labels, su capacidad de seguir instrucciones y la generación de imágenes con diffusion. |
| [28:38](https://www.youtube.com/watch?v=DATnpGoGhM8&t=1718s) | **Reinforcement learning y decisiones secuenciales** | Se explican las decisiones secuenciales, ejemplos como AlphaGo y robots, y el uso de RL para la generación estocástica de tokens en LLMs. |
| [31:51](https://www.youtube.com/watch?v=DATnpGoGhM8&t=1911s) | **RL: recolección interactiva de datos y policy gradient** | Se destaca que RL alterna entre juntar datos y entrenar, con ejemplos de demostración de teoremas, robótica y RLHF/RLVR. |
| [35:27](https://www.youtube.com/watch?v=DATnpGoGhM8&t=2127s) | **Syllabus y clases de sistemas e impacto social** | Se cierra con un resumen del syllabus, una clase de ML systems sobre eficiencia y una posible clase invitada sobre el impacto social de la AI. |
