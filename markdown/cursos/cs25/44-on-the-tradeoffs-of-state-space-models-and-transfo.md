# On the Tradeoffs of State Space Models and Transformers

**CS25 — Transformers United** · Clase 44 de 50 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=OyimE74UMF8)

## Resumen

Albert Gu presenta en CS25 las diferencias entre los state-space models (Mamba, Gated DeltaNet, etc.) y los transformers, analizando su comportamiento en generación autorregresiva a partir del tamaño y tipo de su estado. Sostiene que los trade-offs se explican por la compresión del estado frente al caché completo de tokens, y muestra H-Net, un modelo con chunking dinámico que aprende a tokenizar dentro del modelo. El video cierra con dos patrocinios de MongoDB sobre Vision RAG y programas para startups.

**Temas:** [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [RAG y recuperación de información](../../temas/rag-y-recuperacion-de-informacion.md)

**Conceptos:** State-space models (SSM), Modelado autorregresivo, KV cache, Estado fijo vs. caché de tokens, Selectividad, Arquitecturas híbridas (SSM + atención), Tokenización (BPE), H-Net y chunking dinámico, Compresión como sesgo inductivo, Escalado en ADN, Retrieval vs. compresión, Vision RAG

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=OyimE74UMF8) | **Presentación y auge de alternativas a transformers** | Se presenta al orador y se describe la popularidad reciente de Mamba, xLSTM, DeltaNet y los modelos híbridos en producción. |
| [04:24](https://www.youtube.com/watch?v=OyimE74UMF8&t=264s) | **Nomenclatura y modelado autorregresivo** | Se unifican los nombres de estos modelos (linear attention, linear RNNs, modern RNNs) y se explica la generación token a token. |
| [06:29](https://www.youtube.com/watch?v=OyimE74UMF8&t=389s) | **KV cache frente a estado de tamaño fijo** | Se compara el costo de inferencia del transformer, que guarda todos los tokens en el KV cache, con el estado comprimido de un SSM que escala linealmente. |
| [08:36](https://www.youtube.com/watch?v=OyimE74UMF8&t=516s) | **Ingredientes de los SSM: estado, selectividad y cómputo** | Se describen la recurrencia lineal, el estado grande, los parámetros dependientes del input y los métodos de scan paralelo que hacen viable el entrenamiento. |
| [13:50](https://www.youtube.com/watch?v=OyimE74UMF8&t=830s) | **Historia de los ingredientes y variantes actuales** | Se explica que los componentes ya existían por separado, que Mamba fue el primero en combinarlos y que Mamba 2 y Gated DeltaNet son las variantes más usadas. |
| [15:54](https://www.youtube.com/watch?v=OyimE74UMF8&t=954s) | **Trade-offs: transformer como base de datos, SSM como cerebro** | Se propone la analogía del transformer como base de datos que recuerda con precisión y del SSM como memoria comprimida, con sus fortalezas y debilidades en retrieval. |
| [19:34](https://www.youtube.com/watch?v=OyimE74UMF8&t=1174s) | **Modelos híbridos y proporción óptima de capas** | Se muestra que los híbridos SSM + atención rinden mejor con más capas lineales que de atención, con proporciones de 3:1 o 4:1 en la práctica. |
| [22:49](https://www.youtube.com/watch?v=OyimE74UMF8&t=1369s) | **Transformers, encoding y críticas a la tokenización** | Se argumenta que los transformers funcionan mejor cuando los datos ya están codificados, y que la tokenización BPE causa problemas conocidos en los modelos. |
| [26:30](https://www.youtube.com/watch?v=OyimE74UMF8&t=1590s) | **Modelado sin tokenizar: bytes y ADN** | Se comparan SSM y transformers entrenados sobre bytes y ADN, donde los SSM superan a la atención por márgenes grandes incluso con más cómputo para la atención. |
| [29:38](https://www.youtube.com/watch?v=OyimE74UMF8&t=1778s) | **Cuándo conviene cachear cada token** | Se plantean heurísticas: la atención rinde mejor en datos con significado semántico claro como palabras, y peor en caracteres o bases de ADN. |
| [34:01](https://www.youtube.com/watch?v=OyimE74UMF8&t=2041s) | **H-Net: chunking dinámico sin tokenizador** | Se presenta H-Net, una red jerárquica que aprende a agrupar bytes en chunks dentro del modelo, con encoder y decoder en SSM y un módulo de ruteo para los límites. |
| [40:16](https://www.youtube.com/watch?v=OyimE74UMF8&t=2416s) | **Resultados de H-Net y capas SSM en el encoder** | Se muestran curvas de entrenamiento donde H-Net supera al transformer tras suficientes datos, y que poner Mamba en encoder y decoder mejora el resultado incluso sobre tokens BPE. |
| [45:36](https://www.youtube.com/watch?v=OyimE74UMF8&t=2736s) | **Compresión, abstracciones y escalado en ADN** | Se argumenta que la compresión es clave para crear abstracciones, y que en ADN H-Net muestra leyes de escala lineales distintas a las de lenguaje. |
| [49:15](https://www.youtube.com/watch?v=OyimE74UMF8&t=2955s) | **Eficiencia como distracción y arquitectura como caja negra** | Se concluye que los transformers son potentes pero dependen de datos ya codificados, y que la pregunta central es si cada FLOP se usa bien. |
| [54:35](https://www.youtube.com/watch?v=OyimE74UMF8&t=3275s) | **Preguntas: backprop, aprendizaje biológico y óptimos locales** | Se discute si el cerebro hace backprop through time, las limitaciones de memoria de backprop para dependencias largas y la necesidad de salir de óptimos locales arquitectónicos. |
| [57:46](https://www.youtube.com/watch?v=OyimE74UMF8&t=3466s) | **Preguntas: chunking, memoria y uso en contexto largo** | Se responde sobre el aprendizaje de chunks, cómo se manejan embeddings con vocabulario infinito y la posibilidad de usar H-Net para comprimir contexto largo en memorias. |
| [1:03:38](https://www.youtube.com/watch?v=OyimE74UMF8&t=3818s) | **Preguntas: modelos chicos e interpretabilidad de SSM** | Se comenta que incluir algo de atención ayuda en modelos muy chicos y que los mapas tipo atención de los SSM son más difusos que los de los transformers. |
| [1:06:16](https://www.youtube.com/watch?v=OyimE74UMF8&t=3976s) | **Patrocinio MongoDB: Vision RAG con Voyage AI** | Se presenta Vision RAG como alternativa al OCR, embebiendo páginas completas con un encoder multimodal único, y se ejemplifica con reclamos de seguros en MongoDB Atlas. |
| [1:14:41](https://www.youtube.com/watch?v=OyimE74UMF8&t=4481s) | **Patrocinio MongoDB for Startups y eventos** | Se describen el programa MongoDB for Startups, los créditos de Atlas, la comunidad Frontier Lunch Club con AGI House y una competencia con premio de USD 1.000. |
