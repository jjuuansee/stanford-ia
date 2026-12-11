# Andrew Ng and Chris Manning Discuss Natural Language Processing

**AI Luminaries** · Clase 4 de 11 · 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=6w0Po83ZmjA)

## Resumen

Andrew Ng conversa con Chris Manning (Stanford) sobre la evolución del procesamiento de lenguaje natural, desde los sistemas basados en reglas y la estadística clásica hasta los word embeddings, los transformers y los grandes modelos de lenguaje. También repasan cómo prompting y fine-tuning cambiaron la forma de usar estos modelos y qué formación conviene tener para entrar al campo.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** NLP (procesamiento de lenguaje natural), Sistemas basados en reglas, Modelos estadísticos sobre corpus, Word embeddings (GloVe), Aprendizaje autosupervisado, Transformer, Predicción de la siguiente palabra, Fine-tuning de modelos de lenguaje, Prompting e instruction following, Inductive bias, Eficiencia de datos frente al aprendizaje humano, Diferenciación automática

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6w0Po83ZmjA) | **Presentación de los invitados y su trayectoria** | Andrew Ng presenta a Chris Manning como profesor de Stanford y el investigador más citado en NLP. |
| [00:41](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=41s) | **De la lingüística al aprendizaje automático** | Manning cuenta cómo pasó de estudiar sintaxis a usar machine learning, incluyendo su tesis de pregrado sobre el aprendizaje de verbos en pasado con árboles de decisión C4.5. |
| [03:55](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=235s) | **Primeros años de NLP: reglas y corpus digitales** | Explica que el NLP de los noventa era de reglas lógicas y que la aparición de textos digitales abrió el camino a un enfoque empírico basado en datos. |
| [06:40](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=400s) | **Qué es NLP y sus aplicaciones** | Define NLP como hacer cosas inteligentes con lenguaje humano y repasa tareas como traducción, question answering, resumen y búsqueda web y de e-commerce. |
| [10:21](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=621s) | **Sistemas basados en reglas y el giro estadístico** | Ejemplifica las reglas gramaticales y de desambiguación de la época y cómo el cálculo de estadísticas sobre texto llevó a modelos de machine learning en los 90 y 2000. |
| [12:30](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=750s) | **Llegada del deep learning al NLP** | Manning relata cómo, alrededor de 2010, su grupo empezó a aplicar redes neuronales a NLP, con resistencia inicial de la comunidad. |
| [14:40](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=880s) | **Dos etapas del deep learning en NLP** | Describe la primera etapa, hasta 2018, en la que las redes neuronales reemplazaban modelos clásicos en las mismas tareas, y el cambio de paradigma que trajeron los modelos autosupervisados. |
| [16:14](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=974s) | **Word embeddings y el trabajo GloVe** | Ng y Manning destacan cómo los vectores de palabras aprenden significado y analogías simplemente prediciendo palabras en contexto. |
| [19:26](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=1166s) | **Transformers y predicción de la siguiente palabra** | Manning explica que la arquitectura transformer escala bien en GPUs y que predecir la siguiente palabra obliga al modelo a aprender estructura sintáctica y conocimiento del mundo. |
| [21:40](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=1300s) | **¿Predecir la siguiente palabra es AI-complete?** | Debaten si el concepto de tarea AI-complete aplica a la predicción de palabras y Manning sostiene que el lenguaje se acerca bastante a la universalidad, aunque no del todo. |
| [24:21](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=1461s) | **Preentrenamiento y fine-tuning de modelos grandes** | Describe el proceso en dos etapas: preentrenar con predicción de palabras y luego ajustar el modelo con pocos ejemplos etiquetados para una tarea específica. |
| [25:58](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=1558s) | **Prompting como alternativa al fine-tuning** | Manning comenta que ahora se puede pedir una tarea en lenguaje natural sin reentrenar, y se pregunta si el prompt engineering es un camino duradero o un parche temporal. |
| [30:48](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=1848s) | **Reglas explícitas frente a aprendizaje desde datos** | Discuten si el futuro del NLP tendrá restricciones explícitas o solo datos y escala, y Manning defiende que hay lugar para modelos con más estructura o inductive bias. |
| [35:15](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=2115s) | **Transformers descubren la estructura del lenguaje** | Manning muestra que los modelos aprenden por sí solos nociones como sujeto y objeto, aunque nunca se les enseñaron explícitamente, y que pueden inspeccionarse para verlo. |
| [36:21](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=2181s) | **Consejos para entrar en machine learning** | Manning destaca lo buen momento que es para empezar y recomienda bases de machine learning, conocer transformers y entender el lenguaje humano. |
| [39:05](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=2345s) | **Entrar al campo desde otras disciplinas** | Hablan de cómo personas de otras áreas pueden aprender ML con buenos paquetes de software y qué nivel de cálculo y matemática hace falta para ir más a fondo. |
| [42:59](https://www.youtube.com/watch?v=6w0Po83ZmjA&t=2579s) | **Diferenciación automática, abstracciones y cierre** | Comparan calcular derivadas a mano con frameworks como PyTorch, reflexionan sobre cuándo conviene entender lo que hay debajo de las abstracciones y cierran la charla. |
