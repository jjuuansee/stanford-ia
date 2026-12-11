# Evaluating Model Interpretations/Explanations

**XAI-WS — Machine Learning Explainability Workshop** · Clase 4 de 5 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=htjpbbvHJQo)

## Resumen

La clase explica cómo evaluar las explicaciones de modelos en dos planos: si son correctas o fieles al modelo (faithfulness, estabilidad, fairness) y si las personas pueden interpretarlas y usarlas. Repasa métricas cuantitativas, estudios con usuarios y expertos (incluido uno con médicos), hallazgos empíricos que cuestionan varios métodos post hoc y resultados teóricos recientes.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** correctness vs. interpretabilidad, faithfulness de explicaciones, ground truth del modelo, feature agreement y rank agreement, modelo sustituto (surrogate) en LIME, deletion e insertion de features, estabilidad ante perturbaciones, fairness entre subgrupos, forward simulation, sanity checks de Adebayo et al., ataque scaffolding y OOD, no free lunch para explicaciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=htjpbbvHJQo) | **Marco: correctness, interpretabilidad y tipos de evaluación** | Se distinguen los dos ejes de evaluación y tres niveles de evaluación de interpretabilidad: functionally grounded, human grounded y application grounded. |
| [04:57](https://www.youtube.com/watch?v=htjpbbvHJQo&t=297s) | **Modelos inherentemente interpretables: rules, decision sets y attention** | Se discute si hace falta verificar la correctitud de modelos interpretables por diseño y se compara rule lists con decision sets en un estudio con usuarios, además de los problemas de attention weights y prototipos. |
| [15:03](https://www.youtube.com/watch?v=htjpbbvHJQo&t=903s) | **Faithfulness de explicaciones con ground truth del modelo** | Se presentan métricas de acuerdo (feature, rank, sign y correlación de rangos) cuando se conoce la importancia real de features del modelo, aclarando que el ground truth es del modelo y no de los datos. |
| [21:28](https://www.youtube.com/watch?v=htjpbbvHJQo&t=1288s) | **Faithfulness sin ground truth: sustitutos y remoción de features** | Cuando no hay ground truth, se mide la fidelidad del modelo sustituto o se eliminan o insertan features importantes, con la discusión sobre qué es un background distribution. |
| [26:45](https://www.youtube.com/watch?v=htjpbbvHJQo&t=1605s) | **Estabilidad y fairness de las explicaciones** | Se define la estabilidad como el máximo cambio de la explicación frente a pequeñas perturbaciones de la entrada, y la fairness como la comparación de la calidad de las explicaciones entre grupos mayoritarios y minoritarios, con ejemplos de por qué LIME puede fallar en subgrupos. |
| [31:37](https://www.youtube.com/watch?v=htjpbbvHJQo&t=1897s) | **Simulación humana y colaboración humano-IA con explicaciones** | Se describen estudios de forward simulation y de decisiones en conjunto con personas, como la detección de reseñas falsas, y un estudio con residentes de medicina prediciendo cáncer de mama con y sin explicaciones. |
| [39:03](https://www.youtube.com/watch?v=htjpbbvHJQo&t=2343s) | **Desafíos de evaluación, desacuerdos y herramientas open source** | Se analiza la sensibilidad de las explicaciones a hiperparámetros y a la diversidad de métodos, y se presentan librerías como InterpretML, Captum, ERASER y OpenXAI para evaluación cuantitativa. |
| [45:48](https://www.youtube.com/watch?v=htjpbbvHJQo&t=2748s) | **Sanity checks y estabilidad de LIME según perturbaciones** | Se muestran los sanity checks de randomización de pesos y etiquetas, donde algunos métodos no cambian al cambiar el modelo, y cómo el número de perturbaciones de LIME afecta la convergencia de la explicación. |
| [51:38](https://www.youtube.com/watch?v=htjpbbvHJQo&t=3098s) | **Ataques adversarios y sensibilidad a hiperparámetros** | Se explica cómo manipular imágenes para cambiar explicaciones y el ataque scaffolding que oculta un clasificador sesgado usando perturbaciones fuera de distribución, junto con la sensibilidad a semillas y otros hiperparámetros. |
| [59:05](https://www.youtube.com/watch?v=htjpbbvHJQo&t=3545s) | **Explicaciones engañosas y confianza excesiva de usuarios** | Un experimento con estudiantes de derecho sobre un clasificador de fianza muestra que las explicaciones engañosas generan confianza, y se citan estudios sobre sobreconfianza de científicos de datos en herramientas con visualizaciones. |
| [1:03:51](https://www.youtube.com/watch?v=htjpbbvHJQo&t=3831s) | **Utilidad para debugging y desacuerdo en la práctica** | Se revisan estudios donde las personas no logran usar coeficientes o saliency maps para diagnosticar errores, y entrevistas con científicos de datos que reportan desacuerdos entre métodos y cómo los resuelven según teoría o intuición. |
| [1:11:20](https://www.youtube.com/watch?v=htjpbbvHJQo&t=4280s) | **Resumen de hallazgos empíricos sobre explicaciones** | Se resume que varios métodos no reflejan fielmente al modelo, pueden manipularse con cambios pequeños y su utilidad práctica sigue siendo incierta. |
| [1:12:53](https://www.youtube.com/watch?v=htjpbbvHJQo&t=4373s) | **Resultados teóricos: optimalidad, convergencia y no free lunch** | Se presentan garantías de optimalidad para modelos interpretables, el análisis de LIME tabular con modelos lineales, la convergencia entre LIME y SmoothGrad, la unificación de métodos de feature attribution y el teorema no free lunch para explicaciones. |
