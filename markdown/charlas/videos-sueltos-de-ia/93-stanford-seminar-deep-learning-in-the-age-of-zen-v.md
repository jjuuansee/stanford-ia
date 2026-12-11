# Stanford Seminar: Deep Learning in the Age of Zen, Vega, and Beyond

**Videos sueltos de IA** · Clase 93 de 98 · 1 h 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=2LksDHe43rU)

## Resumen

Charla de AMD sobre cómo los desafíos del deep learning, desde el fin de la ley de Moore hasta el consumo de memoria y cómputo, se conectan con sus productos de hardware y software. Recorre la evolución de las CNN, técnicas de compresión y precisión reducida, y las arquitecturas Zen (CPU x86) y Vega/Radeon Instinct (GPU), junto con el stack de software abierto ROCm. Cierra con preguntas del público sobre sesgos en reconocimiento facial, diseño de chips y competencia de mercado.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Ley de Moore y sus límites, Costo de tape-out, HBM (High Bandwidth Memory), Empaquetado 3D de memoria, Redes convolucionales (CNN), ImageNet y AlexNet, Precisión reducida (16 y 8 bits), Compresión de redes, Stochastic gradient descent, Roofline model, ROCm y MIOpen, HIP (portabilidad desde CUDA)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=2LksDHe43rU) | **Presentación del orador y agenda de la charla** | Se presenta el orador de AMD y se explica que la charla será una visión general de los desafíos del deep learning y los productos de la empresa. |
| [02:17](https://www.youtube.com/watch?v=2LksDHe43rU&t=137s) | **Experiencia de usuario y demanda de cómputo** | Se plantea que la experiencia de usuario en VR, imagen y video depende de un enorme cómputo, y que el volumen de datos crece muy rápido. |
| [06:59](https://www.youtube.com/watch?v=2LksDHe43rU&t=419s) | **Fin de la ley de Moore y costo de los chips** | Se explica que la frecuencia y la densidad de transistores ya no escalan como antes, y que el costo de un tape-out creció a decenas de millones de dólares, lo que da lugar a Moore's Law Plus. |
| [10:36](https://www.youtube.com/watch?v=2LksDHe43rU&t=636s) | **Memoria HBM y empaquetado tridimensional** | Se describe la memoria HBM como una forma de acercar la memoria al procesador para ganar ancho de banda, junto con la discusión sobre apilar chips y su refrigeración. |
| [14:51](https://www.youtube.com/watch?v=2LksDHe43rU&t=891s) | **Inmersión visual y auge del deep learning** | Se muestra cómo crece el número de operaciones por píxel en la visión y se hace un repaso histórico desde las redes de Hinton y LeCun hasta el aprendizaje de los sistemas en la práctica. |
| [22:47](https://www.youtube.com/watch?v=2LksDHe43rU&t=1367s) | **Por qué funcionan las CNN: jerarquía de features** | Se compara la extracción manual de features con redes que aprenden de bordes simples a conceptos de alto nivel, y se muestra el salto de precisión en ImageNet hasta niveles humanos. |
| [29:36](https://www.youtube.com/watch?v=2LksDHe43rU&t=1776s) | **Arquitecturas avanzadas y redes de baja precisión** | Se revisan redes cada vez más profundas como ResNet e Inception, técnicas de compresión, redes sparse y la tendencia a usar precisión reducida en los parámetros. |
| [33:50](https://www.youtube.com/watch?v=2LksDHe43rU&t=2030s) | **Reconocimiento facial y sesgos en los datos** | Se discute que el reconocimiento facial falla con personas de piel oscura y con variaciones de pose o iluminación, y que el problema depende de los datasets de entrenamiento. |
| [37:01](https://www.youtube.com/watch?v=2LksDHe43rU&t=2221s) | **Sistemas híbridos entre el datacenter y el edge** | Se describe un modelo en el que la nube entrena y el edge hace inferencia o aprendizaje híbrido, y se presenta la línea Radeon Instinct y el rol de RTG. |
| [46:27](https://www.youtube.com/watch?v=2LksDHe43rU&t=2787s) | **Stack de software abierto: ROCm y MIOpen** | Se presenta ROCm como plataforma abierta de compiladores y herramientas, y MIOpen como capa para frameworks como TensorFlow, Caffe y PyTorch, con bibliotecas matemáticas como BLAS y FFT. |
| [50:06](https://www.youtube.com/watch?v=2LksDHe43rU&t=3006s) | **HIP: portar código de CUDA a un entorno abierto** | Se explica la herramienta HIP, que traduce código CUDA y cuDNN a HCC, y se comentan resultados donde el código convertido llega a correr más rápido. |
| [56:20](https://www.youtube.com/watch?v=2LksDHe43rU&t=3380s) | **Zen: nueva arquitectura x86 con mejora de IPC** | Se describe Zen como un diseño x86 nuevo pensado para los límites de Moore, con 40% más IPC, SMT, caché rediseñada y posibilidad de agrupar núcleos. |
| [1:00:04](https://www.youtube.com/watch?v=2LksDHe43rU&t=3604s) | **Radeon Instinct y hoja de ruta de GPUs** | Se presentan las generaciones Polaris, Vega y Navi, la línea MI para machine intelligence y las mejoras de la unidad de cómputo, con HBM2 en Vega. |
| [1:01:37](https://www.youtube.com/watch?v=2LksDHe43rU&t=3697s) | **Roofline model y combinación CPU con GPU** | Se explica el roofline model, que relaciona el throughput con la intensidad aritmética, y cómo combinar CPUs Zen con una o más GPUs para cargas generales y de deep learning. |
| [1:04:12](https://www.youtube.com/watch?v=2LksDHe43rU&t=3852s) | **Entrenamiento frente a inferencia y precisión numérica** | Se explica que el entrenamiento con SGD necesita precisión de punto flotante mientras la inferencia tolera menos bits, y se compara el aprendizaje con neuronas biológicas y las LSTM. |
| [1:05:45](https://www.youtube.com/watch?v=2LksDHe43rU&t=3945s) | **GPUs de servidor y redes de mil capas** | Se aclara que las GPUs de servidor eliminan funciones multimedia, y se estima en alrededor de mil millones los parámetros de las redes más grandes de Google. |
| [1:07:20](https://www.youtube.com/watch?v=2LksDHe43rU&t=4040s) | **Diseño de chips, HLS, Vega y costo de fabricación** | Se analiza cómo la síntesis de alto nivel y el deep learning ayudan a validar diseños con miles de millones de transistores, y se mencionan el proceso de fabricación de Polaris y Vega. |
| [1:11:38](https://www.youtube.com/watch?v=2LksDHe43rU&t=4298s) | **Cuota de mercado y estrategia frente a la competencia** | Se responde sobre la cuota de AMD frente a Intel en x86 y sobre el liderazgo de la competencia en deep learning, señalando que el mercado de IA está en sus primeras etapas. |
