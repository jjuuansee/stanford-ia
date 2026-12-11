# Course Overview, Part 2

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 2 de 50 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=J52Dtu40esQ)

## Resumen

Es la segunda parte de la presentación del curso XCS224U (Stanford, primavera 2023). Repasa la logística y la web del curso, la unidad nueva sobre generalización composicional (COGS y ReCOGS), la importancia de los benchmarks y la evaluación multidimensional, y el enfoque de explainability. Cierra con la primera tarea de análisis de sentimiento y una introducción histórica a las representaciones contextuales, los transformers, la atención y la tokenización por subpalabras.

**Temas:** [Logística del curso](../../temas/logistica-del-curso.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** COGS y ReCOGS (generalización composicional), Benchmarks y calidad de datasets, Dynascoring (leaderboards multidimensionales), Ley de Strathern (Goodhart) y obsesión por el performance, Explainability: probing, atribución e intervención activa, Embeddings estáticos vs. representaciones contextuales, Sesgo inductivo (high-bias vs. low-bias), Self-attention, Tokenización por subpalabras (WordPiece, BPE), Positional encoding, Preentrenamiento y fine-tuning de BERT, Bake off y tarea de sentimiento multidominio

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=J52Dtu40esQ) | **Sitio del curso, herramientas y preguntas iniciales** | Se recorre la web del curso, los sistemas (Ed, Canvas, Gradescope, GitHub) y los materiales, y se responden preguntas sobre quizzes, proyectos pasados y servicios de cómputo. |
| [05:50](https://www.youtube.com/watch?v=J52Dtu40esQ&t=350s) | **Repaso de la clase anterior y unidad COGS** | Se resume la clase previa sobre transformers y RAG, y se presenta la unidad de generalización composicional con COGS y su variante ReCOGS. |
| [10:07](https://www.youtube.com/watch?v=J52Dtu40esQ&t=607s) | **Benchmarks, datasets y saturación de evaluaciones** | Se argumenta que los datasets son instrumentos de medición críticos, se discuten la saturación de benchmarks y la evaluación basada en screenshots de redes sociales. |
| [13:55](https://www.youtube.com/watch?v=J52Dtu40esQ&t=835s) | **Evaluación significativa: Dynascoring y expertos** | Se discute la ley de Strathern, los valores que refleja la investigación en ML, cómo los leaderboards multidimensionales cambian el ranking y el rol de expertos de dominio y el costo de las etiquetas. |
| [25:23](https://www.youtube.com/watch?v=J52Dtu40esQ&t=1523s) | **Explainability: testing conductual, probing y atribución** | Se explica por qué el testing conductual no alcanza, se comparan probing, métodos de atribución y manipulación activa de estados internos, y se pide que las explicaciones sean interpretables y fieles al modelo. |
| [31:40](https://www.youtube.com/watch?v=J52Dtu40esQ&t=1900s) | **Preguntas sobre COGS, prompting y multilingüismo** | Se responde si conviene hacer prompting de LLMs para COGS y se debate si el énfasis en inglés limita el progreso en otros idiomas. |
| [33:45](https://www.youtube.com/watch?v=J52Dtu40esQ&t=2025s) | **Mecánica del curso y evaluación continua** | Se repasan la evaluación continua (tres tareas, quizzes y proyecto), la ausencia de examen final, el equipo docente, las políticas y los pasos iniciales recomendados. |
| [36:21](https://www.youtube.com/watch?v=J52Dtu40esQ&t=2181s) | **Tarea 1: sentimiento multidominio y bake off** | Se presentan los datasets DynaSent y SST, las dos preguntas de la tarea (modelo lineal disperso y fine-tuning de transformers), el uso de Colab, los tests y el bake off con premios. |
| [44:16](https://www.youtube.com/watch?v=J52Dtu40esQ&t=2656s) | **De representaciones dispersas a embeddings densos** | Se recorre la historia de las representaciones de palabras: features hechas a mano, PMI y TF-IDF, reducción de dimensión con SVD y LDA, y embeddings aprendidos como Word2Vec y GloVe. |
| [49:38](https://www.youtube.com/watch?v=J52Dtu40esQ&t=2978s) | **Representaciones contextuales y polisemia** | Se muestra con ejemplos (break, flat, crane, any) que el sentido de una palabra depende del contexto, lo que motiva usar representaciones a nivel de token, y se responde una pregunta sobre one-hot de vocabularios. |
| [55:53](https://www.youtube.com/watch?v=J52Dtu40esQ&t=3353s) | **Historia del preentrenamiento contextual** | Se repasan los hitos de CoVe, ELMo, GPT y BERT, y cómo la comunidad reorientó su investigación hacia estos modelos. |
| [57:26](https://www.youtube.com/watch?v=J52Dtu40esQ&t=3446s) | **Sesgo inductivo: de sumas de vectores a atención** | Se compara la progresión de modelos con mucho sesgo inductivo (suma de vectores, RNN, redes de árboles) hacia arquitecturas casi sin sesgo que conectan todo con todo. |
| [1:00:35](https://www.youtube.com/watch?v=J52Dtu40esQ&t=3635s) | **Atención y subpalabras con ELMo y WordPiece** | Se explica la atención como conexiones con estados previos, el paper Attention is All You Need, el modelado de subpartes de palabras con CNN de caracteres y la tokenización por subpalabras de BERT. |
| [1:05:54](https://www.youtube.com/watch?v=J52Dtu40esQ&t=3954s) | **Positional encoding y preentrenamiento a escala** | Se explica por qué el positional encoding importa para que la misma palabra tenga representaciones distintas según su posición, y se vincula con el preentrenamiento masivo de GPT. |
| [1:07:29](https://www.youtube.com/watch?v=J52Dtu40esQ&t=4049s) | **Fine-tuning de BERT y qué cambia en los pesos** | Se explica que el fine-tuning propaga el error por todos los parámetros, se discuten variantes con capas congeladas y riesgos de overfitting, y se responde una pregunta sobre morfología en la tokenización. |
| [1:13:50](https://www.youtube.com/watch?v=J52Dtu40esQ&t=4430s) | **Árboles sintácticos y tokenización de números** | Se discute por qué las estructuras sintácticas no ayudaron a los modelos y que la estructura puede inducirse desde la atención, y se plantea cómo tokenizar números afecta la aritmética. |
| [1:16:28](https://www.youtube.com/watch?v=J52Dtu40esQ&t=4588s) | **Self-attention y cierre de la clase** | Se responde por qué la atención compara cada token con todos los demás (self-attention) y se anticipa que la próxima clase entrará en la arquitectura del transformer. |
