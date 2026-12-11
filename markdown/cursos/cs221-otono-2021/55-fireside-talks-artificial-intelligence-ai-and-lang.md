# Fireside Talks:  Artificial Intelligence (AI) and Language

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 55 de 60 · 1 h 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=pI72PseZQo8)

## Resumen

Clase de CS221 (Otoño 2021) con formato de charla sobre lenguaje e IA. Recorre qué hace especial al lenguaje humano, las distintas capas de análisis lingüístico (sintaxis, semántica, pragmática) y la historia de NLP, desde ELIZA y SHRDLU hasta el deep learning, word2vec, BERT y GPT-3. Cierra con sesgos, riesgos sociales y preguntas de la audiencia.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Lenguaje como sistema social, Hipótesis de Sapir-Whorf, Adquisición del lenguaje (poverty of the stimulus), Tokenización y parsing, Entailment, Semántica composicional, Semántica distribucional, Implicatura y presuposición, Modelos generativos de traducción (IBM models), word2vec y seq2seq, BERT y preentrenamiento, In-context learning en GPT-3

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pI72PseZQo8) | **Logística de la charla y encuesta inicial** | Se explica el uso de sli.do para preguntas y encuestas, y se hace una primera encuesta sobre ciudades de origen de la audiencia. |
| [01:39](https://www.youtube.com/watch?v=pI72PseZQo8&t=99s) | **Qué hace especial al lenguaje humano** | Se compara la comunicación animal con el lenguaje humano y se plantea el lenguaje como sistema social, flexible y basado en confianza. |
| [04:48](https://www.youtube.com/watch?v=pI72PseZQo8&t=288s) | **Origen y evolución del lenguaje** | Se discuten las estimaciones sobre el origen del lenguaje, su papel evolutivo según Harari y su capacidad para hablar de cosas ausentes o ficticias. |
| [07:29](https://www.youtube.com/watch?v=pI72PseZQo8&t=449s) | **Diversidad de lenguas y hipótesis Sapir-Whorf** | Se revisa el árbol de lenguas, la evolución del inglés y el debate entre Sapir-Whorf y el universalismo de Chomsky y Pinker, con una encuesta de opinión. |
| [12:11](https://www.youtube.com/watch?v=pI72PseZQo8&t=731s) | **Adquisición del lenguaje: ¿innato o aprendido?** | Se presenta el argumento de Chomsky sobre poverty of the stimulus frente a la idea de aprendizaje por inmersión y grounding, con una encuesta de la audiencia. |
| [16:00](https://www.youtube.com/watch?v=pI72PseZQo8&t=960s) | **Análisis lingüístico: tokens, partes del habla y parsing** | Se describen tokenización, POS tagging, parsing, correferencia y named entity recognition usando la oración sobre Beethoven como ejemplo. |
| [18:13](https://www.youtube.com/watch?v=pI72PseZQo8&t=1093s) | **Semántica léxica y entailment** | Se explica qué es una palabra, la polisemia, la sinonimia, las relaciones hiperonímicas y meronímicas, y el entailment como problema central de la comprensión. |
| [20:23](https://www.youtube.com/watch?v=pI72PseZQo8&t=1223s) | **Semántica composicional y lógica** | Se introducen Frege, la teoría de modelos, la composicionalidad, los cuantificadores, la ambigüedad de alcance, la modalidad y los contextos opacos de creencias. |
| [23:31](https://www.youtube.com/watch?v=pI72PseZQo8&t=1411s) | **Pragmática: implicatura y presuposición** | Se muestran ejemplos de implicatura conversacional y presuposición, y se relaciona el lenguaje con el juego cooperativo de Grice. |
| [26:09](https://www.youtube.com/watch?v=pI72PseZQo8&t=1569s) | **Ambigüedad, vaguedad e incertidumbre** | Se distinguen los tres fenómenos con ejemplos de titulares ambiguos y se aclara que a menudo se confunden en métodos sin modelo explícito. |
| [28:18](https://www.youtube.com/watch?v=pI72PseZQo8&t=1698s) | **Semántica distribucional** | Se presenta la hipótesis distribucional con un ejercicio de completar huecos y la frase de Firth sobre conocer una palabra por su compañía, contrastando enfoques composicionales y distribucionales con una encuesta. |
| [32:05](https://www.youtube.com/watch?v=pI72PseZQo8&t=1925s) | **Preguntas sobre contexto y comunicación animal** | Se responde sobre qué es el contexto en el significado y si otros animales o plantas podrían tener sistemas de comunicación más sofisticados que el humano. |
| [36:30](https://www.youtube.com/watch?v=pI72PseZQo8&t=2190s) | **Historia: Turing, ELIZA y SHRDLU** | Se revisa el test de Turing como prueba de inteligencia, el chatbot ELIZA con su efecto emocional en los usuarios y el sistema SHRDLU de Winograd y sus límites. |
| [42:20](https://www.youtube.com/watch?v=pI72PseZQo8&t=2540s) | **NLP probabilístico: HMM, IBM models, CRF y LDA** | Se describe el giro de los 90 hacia modelos probabilísticos y discriminativos: HMM en speech, los modelos de traducción de IBM, conditional random fields y LDA para topic modeling. |
| [47:34](https://www.youtube.com/watch?v=pI72PseZQo8&t=2854s) | **Deep learning llega al lenguaje: word2vec y seq2seq** | Se cuenta el debate de 2011 en NeurIPS, la llegada de word2vec con analogías y aplicaciones a materiales, y el seq2seq de 2014 para traducción automática. |
| [55:01](https://www.youtube.com/watch?v=pI72PseZQo8&t=3301s) | **Sesgos en modelos de traducción y preguntas de la audiencia** | Se muestran sesgos de género en traducción automática y se responde sobre idiomas de bajo recurso y la evolución del significado de palabras. |
| [1:00:27](https://www.youtube.com/watch?v=pI72PseZQo8&t=3627s) | **ELMo, BERT y límites de robustez** | Se explica el preentrenamiento con predicción de palabras (ELMo y BERT) y su impacto en benchmarks, junto con el análisis de fragilidad frente a oraciones distractoras en SQuAD y preguntas sobre nombres de modelos. |
| [1:06:50](https://www.youtube.com/watch?v=pI72PseZQo8&t=4010s) | **GPT-3 e in-context learning** | Se presenta GPT-3 con 175 mil millones de parámetros y la capacidad de aprender tareas desde el prompt, sin fine-tuning, con ejemplos de zero-shot y few-shot. |
| [1:08:58](https://www.youtube.com/watch?v=pI72PseZQo8&t=4138s) | **Demos de prompting y prueba con quiz de CS221** | Se muestran respuestas de GPT-3 en el playground, con errores factuales y fluidez, y un intento de usarlo para responder preguntas de un quiz del curso. |
| [1:12:08](https://www.youtube.com/watch?v=pI72PseZQo8&t=4328s) | **Limitaciones y riesgos de GPT-3** | Se discuten el sesgo de género, la generación de contenido extremista, la desinformación a gran escala y si un modelo solo entrenado con texto puede comprender el lenguaje. |
| [1:15:17](https://www.youtube.com/watch?v=pI72PseZQo8&t=4517s) | **Cierre y avances del campo** | Se resume que el lenguaje es rico pero con estructura, que el campo avanza muy rápido y se recomiendan cursos de NLP en Stanford. |
| [1:17:27](https://www.youtube.com/watch?v=pI72PseZQo8&t=4647s) | **Preguntas: voz, lingüística y traducción simultánea** | Se responde sobre el valor de la voz frente al texto, el aporte mutuo entre NLP y lingüística, la lógica como regularizador y la dificultad de la traducción en tiempo real. |
| [1:23:52](https://www.youtube.com/watch?v=pI72PseZQo8&t=5032s) | **Comunicación emergente entre agentes de RL** | Se explica cómo agentes de refuerzo en entornos multiagente pueden desarrollar lenguajes propios, y por qué no se alinean necesariamente con el lenguaje humano. |
| [1:25:01](https://www.youtube.com/watch?v=pI72PseZQo8&t=5101s) | **Impacto social del NLP: beneficios y riesgos** | Se mencionan usos para romper barreras idiomáticas y analizar discriminación en paradas policiales, junto con riesgos como generación falsa, sesgos y amplificación de desigualdades. |
