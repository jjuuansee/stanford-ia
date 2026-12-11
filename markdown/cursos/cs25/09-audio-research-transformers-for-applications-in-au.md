# Audio Research: Transformers for Applications in Audio, Speech, Music

**CS25 — Transformers United** · Clase 9 de 50 · 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=wvE2n8u3drA)

## Resumen

Charla de Prateek sobre cómo aplicar transformers al audio: primero explica la atención y las representaciones de audio (espectrogramas, Fourier), y después muestra tres trabajos propios. Los trabajos son generación de audio crudo con transformers frente a WaveNet, language modeling sobre tokens discretos de audio y clasificación de audio con un frontend aprendido con wavelets. El cierre abre el turno de preguntas.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md)

**Conceptos:** Self-attention, Transformada de Fourier, Espectrograma, Frecuencia de muestreo y cuantización, WaveNet, Generación autorregresiva de audio crudo, Vector quantization, k-means sobre embeddings, Tokens discretos de audio, Aprendizaje no supervisado (SimCLR), Wavelet de Haar, Frontend aprendido vs Fourier fijo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wvE2n8u3drA) | **Introducción y mapa de la charla** | El speaker presenta el formato de la charla, los tres trabajos que va a cubrir y aclara que las opiniones son suyas. |
| [01:39](https://www.youtube.com/watch?v=wvE2n8u3drA&t=99s) | **Transformers: de LSTM con atención a self-attention** | Repasa cómo se pasó de CNNs y RNNs con atención a los transformers, con self-attention en cada capa, skip connections y layer norm, y la influencia de ELMo y BERT. |
| [06:28](https://www.youtube.com/watch?v=wvE2n8u3drA&t=388s) | **Representaciones de audio: Fourier y espectrogramas** | Explica la descomposición de señales en sinusoides, la ventana de Fourier para construir espectrogramas y las alternativas como escala Mel, CQT y waveform con sampling rate y cuantización. |
| [12:38](https://www.youtube.com/watch?v=wvE2n8u3drA&t=758s) | **Generación de audio crudo: transformers vs WaveNet** | Presenta el primer trabajo, en el que se modela audio crudo como language modeling sample por sample y se compara con WaveNet en datos de piano, condicionando sobre un embedding de contexto. |
| [22:15](https://www.youtube.com/watch?v=wvE2n8u3drA&t=1335s) | **Motivación: language modeling sobre audio continuo** | Muestra aplicaciones como la detección de sirenas en autos autónomos, la detección de lavado de manos en Apple Watch y las recomendaciones musicales, y plantea la receta de discretizar el audio para modelarlo como lenguaje. |
| [26:00](https://www.youtube.com/watch?v=wvE2n8u3drA&t=1560s) | **Tokens discretos: vector quantization y k-means** | Explica cómo k-means sobre embeddings de autoencoders convierte audio continuo en códigos discretos, y compara Jukebox, VQ-VAE, wav2vec y TextLess NLP. |
| [33:21](https://www.youtube.com/watch?v=wvE2n8u3drA&t=2001s) | **Aprendizaje no supervisado y escala de datos** | Compara un modelo supervisado con uno no supervisado basado en predecir el siguiente código frente a SimCLR, con 60% y 55% de accuracy, y argumenta que la escala de datos es lo que cierra la brecha. |
| [37:07](https://www.youtube.com/watch?v=wvE2n8u3drA&t=2227s) | **Clasificación de audio con transformers y wavelets** | Presenta el segundo trabajo, un transformer para clasificación de audio sin convoluciones, con un frontend de patches y una descomposición wavelet de Haar sobre los embeddings intermedios, sin parámetros adicionales. |
| [41:23](https://www.youtube.com/watch?v=wvE2n8u3drA&t=2483s) | **Arquitectura del frontend y resultados comparativos** | Describe el frontend de capas densas aprendido, el pooling y la comparación en mean average precision contra arquitecturas de visión como DenseNet, donde los transformers pequeños ya superan a los CNN. |
| [43:27](https://www.youtube.com/watch?v=wvE2n8u3drA&t=2607s) | **Qué aprende el frontend frente a Fourier** | Analiza los filtros aprendidos, que se parecen a detectores de onsets y ventanas tipo Hamming o Hanning, y muestra representaciones tiempo-frecuencia distintas según el problema. |
| [47:08](https://www.youtube.com/watch?v=wvE2n8u3drA&t=2828s) | **Conclusiones y turno de preguntas** | Resume que los transformers son un avance grande en investigación en general y cierra la charla, pasando la palabra al moderador para las preguntas. |
