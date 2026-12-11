# Lecture 10: What’s Going On Inside My Model?

**CS230 — Deep Learning (Otoño 2025)** · Clase 9 de 9 · 1 h 46 min · [Ver en YouTube](https://www.youtube.com/watch?v=Ozb1AR_F5MU)

## Resumen

Clase sobre cómo mirar adentro de los modelos de deep learning. Primero recorre métodos para CNNs (saliency maps, occlusion sensitivity, CAM, class model visualization, dataset search y deconvolución), y después los diagnósticos que usan los laboratorios de frontera: curvas de loss, scaling laws, benchmarks, contaminación y distribución de datos.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** saliency maps, integrated gradients, occlusion sensitivity, class activation maps, Grad-CAM, class model visualization, dataset search, transpose convolution (deconv), attention maps y embeddings, scaling laws (Chinchilla), contaminación de benchmarks, mixture of experts y routing, domain proportions y token drift

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Ozb1AR_F5MU) | **Introducción y agenda de la clase** | Se presenta el alcance de la clase: interpretar convoluciones y luego los métodos de análisis de modelos de frontera. |
| [02:42](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=162s) | **Caso: checkpoint de 200B que empeora** | Brainstorm grupal sobre qué inspeccionar (loss curves, error analysis, hardware, attention maps, scaling laws, mixture of experts) cuando un modelo falla de un día para otro. |
| [12:42](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=762s) | **Cuatro categorías de diagnóstico** | Se agrupan las ideas en entrenamiento y escalado, representaciones internas, datos y distribución, y niveles de evaluación del modelo y del workflow agéntico. |
| [14:51](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=891s) | **Caso del zoo y saliency maps** | Para dar confianza a un clasificador de animales se calcula el gradiente del score pre-softmax respecto a los píxeles, y se presenta integrated gradients. |
| [24:24](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=1464s) | **Occlusion sensitivity** | Se desliza un cuadrado oscuro por la imagen y se grafica cómo cambia la probabilidad de la clase verdadera. |
| [28:45](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=1725s) | **Class activation maps con global average pooling** | Se reemplazan las capas fully connected por global average pooling para conservar información espacial y ponderar los feature maps (CAM y Grad-CAM). |
| [36:47](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=2207s) | **Class model visualization por gradient ascent** | Se optimiza una imagen aleatoria para maximizar el score pre-softmax de una clase o de una activación interna, con regularización. |
| [42:50](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=2570s) | **Dataset search sobre feature maps** | Se buscan las imágenes que más activan un filtro, y se explica por qué las activaciones profundas ven recortes más grandes del input. |
| [48:35](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=2915s) | **Deconvolución y transpose convolutions** | Se muestra que una conv1d es una multiplicación matricial, su inversa por transposición, el truco sub-pixel y el unpooling con switches. |
| [1:00:03](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=3603s) | **Reconstrucción de activaciones y visualizaciones de Zeiler** | Se revierte la red desde la activación máxima de un feature map y se muestran resultados por capa de Zeiler y Fergus, junto con el video de Yosinski. |
| [1:12:12](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=4332s) | **Transformers: atención y embeddings** | Se contrasta con las CNNs y se explica cómo visualizar patrones de atención y embeddings con t-SNE, además de los trabajos de circuits e induction heads. |
| [1:18:39](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=4719s) | **Diagnósticos de entrenamiento y scaling laws** | Se revisan loss curves, gradient norms y telemetría, y el análisis de Chinchilla sobre compute, datos y tamaño del modelo. |
| [1:25:09](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=5109s) | **Benchmarks, contaminación y safety evals** | Se discuten capability benchmarks, error clusters, cómo detectar contaminación con n-gramas o embeddings, y evaluaciones de seguridad. |
| [1:32:35](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=5555s) | **Diagnósticos de datos y dashboards** | Se explican las proporciones por dominio, el token drift, el routing de mixture of experts y qué monitorean los laboratorios. |
| [1:39:05](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=5945s) | **Preguntas: datos de código y datos sintéticos** | Se debate qué dominios incluir al entrenar modelos de código, el rol de los datos sintéticos y el agotamiento de datos de calidad. |
| [1:45:37](https://www.youtube.com/watch?v=Ozb1AR_F5MU&t=6337s) | **Cierre y entregables del curso** | Se resume lo visto y se recuerdan los hitos finales y los proyectos. |
