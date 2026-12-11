# Stanford CS229M - Lecture 11: All-layer margin

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 11 de 20 · 1 h 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=GeXBfyrKfM4)

## Resumen

Charla de la clase de CS229M (Stanford, otoño 2021) sobre por qué las cotas de generalización clásicas (basadas en Rademacher y en la norma de los pesos) son demasiado pesimistas para redes profundas. Se propone una cota data-dependent y un nuevo margen, el all-layer margin, definido por la robustez de perturbaciones en todas las capas, junto con la demostración de un lema de descomposición del covering number que da cotas polinomiales en profundidad.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Generalization bounds, Rademacher complexity, Covering number, Lipschitz continuity, Data-dependent bounds, Generalized margin, All-layer margin, Ramp loss, Surrogate loss, Descomposición por capas del covering number, Normalized margin, Sharpness-aware minimization (SAM)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=GeXBfyrKfM4) | **Repaso de cotas de generalización previas** | Se recuerda la cota basada en Rademacher complexity y su dependencia exponencial en profundidad por la Lipschitz constant del peor caso. |
| [01:51](https://www.youtube.com/watch?v=GeXBfyrKfM4&t=111s) | **Motivación de cotas data-dependent** | Se listan las limitaciones de las cotas actuales y se plantea el objetivo de cotas que dependan de los datos de entrenamiento y puedan usarse como regularizador. |
| [05:08](https://www.youtube.com/watch?v=GeXBfyrKfM4&t=308s) | **Tipos de cotas y problema de uniform convergence** | Se comparan las cotas de tipo I y tipo II y por qué la reducción entre ellas falla cuando la complejidad depende de los datos. |
| [13:28](https://www.youtube.com/watch?v=GeXBfyrKfM4&t=808s) | **Loss aumentada y margen generalizado** | Se introduce la idea de cambiar la loss con un indicador de baja complejidad y se define el generalized margin con la cota de generalización asociada. |
| [29:37](https://www.youtube.com/watch?v=GeXBfyrKfM4&t=1777s) | **Prueba de la cota con generalized margin** | Se reutiliza la teoría de margen con ramp loss, se controla Rademacher complexity vía covering number y se aplica una unión sobre gamma. |
| [37:12](https://www.youtube.com/watch?v=GeXBfyrKfM4&t=2232s) | **Motivación del all-layer margin** | Se reinterpreta el margen normalizado como la mínima perturbación que cruza el borde de decisión y se extiende a perturbaciones en todas las capas. |
| [44:41](https://www.youtube.com/watch?v=GeXBfyrKfM4&t=2681s) | **Teorema con all-layer margin e intuición** | Se enuncia la cota que depende del all-layer margin mínimo y de la norma 1 de los pesos, y se interpreta cuándo el margen es grande. |
| [52:22](https://www.youtube.com/watch?v=GeXBfyrKfM4&t=3142s) | **Lema de descomposición del covering number** | Se reduce la cota a cubrir cada capa por separado, usando la corolario de covering number por capas. |
| [59:57](https://www.youtube.com/watch?v=GeXBfyrKfM4&t=3597s) | **Prueba de la Lipschitz-ness del all-layer margin** | Se demuestra que el margen es 1-Lipschitz en f con una construcción factible de perturbaciones y la desigualdad de Minkowski. |
| [1:18:35](https://www.youtube.com/watch?v=GeXBfyrKfM4&t=4715s) | **Comparación con cotas previas y extensiones** | Se compara la cota con Bartlett et al. 2017, se discute su relación con SGD y SAM, y se menciona la versión con margen promedio. |
| [1:28:34](https://www.youtube.com/watch?v=GeXBfyrKfM4&t=5314s) | **Cierre y preguntas finales** | Se resume la versión con margen promedio all-layer y se responden las últimas preguntas antes de terminar la clase. |
