# Basic Hyperparameter Tuning and Scaling Predictions

**CS312 — Deep Learning Alchemy** · Clase 3 de 12 · 30 min · [Ver en YouTube](https://www.youtube.com/watch?v=GaUI0MqNx-Q)

## Resumen

Repaso del quiz de Stanford CS312 sobre hyperparameter tuning y scaling predictions. Se muestran los resultados reales de experimentos sobre varianza run-to-run, jitter, batch size, warmup, decay schedules (WSD), normas de parámetros y gradientes, scaling laws y sensibilidad a perturbaciones, contrastándolos con papers conocidos. El foco es construir mental models empíricos y saber cuándo confiar en ellos.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** run-to-run standard deviation, jitter, batch size scaling (1/√B), warmup, WSD schedule, learning rate sweep, weight decay, parameter norm / gradient norm, QKNorm, scaling laws, extrapolación, seeds de initialization y data

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=GaUI0MqNx-Q) | **Introducción: cómo leer los experimentos y papers** | Se explica que los resultados son experimentos reales, mientras que los mental model updates son opiniones, y que los papers sirven para generar hipótesis pero no siempre aplican a este setting. |
| [01:38](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=98s) | **Q1: Desvío estándar run-to-run entre seeds** | El desvío run-to-run al variar ambos seeds es ~0.003 en val loss, y variar solo initialization o solo data da casi la misma varianza, en línea (con matices) con papers previos. |
| [04:20](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=260s) | **Q1b: Training jitter en train vs val loss** | El jitter es ~0.04 en train loss y mucho menor en val loss, y casi no depende del learning rate schedule sino de los datos. |
| [06:26](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=386s) | **Mental models sobre ruido y significancia** | Diferencias de ~0.003 en val loss no son significativas mientras que ~0.02 sí, y el entrenamiento es inestable ante pequeñas perturbaciones. |
| [07:30](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=450s) | **Q2: Jitter y batch size (1/√B)** | El jitter escala aproximadamente como 1/√B porque la varianza del batch domina, y no cambia con el learning rate. |
| [09:39](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=579s) | **Q3: Efecto de saltear el warmup** | Sin warmup la loss empeora ~0.1 y el cambio se refleja sobre todo en un pico de la activation norm al inicio. |
| [11:41](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=701s) | **Q4: Recortar la fase de decay en WSD** | Se necesita un decay de ~20% del entrenamiento para recuperar casi todo el beneficio, aunque el valor depende mucho del setting y del learning rate tuneado. |
| [15:19](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=919s) | **Q5: Warmup y learning rate óptimo** | Más warmup aumenta la tolerancia a learning rates altos y el warmup óptimo ronda 20-30%, lo que sugiere pensarlo como número fijo de steps. |
| [17:22](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=1042s) | **Discusión: linear vs WSD y momentum en warmup** | Se debate por qué linear decay no siempre es óptimo y si el warmup se relaciona con el momentum buffer de AdamW. |
| [20:02](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=1202s) | **Q6: Trayectorias de parameter norm y weight decay** | La parameter norm crece menos con learning rate bajo y weight decay, y solo la combinación de ambos la hace decrecer. |
| [21:06](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=1266s) | **Q6b: Gradient norm y paper AdamC** | Ninguna gradient norm se duplica en este setting, a diferencia de lo observado en AdamC, ilustrando que los papers no siempre transfieren. |
| [22:41](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=1361s) | **Por qué crece la norma: LayerNorm y schedule** | Los gradientes ortogonales hacen crecer la parameter norm en cada update, y el learning rate schedule y el weight decay interactúan con ese drift. |
| [24:43](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=1483s) | **Q7: Extrapolación con scaling laws** | Se ajustan scaling laws con d4 a d9 para predecir hasta d16, y dropout mejora más rápido que las otras variantes aunque sea peor en modelos chicos. |
| [26:47](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=1607s) | **Q7b: QKNorm, epochs y gap en d9** | Distintas elecciones de hyperparameters cambian el scaling, y sin QKNorm d9 sufre por learning rates demasiado altos. |
| [28:23](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=1703s) | **Q8: Perturbar un token y la varianza total** | Perturbar un solo token al inicio captura buena parte de la varianza del entrenamiento, coherente con papers que perturban un bit de initialization. |
| [29:54](https://www.youtube.com/watch?v=GaUI0MqNx-Q&t=1794s) | **Anuncios: próxima tarea y compute** | La próxima asignación cubre hyperparameters y varianza con el Noisy Quadratic model y MUP, con sweeps del instructor y aviso de lanzar experimentos temprano por la concurrencia de Modal. |
