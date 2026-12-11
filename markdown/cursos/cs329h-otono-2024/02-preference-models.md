# Preference Models

**CS329H — Machine Learning from Human Preferences (Otoño 2024)** · Clase 2 de 8 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=-bych9RfQvw)

## Resumen

Clase de Stanford CS329H sobre modelos de elección discretos (choice models) como base técnica para aprender de preferencias humanas. Se presenta el supuesto de una utilidad latente, su conexión con logistic/probit regression, multi-class, ordered logit y Plackett-Luce, y se discuten supuestos como la racionalidad y la diferencia entre preferencias reveladas y declaradas.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Choice models, Utilidad latente, Invarianza a transformaciones monótonas, Logistic regression, Probit, Ruido extreme value, Multi-class logit, Ordered logit, Plackett-Luce, Transitividad / racionalidad, Preferencias reveladas vs declaradas, Overfitting

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=-bych9RfQvw) | **Objetivo de la clase y qué son los choice models** | Se presenta el objetivo de predecir elecciones de individuos o grupos a partir de datos observados y la importancia de revisar los supuestos. |
| [02:10](https://www.youtube.com/watch?v=-bych9RfQvw&t=130s) | **Aplicaciones: autos, rutas, actividades y lenguaje** | Ejemplos de uso en marketing, transporte, planificación logística, energía, secuencias de actividades y preferencias sobre documentos o texto. |
| [06:59](https://www.youtube.com/watch?v=-bych9RfQvw&t=419s) | **Historia de los modelos de elección** | Recorrido desde Thurstone y Luce hasta McFadden y sus aplicaciones en economía, marketing y planificación del BART. |
| [09:43](https://www.youtube.com/watch?v=-bych9RfQvw&t=583s) | **Setup general y featurización en ML** | Se explica cómo se combinan elecciones observadas con features, y cómo en ML moderno la featurización puede ser implícita (texto crudo). |
| [12:25](https://www.youtube.com/watch?v=-bych9RfQvw&t=745s) | **Utilidad latente y formalización del modelo** | Se define la utilidad no observable, las observaciones binarias Y, las features Z y la función H (por ejemplo lineal) que mapea a utilidad. |
| [17:13](https://www.youtube.com/watch?v=-bych9RfQvw&t=1033s) | **Preguntas: features, no-elección y estimación** | Discusión sobre qué incluye Z, cómo manejar la opción de abstenerse y qué significa ajustar beta. |
| [23:09](https://www.youtube.com/watch?v=-bych9RfQvw&t=1389s) | **Invarianza de escala y comparabilidad entre contextos** | La utilidad solo se identifica hasta shifts y transformaciones monótonas, lo que impide comparar modelos entre contextos sin normalización. |
| [27:26](https://www.youtube.com/watch?v=-bych9RfQvw&t=1646s) | **Caso binario: logistic y probit regression** | Con ruido logístico el modelo binario es logistic regression, y con ruido normal se obtiene probit; se discuten múltiples individuos. |
| [33:19](https://www.youtube.com/watch?v=-bych9RfQvw&t=1999s) | **Reducción de dos opciones a una sola utilidad** | Se aclara que con dos alternativas solo importa la diferencia de utilidades, por lo que se colapsa a un único modelo binario. |
| [38:05](https://www.youtube.com/watch?v=-bych9RfQvw&t=2285s) | **Ruido extreme value IID y diferencia de features** | Se deriva la probabilidad de elección con ruido IID extreme value, y se discute si el supuesto IID es realista y cómo ajustar con logistic regression. |
| [48:00](https://www.youtube.com/watch?v=-bych9RfQvw&t=2880s) | **Evaluación del ajuste y extensiones del modelo** | Se habla de train-test splits, cambiar featurización, noise model o clase de función, ruido correlacionado y multi-class logit. |
| [53:20](https://www.youtube.com/watch?v=-bych9RfQvw&t=3200s) | **Resumen de ajuste, overfitting e individuos** | Se resume que cualquier clase de modelo sirve con fitting estándar, con tradeoffs de bias-variance, y se comenta el pooling entre individuos. |
| [57:10](https://www.youtube.com/watch?v=-bych9RfQvw&t=3430s) | **Ordered logit y Plackett-Luce para rankings** | Se presentan preferencias tipo Likert con umbrales y el modelo Plackett-Luce para ordenar J ítems como probabilidades secuenciales. |
| [1:02:58](https://www.youtube.com/watch?v=-bych9RfQvw&t=3778s) | **Racionalidad, transitividad y preferencias circulares** | Se discute que estos modelos suponen preferencias transitivas y qué hacer cuando los datos las violan. |
| [1:07:40](https://www.youtube.com/watch?v=-bych9RfQvw&t=4060s) | **Preferencias reveladas vs declaradas** | Se contrastan elecciones reales con hipotéticas, sus sesgos, problemas de cobertura y cómo interactúan con la elección del modelo. |
