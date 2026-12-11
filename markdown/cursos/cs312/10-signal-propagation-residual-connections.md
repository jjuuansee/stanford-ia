# Signal Propagation & Residual Connections

**CS312 — Deep Learning Alchemy** · Clase 10 de 12 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=QLb1KU19C0Y)

## Resumen

Clase sobre cómo entrenar redes muy profundas: se analiza empíricamente por qué las residual connections funcionan, se hace un análisis de signal propagation al estilo muP (varianzas, Jacobiano, normalización, pre/post-norm) y se muestran alternativas exóticas sin skip connections y variantes modernas como hyper-connections y mHC de DeepSeek.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** residual connection, signal propagation, ResNet v2, pre-norm vs post-norm, LayerNorm / batch norm, análisis de varianzas al estilo muP, Jacobiano end-to-end, trainable depth, inicialización ortogonal, redes skipless, hyper-connections, matrices doblemente estocásticas (mHC)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=QLb1KU19C0Y) | **Introducción: arquitectura y por qué es difícil** | Se plantea que las arquitecturas se desarrollaron más por ablaciones empíricas que por teoría, y se anuncia el foco en componentes tractables. |
| [01:11](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=71s) | **Historia: entrenar redes profundas era difícil** | Repaso del pre-entrenamiento capa por capa, la inicialización y normalización, y cómo ResNet resolvió que redes de 56 capas rindieran peor que las de 20. |
| [06:00](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=360s) | **Plan de la clase y residual connection** | Se presenta la idea de la residual como autopista de señal hacia adelante y atrás, y las tres partes de la clase. |
| [09:33](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=573s) | **ResNet v1 vs v2: mantener limpio el residual** | Quitar la ReLU del camino residual mejora el entrenamiento de redes de 1000 capas. |
| [11:40](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=700s) | **Ablaciones: escalado, gating y dropout en el residual** | Cualquier intervención sobre el residual stream (escalas, gates, dropout, ruido) empeora el entrenamiento, y el dropout es especialmente destructivo en el backward. |
| [17:29](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=1049s) | **Capas que casi no aportan: vista como ensemble** | Las redes residuales funcionan como ensemble de caminos cortos, por lo que se pueden eliminar capas sin gran pérdida, incluso en LLMs. |
| [24:49](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=1489s) | **Preguntas sobre residuals y profundidad efectiva** | Discusión sobre el ensemble, pruning y por qué entrenar modelos grandes sigue siendo más fácil. |
| [26:53](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=1613s) | **Teoría de signal propagation estilo muP** | Se plantea el análisis de magnitudes y correlaciones entre vectores propagados, con el parámetro chi que separa regímenes ordenado y caótico. |
| [34:09](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=2049s) | **Trainable depth y predicciones empíricas** | Sigma W y sigma b determinan la profundidad entrenable, y las predicciones coinciden con la accuracy en MNIST y con dropout. |
| [39:27](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=2367s) | **Cómo se calcula chi y la correlación** | Respuesta a preguntas sobre el cálculo de C y chi a partir del decaimiento de la correlación. |
| [40:28](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=2428s) | **Normalización y crecimiento del residual stream** | Sin normalización la norma crece exponencialmente; con norm crece linealmente, y escalar por 1/sqrt(L) o inicializar alpha en 0 permite entrenar sin batch norm. |
| [48:00](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=2880s) | **Pre-norm vs post-norm en transformers** | Post-norm pone LayerNorm en el camino residual y hace que las últimas capas dominen el gradiente; pre-norm es más parejo, y hoy se usan norms antes y después. |
| [53:12](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=3192s) | **Más allá de batch norm y conclusiones** | ReZero, Fixup y el truco de inicializar en identidad, más la lección de trackear varianzas y preguntas sobre pre/post-norm. |
| [59:31](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=3571s) | **Redes profundas sin skip connections** | Con Jacobiano end-to-end cercano a isometría, tanh en zona lineal y matrices ortogonales se entrenan ConvNets de 10.000 capas. |
| [1:08:24](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=4104s) | **Transformers sin skip connections** | Attention apilada colapsa las representaciones de los tokens; diseñando el patrón de mezcla end-to-end se logra un transformer skipless entrenable. |
| [1:12:01](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=4321s) | **Hyper-connections y mHC de DeepSeek** | Múltiples residual streams mezclados con matrices inicializadas en identidad, y la variante con matrices doblemente estocásticas usada en DeepSeek V4. |
| [1:18:16](https://www.youtube.com/watch?v=QLb1KU19C0Y&t=4696s) | **Cierre y adelanto de attention residuals** | Resumen de que la señal es clave para redes profundas, aunque no es una ley absoluta, y adelanto de attention en la dimensión de profundidad. |
