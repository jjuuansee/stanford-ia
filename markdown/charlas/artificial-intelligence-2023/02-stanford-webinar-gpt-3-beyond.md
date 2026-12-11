# Stanford Webinar - GPT-3 & Beyond

**Artificial Intelligence 2023** · Clase 2 de 4 · 57 min · [Ver en YouTube](https://www.youtube.com/watch?v=-lnHHWRCDGk)

## Resumen

Chris Potts, profesor de Stanford, hace un repaso de la era actual de NLU y los grandes modelos de lenguaje, desde el impacto del escalado y el in-context learning hasta cómo funcionan los Transformers y el preentrenamiento. Luego se enfoca en retrieval augmented in-context learning (RAG) como un espacio abierto de investigación y cierra con predicciones, preguntas de la audiencia y recomendaciones para quienes quieren contribuir.

**Temas:** [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** in-context learning, retrieval augmented generation (RAG), self-supervision, Transformer y attention, escalado de parámetros, habilidades emergentes, saturación de benchmarks, RLHF y feedback humano, chain of thought, procedencia y trazabilidad de respuestas, DSP (demonstrate-search-predict), The Last Mile problem

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=-lnHHWRCDGk) | **Presentación del orador y del curso CS224U** | La moderadora presenta a Chris Potts y su curso de comprensión del lenguaje natural, con links para inscribirse. |
| [01:12](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=72s) | **La era dorada de la comprensión del lenguaje natural** | Potts reflexiona sobre cómo cambió el campo desde 2012 y muestra la variedad de modelos accesibles hoy, como DALL-E 2, Copilot, Whisper y GPT-3. |
| [03:50](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=230s) | **Demo adversarial con tamarinos: DaVinci 2 vs. DaVinci 3** | Se compara cómo DaVinci 2 se confunde con una pregunta absurda y DaVinci 3 responde de forma sensata, mostrando progreso en robustez. |
| [05:23](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=323s) | **Benchmarks que se saturan cada vez más rápido** | Repaso de MNIST, Switchboard, ImageNet, SQuAD y GLUE, que alcanzaron el nivel humano en tiempos cada vez menores. |
| [07:30](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=450s) | **Habilidades emergentes y crecimiento de parámetros** | Se muestran tareas que aparecen de golpe al superar cierto tamaño de modelo y la evolución desde 100 millones hasta más de 500 mil millones de parámetros. |
| [10:05](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=605s) | **Cómo contribuir a NLU sin recursos masivos** | Potts propone cuatro líneas de trabajo (RAG, benchmarks, el last mile y explicabilidad) y elige RAG e in-context learning como tema central. |
| [13:13](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=793s) | **In-context learning frente a la supervisión tradicional** | Se explica cómo GPT-3 aprende una tarea desde ejemplos en el prompt, en contraste con entrenar un modelo custom por cada problema. |
| [16:50](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=1010s) | **Transformer, attention y por qué funciona** | Repaso de la arquitectura Transformer, con embeddings, positional encodings y attention como núcleo, y la pregunta abierta sobre por qué funciona tan bien. |
| [18:24](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=1104s) | **Autosupervisión y preentrenamiento a gran escala** | Se describe el aprendizaje por co-ocurrencias de símbolos y la historia de word2vec, GloVe, ELMo, BERT, GPT y GPT-3, con la liberación de parámetros como factor clave. |
| [21:03](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=1263s) | **El rol del feedback humano en los modelos InstructGPT** | Se explica el fine-tuning con supervisión humana y el paso posterior de ranking de salidas con un aprendizaje por refuerzo liviano. |
| [23:09](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=1389s) | **Prompting paso a paso y chain of thought** | Con el ejemplo de la negación, se muestra cómo diseñar prompts con razonamiento explícito y por qué esto funciona como una forma liviana de programar IA. |
| [25:13](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=1513s) | **Búsqueda con LLMs y question answering abierta** | Se pasa de la QA extractiva con passage dado a la QA abierta que depende de un retriever, y se revisa el impacto de los LLM en los buscadores. |
| [28:17](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=1697s) | **Riesgos de 'LLMs para todo' y el contrato de confianza** | Se analizan los problemas de eficiencia, actualización y procedencia de los modelos opacos, ilustrados con la pregunta sobre pegar alitas en las gorras de béisbol. |
| [32:25](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=1945s) | **Arquitectura RAG y sus ventajas** | Se describe el pipeline de encoder de consultas, índice de documentos y generador-lector, y cómo mejora la actualizabilidad y la trazabilidad. |
| [35:00](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=2100s) | **Diseño de sistemas con prompts y message passing** | Se presenta el espacio de diseño donde retriever y LLM se comunican en lenguaje natural, incluyendo demostraciones, reescritura de consultas y el framework DSP con sus resultados. |
| [41:43](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=2503s) | **Bake-offs del curso y few-shot open QA con ColBERT** | Se describen las competencias del curso y el último bake-off, en el que los estudiantes trabajan en RAG con ColBERT. |
| [42:46](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=2566s) | **Los datasets como recurso fundamental del progreso** | Potts sostiene que crear benchmarks nuevos y más difíciles es lo más importante y advierte sobre la contaminación de los datos. |
| [43:49](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=2629s) | **Explicabilidad fiel y garantías analíticas** | Se argumenta que hacen falta explicaciones interpretables y fieles del comportamiento de los modelos como base para cualquier avance responsable. |
| [44:53](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=2693s) | **El last mile: accesibilidad de imágenes para usuarios ciegos** | El último 5% de desarrollo, ilustrado con la generación de descripciones de imágenes para personas ciegas o con baja visión, requiere HCI, lingüística y expertos de dominio. |
| [46:28](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=2788s) | **Predicciones para los próximos años y autocrítica** | Potts repasa sus predicciones de 2020 sobre industrias, asistentes y mal uso de la IA, y reconoce que no anticipó el auge de los modelos de imagen. |
| [49:36](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=2976s) | **Preguntas de la audiencia: costo energético y centralización** | Se discute el impacto ambiental del entrenamiento y servicio de modelos grandes frente al beneficio de usar componentes congelados compartidos. |
| [52:09](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=3129s) | **Confiabilidad de los modelos frente a los humanos** | Potts plantea que los estándares de confiabilidad para la IA deberían ser más altos que para las personas, porque sus errores se amplifican a toda la población. |
| [53:41](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=3221s) | **Creatividad, innovación y el riesgo de entrenar con output propio** | Se debate si los LLM pueden generar ciencia nueva y se advierte sobre el riesgo de un ciclo en el que los modelos se entrenan con su propia salida. |
| [55:45](https://www.youtube.com/watch?v=-lnHHWRCDGk&t=3345s) | **Recomendaciones finales y cierre del webinar** | Potts aconseja combinar la experiencia de dominio con las técnicas del curso, y la moderadora cierra el evento pidiendo sugerencias por encuesta. |
