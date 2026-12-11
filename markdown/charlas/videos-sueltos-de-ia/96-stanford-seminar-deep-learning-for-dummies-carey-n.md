# Stanford Seminar - "Deep Learning for Dummies" Carey Nachenberg of Symantec and UCLA CS

**Videos sueltos de IA** · Clase 96 de 98 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=hvIptUuUCdU)

## Resumen

Carey Nachenberg (Symantec y UCLA) presenta una introducción intuitiva al deep learning, con pocas matemáticas. Parte del modelo de Ising de la física y de la energía y la distribución de Boltzmann, y llega a las Restricted Boltzmann Machines y a las Deep Belief Networks, que aprenden representaciones jerárquicas sin feature engineering manual. Cierra con los catalizadores del auge actual (GPUs, datos, entrenamiento capa por capa) y con ejemplos de reconocimiento de voz e imágenes.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Deep learning como aprendizaje de representaciones jerárquicas, Feature engineering manual vs. aprendizaje automático de features, Modelo de Ising, Función de energía, Distribución de Boltzmann, Restricted Boltzmann Machine (RBM), Modelo generativo y muestreo de Gibbs, Gradient descent para ajustar pesos, Entrenamiento capa por capa (greedy layer-wise pre-training), Deep Belief Network, Detección de anomalías por reconstrucción, GPUs para deep learning, ImageNet y error top-5, Datos masivos como catalizador

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=hvIptUuUCdU) | **Presentación de la charla y objetivo intuitivo** | El expositor se presenta, aclara que no es matemático y plantea que la meta es dar una intuición de qué es el deep learning y por qué funciona. |
| [02:15](https://www.youtube.com/watch?v=hvIptUuUCdU&t=135s) | **Qué es machine learning y deep learning** | Se define machine learning como algoritmos que aprenden conceptos a partir de datos y deep learning como el aprendizaje de capas de abstracciones cada vez más complejas. |
| [04:19](https://www.youtube.com/watch?v=hvIptUuUCdU&t=259s) | **Feature engineering manual frente a features automáticas** | Se compara el ML tradicional, donde un humano diseña las features (por ejemplo, palabras clave de spam), con el deep learning, que descubre lo relevante por sí solo. |
| [05:21](https://www.youtube.com/watch?v=hvIptUuUCdU&t=321s) | **Modelo de Ising: spins, pesos y simulación** | Se introduce el modelo de Ising de la física, con átomos que apuntan arriba o abajo y pesos que los correlacionan, y se muestra una simulación probabilística de una carita feliz. |
| [11:03](https://www.youtube.com/watch?v=hvIptUuUCdU&t=663s) | **Energía del sistema y distribución de Boltzmann** | Se define la energía de una configuración y cómo las configuraciones de baja energía aparecen con mayor probabilidad, lo que lleva a la distribución de Boltzmann. |
| [19:52](https://www.youtube.com/watch?v=hvIptUuUCdU&t=1192s) | **Modelo de Ising 3D: capas visible y oculta** | Se pasa a dos planos conectados solo entre sí, uno visible y otro oculto, y se muestra cómo el sistema genera patrones (daydreaming) según sus pesos. |
| [32:23](https://www.youtube.com/watch?v=hvIptUuUCdU&t=1943s) | **Hinton y Sejnowski: RBMs y entrenamiento por gradient descent** | Se explica cómo Hinton y Sejnowski usaron las RBMs para codificar memorias y cómo gradient descent ajusta los pesos para que una imagen de entrenamiento tenga baja energía. |
| [36:02](https://www.youtube.com/watch?v=hvIptUuUCdU&t=2162s) | **Regularidades entre imágenes y features ocultas** | Se muestra cómo los pesos aprendidos capturan regularidades comunes entre imágenes, como partes de ojos o narices, que se representan en las neuronas ocultas. |
| [46:54](https://www.youtube.com/watch?v=hvIptUuUCdU&t=2814s) | **Analogía del chef y representación oculta de la imagen** | Una analogía con el tomate en la cocina ilustra cómo la RBM detecta elementos comunes, y al fijar la capa visible las neuronas ocultas forman una descripción de alto nivel de la imagen. |
| [49:58](https://www.youtube.com/watch?v=hvIptUuUCdU&t=2998s) | **Apilado de RBMs y Deep Belief Networks** | Se entrena una segunda RBM sobre las representaciones de la primera, lo que da capas sucesivas de abstracción y forma una Deep Belief Network. |
| [54:37](https://www.youtube.com/watch?v=hvIptUuUCdU&t=3277s) | **Niveles de abstracción: bordes, rasgos faciales y neurona de gato** | Se describe cómo las capas profundas pasan de bordes a partes de rostros y caras completas, y el ejemplo del sistema de Google que aprendió a detectar gatos sin etiquetas. |
| [58:49](https://www.youtube.com/watch?v=hvIptUuUCdU&t=3529s) | **Reconstrucción de inputs ruidosos y detección de anomalías** | El modelo reconstruye rostros parciales o ruidosos y, si la entrada no se parece a lo entrenado, la reconstrucción difiere mucho, lo que sirve para detectar anomalías en seguridad informática. |
| [1:02:27](https://www.youtube.com/watch?v=hvIptUuUCdU&t=3747s) | **Resultados recientes en voz e imágenes** | Se presentan Deep Speech de Baidu, el resultado de Microsoft en ImageNet (4,94% de error top-5, mejor que el humano) y DeepFace de Facebook, comparándolos con sistemas hechos a mano. |
| [1:09:45](https://www.youtube.com/watch?v=hvIptUuUCdU&t=4185s) | **Catalizadores: GPUs, datos y entrenamiento capa por capa** | Se explica por qué hubo un auge reciente: el entrenamiento greedy layer-wise de Hinton en 2006, el poder de cómputo de las GPUs y la enorme cantidad de datos de internet. |
| [1:12:17](https://www.youtube.com/watch?v=hvIptUuUCdU&t=4337s) | **Memoria visual humana como analogía** | Se propone que el cerebro podría codificar memorias visuales como activaciones de neuronas de alto nivel (tipo neurona de gato), no como imágenes completas, lo que explicaría la reconstrucción y la detección de anomalías. |
| [1:16:29](https://www.youtube.com/watch?v=hvIptUuUCdU&t=4589s) | **Conclusión y cierre** | Se resume que el deep learning aprende niveles de abstracción útiles para clasificar, reconstruir, detectar anomalías y buscar, y el expositor cierra con una mención a su novela. |
