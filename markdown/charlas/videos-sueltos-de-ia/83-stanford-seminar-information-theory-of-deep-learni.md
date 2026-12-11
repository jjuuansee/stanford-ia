# Stanford Seminar - Information Theory of Deep Learning, Naftali Tishby

**Videos sueltos de IA** · Clase 83 de 98 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=XL07WEc2TRI)

## Resumen

Naftali Tishby presenta su teoría de que el entrenamiento de redes neuronales profundas puede entenderse a partir de la teoría de la información, usando el «plano de información» para seguir cómo cambian la información sobre la entrada y sobre la etiqueta en cada capa. Según su análisis, el entrenamiento pasa por una fase de ajuste de etiquetas y otra de compresión por difusión del ruido del gradiente, y la cantidad de compresión se relaciona con la generalización y el número de muestras necesarias. La charla incluye evidencia experimental, críticas a las cotas PAC/VC clásicas y preguntas del público.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Información mutua, Plano de información, Data processing inequality, Cadena de Markov de representaciones, Cota PAC/VC y dimensión VC, Compresión de representaciones, Fase de ajuste y fase de difusión, Ruido del gradiente en SGD, Ecuación de Fokker-Planck, Curva rate-distortion, Equipartición asintótica, Colapso de dimensionalidad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:11](https://www.youtube.com/watch?v=XL07WEc2TRI&t=11s) | **Historia de las redes neuronales hasta el deep learning** | Repaso del neurón de McCulloch-Pitts, el perceptrón, la crítica de Minsky y Papert, el resurgimiento en los 80 y el auge de las redes profundas desde 2006. |
| [07:34](https://www.youtube.com/watch?v=XL07WEc2TRI&t=454s) | **Tres ingredientes para entender el deep learning** | Se presenta el enfoque combinando una nueva teoría del aprendizaje, la teoría de la información y la dinámica estocástica del entrenamiento con SGD. |
| [12:42](https://www.youtube.com/watch?v=XL07WEc2TRI&t=762s) | **Capas como cadena de Markov e información mutua** | Se modela la red como una cadena de representaciones y se definen la divergencia KL y la información mutua, con la desigualdad de procesamiento de datos. |
| [20:04](https://www.youtube.com/watch?v=XL07WEc2TRI&t=1204s) | **Encoder, decoder y los dos números que predicen el resultado** | Cada capa se describe por la información de su encoder y de su decoder, que determinan el error de generalización y la complejidad muestral. |
| [21:36](https://www.youtube.com/watch?v=XL07WEc2TRI&t=1296s) | **Trayectorias de las capas en el plano de información** | Se muestran experimentos repetidos cien veces en los que las capas evolucionan en el plano de información según avanza el entrenamiento. |
| [26:49](https://www.youtube.com/watch?v=XL07WEc2TRI&t=1609s) | **Fases de aprendizaje: ajuste de etiquetas y olvido** | Una fase rápida de ajuste empírico de las etiquetas es seguida por una fase lenta en la que la red aprende a olvidar los detalles irrelevantes de la entrada. |
| [32:04](https://www.youtube.com/watch?v=XL07WEc2TRI&t=1924s) | **Cotas PAC/VC clásicas y por qué no sirven aquí** | Se explica la cota de generalización basada en la cardinalidad o la dimensión VC y se argumenta que es vacía para redes con millones de parámetros. |
| [36:47](https://www.youtube.com/watch?v=XL07WEc2TRI&t=2207s) | **Cuantización de la entrada y patrones típicos** | En lugar de cubrir la clase de hipótesis, se particiona la entrada en celdas homogéneas respecto de la etiqueta, usando equipartición asintótica de la teoría de la información. |
| [41:27](https://www.youtube.com/watch?v=XL07WEc2TRI&t=2487s) | **Compresión como cota de generalización y sobrecompresión** | Se deriva una cota en función de la información mutua entre representación y entrada, se relaciona con la curva rate-distortion y se discute el sobreajuste por compresión excesiva con pocos datos. |
| [49:16](https://www.youtube.com/watch?v=XL07WEc2TRI&t=2956s) | **Ruido del gradiente: fases de drift y difusión** | Se muestra la relación entre la media y la desviación estándar de los gradientes por capa, con dos fases: señal alta al principio y ruido dominante después. |
| [55:32](https://www.youtube.com/watch?v=XL07WEc2TRI&t=3332s) | **Convergencia de las capas al bound óptimo** | Comparando con el algoritmo de Blahut-Arimoto, las capas quedan muy cerca de la curva óptima de información, formando un código sucesivamente refinable. |
| [1:00:11](https://www.youtube.com/watch?v=XL07WEc2TRI&t=3611s) | **Dinámica de Langevin y por qué las redes profundas convergen más rápido** | Se explica la difusión del gradiente en dimensiones irrelevantes y cómo tener varias capas en paralelo acelera la compresión. |
| [1:04:22](https://www.youtube.com/watch?v=XL07WEc2TRI&t=3862s) | **Proyección de capas y colapso de dimensionalidad** | Mediante escalado multidimensional se visualiza cómo las capas altas se agrupan en una variedad de baja dimensión que retiene la variable relevante. |
| [1:09:02](https://www.youtube.com/watch?v=XL07WEc2TRI&t=4142s) | **Implicancias: simetría, transfer learning y neurociencia** | Se discuten las consecuencias de la teoría para la simetría del problema, la transferencia entre tareas y la crítica a interpretar neuronas individuales. |
| [1:12:41](https://www.youtube.com/watch?v=XL07WEc2TRI&t=4361s) | **Preguntas sobre SGD, compresión y generalización** | Se responde qué papel cumple el ruido del SGD en la pérdida de información y cómo se conecta la compresión con las cotas de estabilidad. |
| [1:16:52](https://www.youtube.com/watch?v=XL07WEc2TRI&t=4612s) | **Preguntas sobre número de capas y tamaño de mini-batch** | Se aclara que agregar capas sin límite es redundante, que la cantidad útil depende de las fases de la topología, y que el tamaño de mini-batch influye en el aprendizaje. |
