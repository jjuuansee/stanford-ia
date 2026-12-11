# Lecture 7

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 7 de 17 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=jDzuGEcnRkA)

## Resumen

La clase presenta el aprendizaje contrastivo como método de preentrenamiento no supervisado: aprender representaciones donde ejemplos semánticamente similares quedan cerca y los distintos quedan lejos, usando solo datos sin etiquetar. Se revisan las funciones de pérdida (triplet loss y pérdida tipo softmax), SimCLR, MoCo, BYOL y CLIP, y se cierra mostrando su relación con los métodos de meta-learning vistos antes.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** aprendizaje contrastivo, preentrenamiento no supervisado, anchor, positive y negative, triplet loss y hinge loss con margen, colapso de representaciones, pérdida softmax multi-negativo, augmentations como domain knowledge, projection head, batch size y cota de Jensen, MoCo y BYOL, SimCLR vs. prototypical networks, CLIP

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jDzuGEcnRkA) | **Repaso de meta-learning y motivación no supervisada** | Se recuerda que los métodos de few-shot asumen muchas tareas de entrenamiento y se plantea preentrenar con un gran conjunto de datos sin etiquetar, junto con los objetivos de la clase. |
| [03:14](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=194s) | **Idea central: representaciones donde lo similar queda cerca** | Se define el aprendizaje contrastivo como aprender un mapeo a vectores donde ejemplos relacionados semánticamente tengan representaciones cercanas, y se lo conecta con Siamese y prototypical networks, que requieren labels. |
| [04:45](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=285s) | **Formas de crear pares similares sin etiquetas** | Se presentan tres fuentes de pares positivos: parches cercanos de una imagen (CPC), augmentations de una misma imagen (SimCLR) y frames cercanos en el tiempo en videos. |
| [06:21](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=381s) | **Colapso trivial y necesidad de contrastar** | Minimizar solo la distancia entre positivos admite la solución degenerada de mapear todo a un vector constante, por lo que hay que empujar también a los negativos. |
| [08:26](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=506s) | **Triplet loss, margen y hinge loss** | Se escribe la triplet loss con anchor, positivo y negativo, y se usa un hinge loss con margen para evitar que la pérdida sea no acotada, incluyendo preguntas sobre el origen de las tripletas. |
| [14:53](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=893s) | **Muestreo de tripletas y diferencias con Siamese networks** | Se explica cómo muestrear positivos y negativos con labels o augmentations, qué pasa con negativos parecidos al anchor, la elección de la métrica de distancia y por qué la triplet loss aprende un espacio métrico y no solo un clasificador. |
| [23:21](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=1401s) | **Hard negatives y pérdida con muchos negativos** | Se introduce la búsqueda de negativos difíciles (hard negative mining) y la pérdida de clasificación n-way tipo softmax, que generaliza la triplet loss a múltiples negativos y se relaciona con un enfoque adversarial. |
| [32:21](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=1941s) | **Algoritmo SimCLR paso a paso** | Se describe el procedimiento: muestrear un mini-batch, aplicar dos augmentations por imagen, codificar, usar otras imágenes del batch como negativos y usar una projection head antes de la pérdida. |
| [42:18](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=2538s) | **Resultados en ImageNet con pocas etiquetas** | Se muestran los resultados de SimCLR con 1% y 10% de las etiquetas de ImageNet, con mejoras grandes frente a entrenamiento supervisado y a otros métodos semi-supervisados y no supervisados, y el efecto del tamaño de la red. |
| [48:12](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=2892s) | **Efecto de epochs y batch size; cota de Jensen** | Se muestra que SimCLR necesita muchas epochs y batches grandes, y se explica con la desigualdad de Jensen que el muestreo de mini-batches optimiza una cota inferior del objetivo cuando la suma está dentro del logaritmo. |
| [56:53](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=3413s) | **Soluciones al batch grande: MoCo, BYOL y dudas** | Se presentan MoCo, que guarda representaciones de batches anteriores como memoria, y BYOL, que no usa negativos; también se responde una duda sobre imágenes con múltiples objetos. |
| [1:01:08](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=3668s) | **Augmentations aprendidas, video y CLIP** | Se muestra cómo aprender la función de augmentation de forma adversarial, cómo usar frames cercanos en video para robótica y cómo CLIP aplica contrastive learning entre imágenes y texto, con buena performance zero-shot. |
| [1:05:19](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=3919s) | **Balance de pros y contras, y preguntas abiertas** | Se resumen las ventajas (solo se necesita un encoder y se usan augmentations de dominio) y desventajas (negativos difíciles y batch grande), y se discute si sirve para preentrenar modelos generativos o hacer fine-tuning con la pérdida contrastiva. |
| [1:09:56](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=4196s) | **Relación con meta-learning y comparación con SimCLR** | Se muestra que, etiquetando augmentations como clases, SimCLR es casi equivalente a prototypical networks y R2-D2 entrenados sobre ese dataset, con diferencias menores en tareas y en comparación de pares, y se discuten los n y k de few-shot. |
| [1:17:13](https://www.youtube.com/watch?v=jDzuGEcnRkA&t=4633s) | **Cierre y avisos de la semana** | Se adelanta que el miércoles se verán métodos de unsupervised pre-training basados en reconstrucción y se recuerda que la propuesta de proyecto vence el miércoles y la tarea el lunes siguiente. |
