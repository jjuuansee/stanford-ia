# µP & Muon: Scaling Optimizers to Infinite Width

**CS312 — Deep Learning Alchemy** · Clase 5 de 12 · 1 h 08 min · [Ver en YouTube](https://www.youtube.com/watch?v=bZCbIoeY1fQ)

## Resumen

Clase de CS312 sobre cómo escalar optimizadores a ancho infinito. Primero se deriva µP con una parametrización abc para lograr stability y non-triviality (feature learning) al aumentar el width, y después se motiva Muon como optimizador espectral que usa Newton-Schulz en lugar de SVD, junto con una discusión de por qué funciona.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** µP (maximal update parametrization), abc parameterization, stability y non-triviality, Neural Tangent Kernel (NTK), feature learning, Kaiming initialization, variables de alineación (alpha, omega, u), transferencia de learning rate, operator norm / trust region, Muon, Newton-Schulz, Kimi K2

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=bZCbIoeY1fQ) | **Introducción: estabilidad al escalar modelos** | Se plantea que el optimizador debe comportarse bien en el límite de modelos infinitamente anchos y se anticipa el plan de la clase. |
| [01:44](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=104s) | **Plan: modelo simplificado y width µP** | En vez de ajustar scaling laws empíricas, se estudia un MLP apilado simplificado donde solo crece el width y el resto queda en O(1). |
| [06:00](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=360s) | **Stability, non-triviality y el límite NTK** | Se definen las dos propiedades buscadas y se muestra que el NTK es estable pero trivial porque no hace feature learning. |
| [11:09](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=669s) | **Parametrización abc y preguntas de motivación** | Se introducen los exponentes a, b, c para escala de salida, inicialización y learning rate por capa, y se discute por qué importa la transferencia de hiperparámetros. |
| [16:32](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=992s) | **Estabilidad de activaciones en la inicialización** | Por inducción se obtienen las restricciones sobre a y b y se muestra que la inicialización de Kaiming las cumple. |
| [23:17](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=1397s) | **Gradientes y modelo simplificado de SGD y Adam** | Se repite el análisis de escalas para los gradientes y se modela Adam como sign SGD para razonar sobre el tamaño de las actualizaciones. |
| [27:27](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=1647s) | **Activaciones durante el entrenamiento y alineación** | Se descompone el cambio de activaciones en cuatro términos y se introducen los exponentes de alineación alpha, omega y u. |
| [35:48](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=2148s) | **Interpretación de la alineación y supuestos** | Se aclara que alineación 1/2 equivale a matrices independientes y 1 a correlación total, y se advierte sobre la falta de cancelaciones catastróficas. |
| [38:55](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=2335s) | **Non-triviality y tabla de restricciones** | Se exige que algún término del cambio de logits sea Θ(1) y se obtiene la tabla de parametrizaciones válidas con full alignment o no alignment. |
| [43:13](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=2593s) | **Resultados empíricos de µP** | Se muestran experimentos donde el learning rate óptimo se mantiene estable con el width y los learning rates por capa mejoran el desempeño. |
| [47:21](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=2841s) | **Preguntas sobre trade-offs y cancelaciones** | Se discute si µP siempre es mejor y por qué las cancelaciones de términos principales son un problema para la non-triviality. |
| [49:26](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=2966s) | **De µP a Muon: descenso con operator norm** | Se reescribe gradient descent como operador proximal y se propone un trust region con operator norm, lo que da el Muon idealizado vía SVD. |
| [54:38](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=3278s) | **Muon en la práctica y Newton-Schulz** | Se reemplaza la SVD por una iteración de punto fijo con puras matmuls, eficiente en GPUs, junto con momentum y AdamW para los parámetros escalares. |
| [59:23](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=3563s) | **Muon a escala: nanoGPT speedrun y Kimi K2** | Se muestran las ganancias en wall clock y los ajustes de weight decay y escala de updates para igualar a AdamW en Kimi K2. |
| [1:01:58](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=3718s) | **Por qué funciona Muon: el quintic y los singular values** | Se discuten las explicaciones empíricas, el quintic que no converge a 1 y los trabajos que muestran que lo clave es amplificar los singular values pequeños. |
| [1:07:12](https://www.youtube.com/watch?v=bZCbIoeY1fQ&t=4032s) | **Cierre y takeaways de la unidad** | Se resume el paso de µP a un optimizador espectral y se dejan lecciones sobre fenómenos centrales, abstracciones y sus límites. |
