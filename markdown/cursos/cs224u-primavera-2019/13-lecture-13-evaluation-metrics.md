# Lecture 13 – Evaluation Metrics

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 13 de 15 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=YygGzfkhtJc)

## Resumen

La clase cierra temas de optimización de modelos y luego se centra en cómo evaluar sistemas de NLP: por qué la inicialización aleatoria, el early stopping y las corridas múltiples afectan los resultados, y qué significan accuracy, precision, recall, F1 y sus variantes macro, weighted y micro. Al final, Atticus presenta la evaluación con generalización difícil y adversarial testing, con ejemplos en QA y NLI.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** hyper-parameter tuning, early stopping, curvas de aprendizaje, inicialización aleatoria, catastrophic failure, McNemar's test, matriz de confusión, accuracy, precision y recall, F1 y macro averaging, cross-entropy, adversarial testing, split word-disjoint

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=YygGzfkhtJc) | **Plan de la clase y próximas semanas** | Se presenta la agenda: cerrar métodos, revisar métricas con un notebook y dar paso a Atticus sobre generalización y adversarial testing. |
| [01:40](https://www.youtube.com/watch?v=YygGzfkhtJc&t=100s) | **Hyper-parameter tuning y recursos de grandes empresas** | Se discute si el tuning masivo queda solo en manos de empresas como Google y qué papel juega la intuición humana frente a la búsqueda de hiperparámetros. |
| [04:23](https://www.youtube.com/watch?v=YygGzfkhtJc&t=263s) | **Convergencia y early stopping en redes neuronales** | Se explica que las redes raramente convergen, que parar temprano actúa como regularización y que el desempeño en test depende de cuándo se detiene el entrenamiento. |
| [06:29](https://www.youtube.com/watch?v=YygGzfkhtJc&t=389s) | **Evaluación incremental en el dev set** | Se propone evaluar el modelo en el dev set durante el entrenamiento para decidir cuándo parar, sin tocar nunca el test set, y se comparan los soportes de PyTorch y TensorFlow. |
| [09:11](https://www.youtube.com/watch?v=YygGzfkhtJc&t=551s) | **Curvas de aprendizaje contra un solo número** | Se muestran curvas de F1 y error por iteración y el caso Mittens vs GloVe, para argumentar que reportar la trayectoria completa es más honesto que elegir el mejor punto. |
| [15:31](https://www.youtube.com/watch?v=YygGzfkhtJc&t=931s) | **Inicialización aleatoria, catastrophic failure y XOR** | Se muestra que la inicialización puede cambiar mucho los resultados, incluso con fallas catastróficas, y que una red chica resuelve XOR solo 8 de cada 10 veces. |
| [20:26](https://www.youtube.com/watch?v=YygGzfkhtJc&t=1226s) | **Recomendaciones: múltiples corridas y McNemar** | Se propone reportar varias corridas completas con intervalos de confianza o tests estadísticos, y se discute que McNemar's test, que usa una sola corrida, puede ser lo único posible si el entrenamiento es muy caro. |
| [23:05](https://www.youtube.com/watch?v=YygGzfkhtJc&t=1385s) | **Preguntas sobre suerte en la inicialización** | Se debate si es un problema que algunos investigadores tengan buena suerte con la inicialización y reporten solo esa corrida, y si esas inicializaciones pueden dar pistas para nuevos esquemas. |
| [26:19](https://www.youtube.com/watch?v=YygGzfkhtJc&t=1579s) | **Introducción a métricas de clasificación** | Se plantea que cada métrica codifica valores distintos con sesgos y debilidades propias, por lo que la elección debe justificarse, y que conviene usar la guía de scikit-learn. |
| [29:58](https://www.youtube.com/watch?v=YygGzfkhtJc&t=1798s) | **Matriz de confusión y el problema del umbral** | Se explica cómo se construye la matriz de confusión a partir de probabilidades y que un umbral mal elegido puede ocultar que el clasificador discrimina bien. |
| [32:37](https://www.youtube.com/watch?v=YygGzfkhtJc&t=1957s) | **Accuracy: límites y relación con cross-entropy** | Se define accuracy, se muestra que favorece a las clases grandes con un clasificador que siempre predice neutral y se vincula con la cross-entropy y el KL divergence. |
| [37:27](https://www.youtube.com/watch?v=YygGzfkhtJc&t=2247s) | **Precision y recall: definiciones y tradeoff** | Se definen precision (conservadora) y recall (permisiva) por clase, con sus casos límite, por ejemplo precision perfecta por abstenerse casi siempre. |
| [40:03](https://www.youtube.com/watch?v=YygGzfkhtJc&t=2403s) | **Recall y el trade-off con precision** | Se muestra que recall puede llegar a 1 si siempre se predice la clase, y que cada métrica compensa los defectos de la otra. |
| [42:10](https://www.youtube.com/watch?v=YygGzfkhtJc&t=2530s) | **F-scores, beta y caso de toxicidad** | Se presenta la media armónica de precision y recall con el parámetro beta, y se ilustra con un sistema de moderación de toxicidad cuándo conviene favorecer una u otra. |
| [47:01](https://www.youtube.com/watch?v=YygGzfkhtJc&t=2821s) | **F1 por clase, dice y promedios macro, weighted y micro** | Se señala que F1 ignora parte de la matriz, se vincula con el coeficiente dice y se comparan macro (cada clase pesa igual), weighted y micro, este último equivalente a accuracy. |
| [50:09](https://www.youtube.com/watch?v=YygGzfkhtJc&t=3009s) | **Macro vs weighted F1 y el Test de Turing** | Se justifica usar macro F1 porque importan las clases chicas, y se cierra la discusión con una anécdota sobre el Test de Turing y las métricas basadas en accuracy. |
| [52:44](https://www.youtube.com/watch?v=YygGzfkhtJc&t=3164s) | **Atticus: generalización y el split word-disjoint** | Atticus presenta el marco de train/test estándar y cómo en bake-off 3 se usó un split word-disjoint para exigir generalización a vocabulario no visto. |
| [54:52](https://www.youtube.com/watch?v=YygGzfkhtJc&t=3292s) | **Adversarial testing en QA: SQuAD y Jia et al.** | Se muestra cómo agregar oraciones engañosas a los pasajes de SQuAD baja el F1 de 75% a 36%, y que parchear con un tipo de perturbación no generaliza a otras. |
| [1:01:12](https://www.youtube.com/watch?v=YygGzfkhtJc&t=3672s) | **Adversarial testing en NLI: léxico y composición** | Se describen experimentos que reemplazan palabras o cambian sujeto y objeto en premisas de SNLI, y cómo los modelos confunden relaciones de entailment en esos casos. |
| [1:06:30](https://www.youtube.com/watch?v=YygGzfkhtJc&t=3990s) | **Qué aprenden realmente los modelos de NLI** | Se concluye que los modelos aprenden un subconjunto de semántica léxica y composicional ajustado al test de SNLI, y que los benchmarks adversariales ofrecen margen para proyectos nuevos. |
| [1:07:38](https://www.youtube.com/watch?v=YygGzfkhtJc&t=4058s) | **Dataset artificial de NLI y modelo CompTreeNN** | Atticus muestra su dataset sintético con cuantificadores y negación, y su modelo CompTreeNN, que obtienen accuracy alta en el split estándar pero resultan demasiado fáciles. |
| [1:10:48](https://www.youtube.com/watch?v=YygGzfkhtJc&t=4248s) | **Split desafiante y conclusiones sobre evaluación** | Se define un split justo según un baseline de lógica natural, donde las redes neuronales fallan fuerte, y se concluye que hay que pensar qué mide realmente cada experimento. |
