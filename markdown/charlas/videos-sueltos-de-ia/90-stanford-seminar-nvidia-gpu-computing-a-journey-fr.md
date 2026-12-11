# Stanford Seminar - NVIDIA GPU Computing: A Journey from PC Gaming to Deep Learning

**Videos sueltos de IA** · Clase 90 de 98 · 1 h 06 min · [Ver en YouTube](https://www.youtube.com/watch?v=98Xis1W1mMk)

## Resumen

Stuart Overman, vicepresidente de ingeniería de GPU ASIC en NVIDIA, recorre la evolución de la GPU desde los gráficos 3D para PC gaming hasta el cómputo paralelo y el deep learning. Repasa arquitecturas como G80, Fermi, Kepler, Pascal y Volta, con foco en la eficiencia energética, los tensor cores y la plataforma para entrenamiento, inferencia y conducción autónoma.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** GPU computing, Throughput vs latencia, Shader unificado, CUDA, Eficiencia energética (performance por watt), Mixed precision (FP16/FP32), Tensor cores, NVLink, Deep learning e ImageNet, TensorRT, Drive PX 2 y DLA, Pipeline gráfico clásico

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=98Xis1W1mMk) | **Presentación del orador y agenda de la charla** | Stuart Overman se presenta, relaciona su paso por Stanford con NVIDIA y anuncia el recorrido desde gaming hasta deep learning. |
| [01:44](https://www.youtube.com/watch?v=98Xis1W1mMk&t=104s) | **Negocio de NVIDIA y el mercado de gaming** | Se describen las líneas de negocio (GeForce, Quadro, Tesla, Tegra), el modelo de plataforma y el peso del PC gaming, GeForce Now y las consolas. |
| [06:24](https://www.youtube.com/watch?v=98Xis1W1mMk&t=384s) | **Computación de alto rendimiento y Tesla V100** | Se muestran las aplicaciones de simulación y visualización en HPC y las cifras del chip Volta V100: transistores, TFLOPS y ancho de banda. |
| [08:32](https://www.youtube.com/watch?v=98Xis1W1mMk&t=512s) | **Historia de los gráficos 3D y el pipeline clásico** | Se explica cómo la GPU nació para renderizar triángulos en tiempo real y cómo funcionaban los vertex y pixel shaders y los formatos numéricos de esa época. |
| [13:56](https://www.youtube.com/watch?v=98Xis1W1mMk&t=836s) | **G80, shader unificado y nacimiento de CUDA** | La G80 unifica los shaders en un mismo hardware, agrega soporte para cómputo general y da origen a CUDA como interfaz en C/C++. |
| [17:32](https://www.youtube.com/watch?v=98Xis1W1mMk&t=1052s) | **Throughput computing frente a latency computing** | Se contrasta el diseño de la CPU, orientado a minimizar la latencia, con el de la GPU, orientado a maximizar el trabajo por unidad de tiempo. |
| [20:10](https://www.youtube.com/watch?v=98Xis1W1mMk&t=1210s) | **Fermi, Kepler y el giro hacia la eficiencia energética** | Se comparan Fermi y Kepler, el cambio de diseño ancho y lento para mejorar el performance por watt y el supercomputador Titan. |
| [28:35](https://www.youtube.com/watch?v=98Xis1W1mMk&t=1715s) | **Pascal, FP16 y demo de gaming con GTX 1080 Ti** | Se presentan Pascal con FP16 nativo, NVLink y HBM2, seguidos de una demostración de gráficos fotorrealistas en tiempo real. |
| [32:28](https://www.youtube.com/watch?v=98Xis1W1mMk&t=1948s) | **Volta V100 y tensor cores para matrix multiplication** | Se detallan las mejoras de Volta frente a Pascal y cómo los tensor cores calculan productos de matrices 4x4 en precisión mixta. |
| [38:29](https://www.youtube.com/watch?v=98Xis1W1mMk&t=2309s) | **NVLink, DGX-1 y supercomputadoras Summit y Sierra** | Se explica por qué el ancho de banda entre GPUs importa tanto como el cómputo y se presentan las configuraciones DGX-1 y las supercomputadoras basadas en Volta. |
| [43:06](https://www.youtube.com/watch?v=98Xis1W1mMk&t=2586s) | **Fin de la Ley de Moore y motivación del deep learning** | Se plantea que el rendimiento de un solo hilo se estancó y que la combinación de big data, algoritmos y GPUs hizo viable el deep learning, con una introducción a las redes densas. |
| [46:18](https://www.youtube.com/watch?v=98Xis1W1mMk&t=2778s) | **Convergencia de gráficos y cómputo en la plataforma** | Se explica que la GPU se volvió un motor de cómputo general con algo de hardware fijo y que NVIDIA vende un ciclo completo de entrenamiento, inferencia y telemetría. |
| [48:50](https://www.youtube.com/watch?v=98Xis1W1mMk&t=2930s) | **Hitos del deep learning y crecimiento de los modelos** | Se repasan AlexNet en ImageNet 2012, AlphaGo, el reconocimiento de voz y lectura de labios, y el aumento de parámetros y FLOPs de los modelos. |
| [51:57](https://www.youtube.com/watch?v=98Xis1W1mMk&t=3117s) | **DGX-1, frameworks y optimización con TensorRT** | Se presentan los sistemas DGX con frameworks preinstalados y TensorRT como runtime de inferencia, con ejemplos de aceleración sobre ResNet-50. |
| [58:00](https://www.youtube.com/watch?v=98Xis1W1mMk&t=3480s) | **Automotriz: Drive PX 2, Xavier, DLA y conducción autónoma** | Se describe la plataforma de conducción autónoma y el SoC Xavier con el acelerador DLA, y se usan casos límite como un colectivo o un peatón para justificar el deep learning. |
| [1:05:20](https://www.youtube.com/watch?v=98Xis1W1mMk&t=3920s) | **Cierre y llamado a internships y empleos** | Se cierra la charla invitando a sumarse a NVIDIA, con mención a la feria de empleo de la semana siguiente. |
