# Lecture 17: Frontiers and Open-Challenges

**CS330 — Deep Multi-task and Meta Learning (Otoño 2020)** · Clase 14 de 14 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=FdgZ738fgck)

## Resumen

La clase final de CS330 (Stanford, 2020) trata sobre los frentes de multi-task learning y meta-learning: cómo adaptarse rápido al distribution shift, usando equivariancias y datos no etiquetados, y por qué es difícil entrenar con tareas muy distintas. Cierra con desafíos abiertos, la técnica PCGrad para gradientes en conflicto y una reflexión sobre sistemas generalistas.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** distribution shift, meta-learning, MAML, equivariancia e invarianza, reparametrización de pesos (MSR), group shift, group DRO, adaptive risk minimization (ARM), datos no etiquetados en test, Meta-World, gradientes en conflicto, PCGrad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=FdgZ738fgck) | **Introducción y objetivos de la clase** | Se presentan los frentes de multi-task y meta-learning que se van a cubrir: distribution shift, tareas muy distintas y desafíos abiertos. |
| [01:40](https://www.youtube.com/watch?v=FdgZ738fgck&t=100s) | **Motivación: distribution shift en producción** | Se explica la brecha entre el paradigma de investigación (entrenar y evaluar una vez) y la realidad de un mundo que cambia, citando a Chip Huyen sobre concept drift. |
| [04:17](https://www.youtube.com/watch?v=FdgZ738fgck&t=257s) | **Equivariancias y límites de MAML** | Se propone descubrir estructura equivariante vía meta-learning y se muestra que el gradient update de MAML puede destruir las features equivariantes aprendidas. |
| [08:33](https://www.youtube.com/watch?v=FdgZ738fgck&t=513s) | **Reparametrización de pesos para capturar simetrías (MSR)** | Se descompone la matriz de pesos en una matriz de simetrías (U) y un vector de parámetros compartidos (v), actualizando solo v en el inner loop y ambos en el outer loop. |
| [20:21](https://www.youtube.com/watch?v=FdgZ738fgck&t=1221s) | **Experimentos de MSR y augmentación en meta-entrenamiento** | Con datos sintéticos de convoluciones 1D, MSR logra el desempeño de una CNN partiendo de una red fully connected, y luego se usa data augmentation en el conjunto de validación para aprender invarianzas. |
| [28:11](https://www.youtube.com/watch?v=FdgZ738fgck&t=1691s) | **Group shift y group DRO** | Se formaliza el group shift con una variable de grupo categórica y se contrasta con group DRO, que optimiza el peor grupo a costa del promedio. |
| [31:54](https://www.youtube.com/watch?v=FdgZ738fgck&t=1914s) | **Adaptive risk minimization con datos no etiquetados** | Se entrena un meta-learner para adaptarse a un grupo nuevo usando solo inputs sin etiquetar, mediante un loss aprendido, un enfoque tipo caja negra o estadísticas de batch norm. |
| [38:45](https://www.youtube.com/watch?v=FdgZ738fgck&t=2325s) | **Resultados de ARM en FEMNIST y CIFAR-C** | ARM mejora el accuracy promedio y sobre todo el worst-case accuracy en FEMNIST, y también mejora en corrupciones de imágenes no vistas durante el entrenamiento. |
| [45:39](https://www.youtube.com/watch?v=FdgZ738fgck&t=2739s) | **Meta-World: tareas muy distintas y benchmark** | Se discute que los benchmarks clásicos (Atari, OpenAI Gym) tienen tareas poco relacionadas, y se presenta Meta-World con 50 tareas de manipulación con espacio de estados y acciones unificado. |
| [50:27](https://www.youtube.com/watch?v=FdgZ738fgck&t=3027s) | **Diagnóstico: por qué fallan los métodos en Meta-World** | Los algoritmos de meta y multitarea fallan incluso en las tareas de entrenamiento, y entrenar modelos independientes da mejor resultado que compartir pesos, lo que sugiere un problema de optimización. |
| [54:07](https://www.youtube.com/watch?v=FdgZ738fgck&t=3247s) | **Gradientes en conflicto y curvatura** | Se plantea la hipótesis de que los gradientes de distintas tareas se contradicen y que la alta curvatura hace que el daño real sea mayor que el predicho por el gradiente de primer orden. |
| [1:00:26](https://www.youtube.com/watch?v=FdgZ738fgck&t=3626s) | **PCGrad: proyección de gradientes en conflicto** | Si dos gradientes tienen coseno negativo, se proyecta cada uno sobre el plano normal del otro, lo que mejora el entrenamiento multitarea y el tragic triad (conflicto, curvatura y diferencia de magnitudes) lo justifica teóricamente. |
| [1:02:33](https://www.youtube.com/watch?v=FdgZ738fgck&t=3753s) | **Desafíos abiertos: supuestos, OOD y multimodalidad** | Se listan problemas no resueltos: tareas fuera de distribución y long-tail, aprender priors entre modalidades distintas y entender cuándo conviene entrenar de forma independiente. |
| [1:07:14](https://www.youtube.com/watch?v=FdgZ738fgck&t=4034s) | **Benchmarks realistas y mejoras algorítmicas** | Se mencionan Meta-Dataset, Meta-World, VTAB y Taskonomy, y se plantea la necesidad de benchmarks más realistas, de teoría más sólida y de encadenar tareas en secuencia en RL. |
| [1:09:19](https://www.youtube.com/watch?v=FdgZ738fgck&t=4159s) | **Reflexión: de especialistas a sistemas generalistas** | Los hitos de la IA (TD-Gammon, Watson, Go, Atari) son sistemas muy especializados, y el curso aporta piezas hacia generalistas como multitarea, reutilización de experiencia y aprendizaje continuo. |
| [1:12:01](https://www.youtube.com/watch?v=FdgZ738fgck&t=4321s) | **Logística final y evaluaciones del curso** | Se recuerdan las fechas de los proyectos finales y del reporte, y se pide completar la evaluación del curso. |
| [1:13:04](https://www.youtube.com/watch?v=FdgZ738fgck&t=4384s) | **Teoría de PCGrad y preguntas finales** | A pedido de un alumno se repasa el análisis de PCGrad (dirección versus magnitud del gradiente, tragic triad) y se responde sobre la diferenciabilidad de la operación condicional. |
