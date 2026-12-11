# Adversarial Testing

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 50 de 63 · 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=BilI8LkiAsU)

## Resumen

Christopher Potts presenta la evaluación adversarial en NLP como una forma de estimar mejor cómo se comportará un sistema en el mundo real, más allá de un test set del mismo origen que el entrenamiento. Repasa antecedentes como el Turing test y los Winograd schemas, discute cómo distinguir una debilidad del dataset de una debilidad del modelo, y muestra ejemplos en SQuAD y NLI (SNLI y MultiNLI) con técnicas como inoculation by fine-tuning.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** evaluación adversarial, test set de desafío, evaluación estándar con test set held out, Turing test, Winograd schemas, dataset weakness vs. model weakness, inoculation by fine-tuning, annotation artifacts, Jia y Liang (SQuAD con frases engañosas), SQuAD 2.0 y superhuman performance, SNLI y MultiNLI, Breaking NLI y stress tests de Naik et al., RoBERTa fine-tuned en MultiNLI

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=BilI8LkiAsU) | **Introducción a la evaluación adversarial en NLP** | Se presenta la serie sobre métodos de análisis y se plantea el objetivo de usar pocos ejemplos bien diseñados para aprender sobre el sistema. |
| [01:07](https://www.youtube.com/watch?v=BilI8LkiAsU&t=67s) | **Brecha entre evaluación estándar y mundo real** | Se explica por qué el test set held out sobreestima la capacidad de generalización, ya que el mundo real no proviene de un único proceso homogéneo. |
| [02:12](https://www.youtube.com/watch?v=BilI8LkiAsU&t=132s) | **Definición de evaluación adversarial con test set nuevo** | Se describe el paso extra de crear un test set de desafío que se sospecha difícil para el sistema y para su dataset de entrenamiento, y se evalúa sobre él con accuracy. |
| [02:44](https://www.youtube.com/watch?v=BilI8LkiAsU&t=164s) | **Antecedentes: Turing test, Winograd y Levesque** | Se traza el origen del enfoque desde el Turing test y Winograd hasta los Winograd schemas y la propuesta de Levesque, con ejemplos como el trofeo y la valija o el consejo y los manifestantes. |
| [05:50](https://www.youtube.com/watch?v=BilI8LkiAsU&t=350s) | **Consideraciones prácticas y limitaciones de las métricas** | Se aconseja no ser demasiado adversarial, pensar en qué fenómenos se quieren probar y reconocer que las métricas basadas en accuracy o F1 limitan la evaluación. |
| [07:25](https://www.youtube.com/watch?v=BilI8LkiAsU&t=445s) | **Debilidad del dataset vs. debilidad del modelo** | Se analiza cómo interpretar un fallo en el test adversarial, distinguiendo si se debe a un vacío del dataset de entrenamiento o a una limitación inherente de la familia de modelos, y por qué algunas tareas tienen learning targets indeterminados. |
| [09:58](https://www.youtube.com/watch?v=BilI8LkiAsU&t=598s) | **Inoculation by fine-tuning y sus tres resultados posibles** | Se explica el método de Liu et al. de hacer fine-tuning con pocos ejemplos del desafío y reevaluar, interpretando si el resultado indica dataset weakness, model weakness o degradación por artefactos de anotación. |
| [12:39](https://www.youtube.com/watch?v=BilI8LkiAsU&t=759s) | **SQuAD: frases engañosas de Jia y Liang** | Se muestra cómo agregar oraciones engañosas al principio o al final de los pasajes hace caer fuertemente a los sistemas de SQuAD, mientras que los humanos las ignoran. |
| [15:18](https://www.youtube.com/watch?v=BilI8LkiAsU&t=918s) | **Rankings caóticos en tests adversariales vs. correlación en tests estándar** | Se compara el ranking de sistemas en SQuAD original y adversarial, que se reordena de forma caótica, con el caso de datasets de imágenes donde los nuevos test sets por el mismo protocolo mantienen una correlación fuerte. |
| [16:20](https://www.youtube.com/watch?v=BilI8LkiAsU&t=980s) | **NLI: Breaking NLI, RoBERTa y tests de Naik et al.** | Se muestra que los sistemas con alto rendimiento en SNLI y MultiNLI fallan ante modificaciones simples de hipótesis, que RoBERTa resuelve mejor, y que la batería de Naik et al. con antónimos, solapamiento de palabras, negación y razonamiento numérico deja resultados muy bajos. |
| [18:57](https://www.youtube.com/watch?v=BilI8LkiAsU&t=1137s) | **Inoculación en MultiNLI: lecciones sobre dataset y modelo** | Se revisan los resultados de inoculation sobre la batería de MultiNLI: en word overlap y negación el fallo era del dataset, en spelling errors y length mismatch es un límite del modelo, y en razonamiento numérico aparece degradación caótica. |
