# Lecture 3 - Autoregressive Models

**CS236 — Deep Generative Models (2023)** · Clase 3 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=tRArbBf-AbI)

## Resumen

La clase presenta los modelos autoregresivos como una familia de modelos generativos basada en la regla de la cadena, que factoriza una distribución conjunta en condicionales. Muestra cómo aproximar esos condicionales con regresión logística, NADE, autoencoders enmascarados y RNNs, y cómo cada variante cambia el número de parámetros, el costo de evaluar y muestrear, y la calidad de las muestras.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Regla de la cadena (chain rule), Modelo autoregresivo, Ordenamiento de variables, Maximum likelihood, Regresión logística por píxel, FVSBN, NADE y weight sharing, Softmax y mezcla de Gaussianas, Autoencoder enmascarado (masking), Muestreo secuencial, RNN y estado oculto, Modelado a nivel carácter

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tRArbBf-AbI) | **Repaso del marco de modelos generativos** | Se recuerdan los datos IID, la familia de modelos, la divergencia con la distribución real y los usos: muestreo, likelihood, detección de anomalías y representaciones. |
| [04:46](https://www.youtube.com/watch?v=tRArbBf-AbI&t=286s) | **Regla de la cadena y factorización de distribuciones** | Cualquier distribución se factoriza como producto de condicionales en cualquier orden; las Bayes nets simplifican con independencias y las redes neuronales aproximan esos condicionales. |
| [11:10](https://www.youtube.com/watch?v=tRArbBf-AbI&t=670s) | **MNIST binarizado como caso de estudio** | Se plantea modelar 784 variables binarias de MNIST binarizado para aprender una distribución que genere imágenes parecidas a las del entrenamiento. |
| [13:45](https://www.youtube.com/watch?v=tRArbBf-AbI&t=825s) | **Ordenamiento de píxeles y regresión logística** | Se elige un orden raster y cada píxel se predice con regresión logística sobre los anteriores, mientras se explica por qué las tablas condicionales no escalan. |
| [21:14](https://www.youtube.com/watch?v=tRArbBf-AbI&t=1274s) | **Evaluación de likelihood y muestreo secuencial** | Se muestra cómo calcular la probabilidad de un dato multiplicando condicionales, cómo muestrear píxel a píxel y cómo crece la cantidad de parámetros. |
| [27:11](https://www.youtube.com/watch?v=tRArbBf-AbI&t=1631s) | **Limitaciones de FVSBN y paso a redes profundas** | Los resultados con regresión logística en Caltech 101 son pobres porque el modelo no captura dependencias complejas, lo que motiva usar redes más profundas. |
| [28:17](https://www.youtube.com/watch?v=tRArbBf-AbI&t=1697s) | **NADE: pesos compartidos entre condicionales** | Una capa oculta por condicional con matrices atadas reduce los parámetros de cuadráticos a lineales en n y permite reutilizar cálculos al evaluar. |
| [36:18](https://www.youtube.com/watch?v=tRArbBf-AbI&t=2178s) | **Muestras de NADE y preguntas sobre etiquetas** | Se muestran muestras de NADE en MNIST y se discute si conviene usar las etiquetas, si la estructura impuesta sesga el modelo y cómo verificar la proporción de dígitos generados. |
| [44:48](https://www.youtube.com/watch?v=tRArbBf-AbI&t=2688s) | **Variables discretas y continuas: softmax y mezclas** | Para K valores discretos la salida usa softmax y, para datos continuos, la salida parametriza una mezcla de K Gaussianas. |
| [49:42](https://www.youtube.com/watch?v=tRArbBf-AbI&t=2982s) | **Autoencoders y por qué no son generativos** | Se compara la estructura encoder-decoder con el modelo autoregresivo y se explica que, sin una forma de generar la entrada del decoder, el autoencoder no samplea. |
| [56:58](https://www.youtube.com/watch?v=tRArbBf-AbI&t=3418s) | **Masking: autoregresión en una sola pasada** | Enmascarar conexiones de una red tipo autoencoder impone un orden y permite predecir todos los condicionales en un forward pass durante el entrenamiento, aunque el muestreo sigue siendo secuencial. |
| [1:10:40](https://www.youtube.com/watch?v=tRArbBf-AbI&t=4240s) | **RNNs como modelos autoregresivos** | Un estado oculto que se actualiza recursivamente resume todo el pasado con un número fijo de parámetros, independiente de la longitud de la secuencia. |
| [1:18:14](https://www.youtube.com/watch?v=tRArbBf-AbI&t=4694s) | **Texto a nivel carácter y límites de las RNNs** | Se muestran ejemplos de texto generado con RNNs entrenadas en Shakespeare, Wikipedia y nombres, y se señalan sus límites: el cuello de botella de un solo vector y la evaluación secuencial que no aprovecha bien las GPUs. |
