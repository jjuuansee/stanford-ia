# Optimization Hyperparameter Invariants Predictions

**CS312 — Deep Learning Alchemy** · Clase 6 de 12 · 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=hpkd9OYyrXU)

## Resumen

Repaso del quiz de CS312 sobre hyperparameter scaling y parametrizaciones (depth muP, CompleteP, almost muP, Hyperball), apoyado en los experimentos de la tarea. Se razona cada respuesta con reglas empíricas como la relación learning rate × weight decay, los barridos de momentum según batch size y cómo escalar hiperparámetros con batch grande.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** depth muP, CompleteP, residual stream RMS, alignment, learning rate × weight decay, cosine decay, momentum sweep, almost muP, Hyperball, transfer del learning rate, batch size grande, scaling de weight decay

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=hpkd9OYyrXU) | **Depth muP vs CompleteP: ratio de RMS** | Se analiza qué pasa con bloques de parámetros compartidos y por qué el ratio del residual RMS es mucho menor en CompleteP, ya que su multiplicador chico hace que los embeddings dominen. |
| [03:12](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=192s) | **Qué parametrización gana tras 5 pasos** | Por alineación perfecta entre módulos conviene el escalado 1/r de CompleteP, que supera a depth muP y al baseline. |
| [05:00](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=300s) | **Barrido de LR y weight decay con cosine decay** | La diagonal learning rate × weight decay es la constante clave y el heat map determina el ranking de losses entre configuraciones. |
| [06:23](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=383s) | **Penalización por desviarse del producto LR×WD** | La pérdida crece como un cuadrático en el log del producto, con una constante del orden de 0.01, lo que permite predecir el gap respecto al óptimo. |
| [08:00](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=480s) | **Extrapolación de scaling laws: Hyperball vs AdamW** | Hyperball se comporta de forma casi lineal y se puede extrapolar la recta, mientras que AdamW tiene un escalado más irregular a gran escala. |
| [09:12](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=552s) | **Barrido de momentum con distintos batch sizes** | Con batch chico el loss es insensible al momentum, mientras que con batch grande el óptimo se acerca a 0.99 y quitar el momentum es catastrófico. |
| [11:24](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=684s) | **Almost muP: transferencia del learning rate óptimo** | Como el readout aporta poco, almost muP se comporta cerca de muP y el ratio del LR óptimo entre widths es cercano a 1. |
| [13:30](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=810s) | **Penalización por transferir el LR en almost muP** | Transferir directamente el peak learning rate deja un gap de suboptimalidad muy chico. |
| [14:31](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=871s) | **Escalado del LR en Hyperball** | Hyperball normaliza el update y lo reescala por la norma de Frobenius, lo que da un escalado intermedio de aproximadamente 1/√width. |
| [16:35](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=995s) | **Penalización de transferencia en Hyperball** | El penalty es algo mayor que en muP pero menor que en Adam, y cae en la banda de 0.02 a 0.08. |
| [17:06](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=1026s) | **Recetas para entrenar con batch size 512** | Con batch grande conviene escalar el weight decay en lugar del learning rate, y mantener los hiperparámetros originales cuesta una penalización estimable con la regla cuadrática del log. |
| [20:09](https://www.youtube.com/watch?v=hpkd9OYyrXU&t=1209s) | **Cierre y anuncios de tutoriales** | Se avisa que arrancan los tutoriales, que hay que completar la encuesta y que las preguntas bonus de la tarea se usarán allí para dar puntos extra. |
