# Lecture 16 - Multimodal Deep Learning, Douwe Kiela

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 19 de 23 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=5vfIT5LOkR0)

## Resumen

Douwe Kiela, de Meta FAIR y Hugging Face, da una charla sobre multimodal deep learning con foco en NLP. Recorre desde los primeros embeddings alineados entre imagen y texto hasta los modelos fundacionales modernos (CLIP, Flamingo, BLIP-2), y cierra con cómo evaluar estos modelos y qué falta resolver.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** multimodalidad, bag of visual words, fusión temprana, media y tardía, contrastive learning (CLIP), single-stream vs dual-stream (ViLBERT, VisualBERT), FLAVA, LLMs congelados con proyección (Frozen, BLIP-2), gated cross-attention (Flamingo), chain of thought multimodal, VQA y sesgo de lenguaje, Winoground y compositionalidad, Hateful Memes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=5vfIT5LOkR0) | **Presentación del orador Douwe Kiela** | Se presenta al orador invitado, su trayectoria en Facebook/Meta FAIR y Hugging Face, y el tema de la charla. |
| [01:07](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=67s) | **Definición, motivación y aplicaciones multimodales** | Se define qué es una modalidad, por qué importa lo multimodal (percepción humana, internet, falta de texto para escalar), el efecto McGurk, las aplicaciones típicas y el outline de la charla. |
| [07:19](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=439s) | **Embeddings multimodales tempranos** | Se explican los primeros modelos que alinean palabras e imágenes en un mismo espacio con pérdida de margen, y el bag of visual words de Bruni et al. |
| [11:32](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=692s) | **Word y sentence encoders con grounding visual** | Se muestra cómo sumar features visuales a word embeddings tipo skip-gram y cómo alinear encoders de oraciones (LSTM, recursivos) con imágenes. |
| [13:37](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=817s) | **Captioning, atención y GANs tempranas** | Se repasa el encoder-decoder con CNN para generar captions, la atención como alineación palabra-región y las GAN condicionadas por texto como antecedente de la generación de imágenes. |
| [15:39](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=939s) | **Problemas del multimodal y featurización de imágenes** | Se discuten los problemas de dominancia de la modalidad texto y ruido, y cómo featurizar imágenes con region features, detectores tipo YOLO y Vision Transformers. |
| [20:23](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=1223s) | **Fusión multimodal y FiLM** | Se revisan las formas de combinar vectores (producto interno, multiplicativas, atención) y los niveles de fusión temprana, media y tardía, con FiLM como ejemplo de modulación. |
| [23:29](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=1409s) | **Late fusion con contrastive learning y CLIP** | Se explica CLIP como modelo de late fusion entrenado con pérdida contrastiva en batch, por qué generaliza mejor que ResNet, ALIGN y la importancia de los datos (LAION). |
| [27:42](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=1662s) | **BERT multimodal: single-stream y dual-stream** | Se comparan VisualBERT, ViLBERT, LXMERT y MMBT, que inyectan features de imagen en un BERT preentrenado con atención simple o cruzada. |
| [34:13](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=2053s) | **ViLT y comparación de arquitecturas multimodales** | Se presenta ViLT, que elimina el backbone de imagen y usa patches directamente, y el hallazgo de que muchos modelos rinden igual con los mismos datos. |
| [36:49](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=2209s) | **FLAVA: un modelo fundacional para visión y lenguaje** | Se describe FLAVA, entrenado conjuntamente con datos unimodales y multimodales usando MIM, MLM, image-text matching y pérdida contrastiva. |
| [39:56](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=2396s) | **Tendencia generativa y LLMs congelados** | Se muestra el paso de modelos discriminativos a decoders generativos (SimVLM, CoCa) y cómo proyectar imágenes al espacio de tokens de un LLM congelado para obtener few-shot learning. |
| [42:30](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=2550s) | **Flamingo, Visual Turing test y BLIP-2** | Se explica Flamingo con Perceiver Resampler y gated cross-attention sobre Chinchilla congelado, el chiste de Obama en la balanza como test visual y BLIP-2 con modelos congelados. |
| [46:40](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=2800s) | **Multimodal chain of thought prompting** | Se muestra que generar un razonamiento intermedio antes de responder mejora el desempeño en ScienceQA y en tests tipo Raven. |
| [48:14](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=2894s) | **Preguntas: preprocesamiento, pesos congelados y fusión** | Se responde sobre el poco preprocesamiento de imágenes en modelos modernos, qué significa congelar pesos y cuándo conviene la fusión temprana. |
| [51:52](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3112s) | **Preguntas: sesgos, video y modalidades faltantes** | Se discuten los sesgos sociales de los modelos multimodales, cómo extender estos ideas a video y qué pasa cuando falta una de las modalidades. |
| [55:00](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3300s) | **Evaluación: COCO y VQA** | Se presentan COCO para captioning y recuperación, y VQA, con el problema de que el dataset original podía resolverse sin mirar la imagen. |
| [58:40](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3520s) | **Compositionalidad y CLEVR** | Se explica CLEVR como benchmark diseñado para medir razonamiento composicional sobre relaciones entre objetos. |
| [59:41](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3581s) | **Hateful Memes: dataset que exige razonamiento multimodal** | Se muestra cómo se construyó el dataset con confounders benignos para que solo se resuelva bien con razonamiento multimodal, y el resultado de la competencia. |
| [1:04:28](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=3868s) | **Winoground y límites de CLIP y DALL-E 2** | Se muestra que CLIP falla en la compositionalidad fina del benchmark Winoground, y que DALL-E 2 y los modelos de difusión reflejan los sesgos de sus datos, como el caso de spoons y forks. |
| [1:08:37](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=4117s) | **Audio y Whisper como encoder-decoder** | Se explica Whisper, entrenado con 680.000 horas de audio, que usa log mel spectrogram con convoluciones y un transformer encoder-decoder, y la idea de reducir audio a visión. |
| [1:11:13](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=4273s) | **Video y modelos trimodales (MERLOT)** | Se explica cómo extender estas ideas a video subsampleando frames, con MERLOT y MERLOT Reserve como ejemplos que suman audio. |
| [1:12:47](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=4367s) | **Entornos simulados y generación 3D** | Se plantea el aprendizaje del lenguaje en entornos simulados con agentes que siguen instrucciones, y la generación de nubes de puntos 3D a partir de texto. |
| [1:14:57](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=4497s) | **Embeddings olfativos a partir de compuestos químicos** | Se construyen embeddings de olor con un catálogo de compuestos químicos y se muestra que se correlacionan con juicios de similitud humanos mejor que los vectores lingüísticos. |
| [1:17:32](https://www.youtube.com/watch?v=5vfIT5LOkR0&t=4652s) | **Predicciones: un modelo para todo y RAG** | Se anticipan tendencias como un único foundation model multimodal, el estudio de scaling laws, retrieval augmentation multimodal y la necesidad de mejor evaluación. |
