# Loss Landscapes: Basins, River Valleys & Saddle Points

**CS312 — Deep Learning Alchemy** · Clase 7 de 12 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=yYdwC786e1A)

## Resumen

Primera clase de la unidad 3 sobre loss landscapes, donde se presentan tres modelos mentales para razonar sobre la geometría de la pérdida: basins (weight averaging y mode connectivity), River Valley (oscilación, learning rate schedules y Polyak averaging) y puntos críticos (saddle points y mínimos locales). Se apoya en el Hessian y en resultados empíricos y teóricos para explicar por qué el entrenamiento funciona en la práctica.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** loss landscape, basins y mode connectivity, model soups, weight averaging vs ensembling, permutation symmetry, Hessian y eigenvalues, Gauss-Newton, River Valley, WSD learning rate schedule, Polyak averaging / EMA, saddle points, Wigner semicircle law

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=yYdwC786e1A) | **Intro a la unidad y límites del modelo 1D** | Se presenta la unidad 3 y se explica por qué el cartoon unidimensional de gradient descent no responde preguntas sobre convexidad, mínimos locales ni sharpness. |
| [02:09](https://www.youtube.com/watch?v=yYdwC786e1A&t=129s) | **Complejidad real del loss landscape** | El landscape real depende del modelo (por ejemplo residual connections) y no tiene propiedades garantizadas, por lo que se necesitan mental models para razonar sobre él. |
| [04:15](https://www.youtube.com/watch?v=yYdwC786e1A&t=255s) | **Adelanto de los tres modelos mentales** | Se describen brevemente basins, River Valley y puntos críticos como los tres modelos que se cubrirán en la clase. |
| [07:19](https://www.youtube.com/watch?v=yYdwC786e1A&t=439s) | **Basins: averaging falla en pre-training** | Al promediar los pesos de dos modelos entrenados con distinta seed en el setting de pre-training, la loss en el punto medio es pésima, lo que indica que no comparten basin. |
| [08:56](https://www.youtube.com/watch?v=yYdwC786e1A&t=536s) | **Model soups y fine-tuning** | En fine-tuning de CLIP sobre ImageNet, uniform y greedy soups superan a los modelos individuales y se comparan con ensembling en distribución y fuera de distribución. |
| [13:39](https://www.youtube.com/watch?v=yYdwC786e1A&t=819s) | **Preguntas sobre soups y ensembling** | Se discute cuándo funciona el weight averaging, el rol de k y por qué el ensembling casi siempre mejora sin implicar un basin compartido. |
| [15:43](https://www.youtube.com/watch?v=yYdwC786e1A&t=943s) | **Geometría del basin y distancia entre modelos** | Los fine-tunes terminan en un basin con forma de tubo y la ganancia de promediar crece cuando los modelos están más separados, por ejemplo al variar hyperparameters. |
| [18:17](https://www.youtube.com/watch?v=yYdwC786e1A&t=1097s) | **Aritmética en weight space de fine-tuning** | El espacio de pesos del fine-tuning es muy lineal: se pueden negar, sumar y componer task vectors, por ejemplo para revertir comportamiento inseguro. |
| [19:51](https://www.youtube.com/watch?v=yYdwC786e1A&t=1191s) | **Permutation symmetry y shared training** | Se evalúa si la falla del averaging en pre-training se debe a simetrías de permutación (Git Re-Basin) y se muestra que compartir el inicio del entrenamiento permite promediar después. |
| [26:14](https://www.youtube.com/watch?v=yYdwC786e1A&t=1574s) | **Tutorial del Hessian y Newton** | Se explican eigenvalues del Hessian como curvatura, los casos definite/indefinite, preconditioning y el método de Newton con el noisy quadratic model. |
| [30:53](https://www.youtube.com/watch?v=yYdwC786e1A&t=1853s) | **Gauss-Newton y espectros empíricos** | Se contrasta el Hessian con Gauss-Newton, se muestran sus espectros en transformers y el potencial de segundo orden en cantidad de pasos frente a su costo. |
| [38:15](https://www.youtube.com/watch?v=yYdwC786e1A&t=2295s) | **River Valley, Polyak y steady state risk** | Se conecta el Hessian con el River Valley y se presentan dos formas de eliminar el steady state risk: decaer el learning rate o promediar pesos (Polyak averaging). |
| [40:18](https://www.youtube.com/watch?v=yYdwC786e1A&t=2418s) | **Evidencia empírica: oscilación y WSD** | Los gradientes sucesivos quedan casi opuestos y el WSD esconde progreso hasta el cooldown; también se discuten cyclic schedules y rewarming. |
| [45:30](https://www.youtube.com/watch?v=yYdwC786e1A&t=2730s) | **Polyak averaging, EMA y robust fine-tuning** | Se compara el EMA con el weight averaging hacia la inicialización, mostrando que los modelos de basin y River Valley son complementarios y no equivalentes. |
| [48:05](https://www.youtube.com/watch?v=yYdwC786e1A&t=2885s) | **Caso práctico: horizontes de tokens** | Se discuten formas de estimar performance a distintos token horizons con una sola corrida: cooldowns cortos (MiniCPM), schedules sin horizonte y averaging. |
| [51:45](https://www.youtube.com/watch?v=yYdwC786e1A&t=3105s) | **Preguntas sobre hidden progress** | Se aclara qué es el progreso oculto durante el high learning rate y cómo extender intuiciones 2D a dimensiones altas. |
| [54:23](https://www.youtube.com/watch?v=yYdwC786e1A&t=3263s) | **Puntos críticos: saddles y mínimos locales** | Se plantea el miedo histórico a saddle points y mínimos locales y los argumentos folklóricos de por qué hoy casi no preocupan. |
| [56:58](https://www.youtube.com/watch?v=yYdwC786e1A&t=3418s) | **Bray y Dean, random matrix theory** | Con el semicircle law de Wigner se relaciona el error con la fracción de eigenvalues negativos y se muestra que en alta dimensión predominan los saddles sobre los mínimos. |
| [1:03:40](https://www.youtube.com/watch?v=yYdwC786e1A&t=3820s) | **Evidencia empírica y ausencia de mínimos locales** | Se verifica la relación entre error e índice en modelos reales y se citan problemas no convexos sin mínimos locales espurios, como matrix completion. |
| [1:05:17](https://www.youtube.com/watch?v=yYdwC786e1A&t=3917s) | **Escapar saddles y convergencia de gradient descent** | Gradient descent casi seguro converge a mínimos locales y no queda atrapado en saddles, aunque pueda ralentizarse al pasar de saddle en saddle. |
| [1:08:24](https://www.youtube.com/watch?v=yYdwC786e1A&t=4104s) | **Preguntas sobre dónde se estanca el training** | Se discute dónde se estanca el entrenamiento si no hay problemas con saddles, y el rol del ruido de SGD. |
| [1:10:28](https://www.youtube.com/watch?v=yYdwC786e1A&t=4228s) | **Resumen y adelanto de sharpness** | Se resumen los tres modelos mentales, se aclara el mapeo con entrenamiento real y se retoma la comparación EMA vs weight averaging con la inicialización. |
