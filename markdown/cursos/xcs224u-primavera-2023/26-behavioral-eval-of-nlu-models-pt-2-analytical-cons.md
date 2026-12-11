# Behavioral Eval of NLU Models, Pt 2: Analytical Considerations

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 26 de 50 · 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=sZPxZm8HfaE)

## Resumen

Esta segunda parte de la serie sobre métodos conductuales para NLU analiza qué puede y qué no puede decir el testeo conductual sobre un sistema, y cómo distinguir si una falla viene del modelo o del dataset. Presenta el método de inoculation by fine-tuning de Liu et al. (2019) y un caso de estudio con negación y el dataset MoNLI, donde BERT parecía fallar pero en realidad el problema estaba en los datos. Cierra con una reflexión sobre la importancia de plantear tareas justas a los modelos.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** testeo conductual (behavioral testing), testeo adversarial, límites de la inducción científica, data set weakness vs. model weakness, inoculation by fine-tuning, annotation artifacts, evaluación justa de modelos, especificación del learning target, negación y propiedad de entailment reversing, MoNLI (monotonicity NLI), BERT en NLI, relational match to sample

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=sZPxZm8HfaE) | **Preguntas clave sobre el testeo conductual** | Se introduce la pregunta de qué puede y qué no puede revelar el testeo conductual sobre un sistema, aclarando que no siempre hace falta ser adversarial. |
| [00:38](https://www.youtube.com/watch?v=sZPxZm8HfaE&t=38s) | **De la exploración al testeo adversarial** | Se presenta una escala de preguntas que va de lo exploratorio (numerales, negación, cambios de género textual) hasta lo muy adversarial (inputs aleatorios con caracteres Unicode que provocan salidas problemáticas). |
| [02:45](https://www.youtube.com/watch?v=sZPxZm8HfaE&t=165s) | **Límites del testeo conductual y la inducción** | Se explica que ningún testeo garantiza el comportamiento del sistema, usando el ejemplo de los modelos de par e impar que parecen correctos hasta que se mira por dentro y se ve un lookup. |
| [06:26](https://www.youtube.com/watch?v=sZPxZm8HfaE&t=386s) | **Métricas y salirse de las tareas tradicionales** | Se señala que la literatura de challenge tests suele mantener las métricas de la tarea original, y que el adversarial testing podría romper esos marcos para exponer nuevas limitaciones. |
| [07:00](https://www.youtube.com/watch?v=sZPxZm8HfaE&t=420s) | **Falla del modelo o falla del dataset** | Se plantea el problema central de distinguir si un fallo en un challenge set se debe a una debilidad del dataset o a una limitación de la familia de modelos, citando a Liu et al. (2019). |
| [08:34](https://www.youtube.com/watch?v=sZPxZm8HfaE&t=514s) | **Evaluación justa y especificación del problema** | Se advierte que muchas fallas se deben a tareas mal especificadas, con ejemplos como la secuencia 3, 5, 7 y la tabla de verdad de Boolean logic, donde hay más de una hipótesis razonable. |
| [11:39](https://www.youtube.com/watch?v=sZPxZm8HfaE&t=699s) | **Inoculation by fine-tuning: el método** | Se describe el procedimiento de entrenar con datos originales, testear en el challenge set, hacer fine-tuning con pocos ejemplos del challenge y volver a testear en ambos sets. |
| [13:42](https://www.youtube.com/watch?v=sZPxZm8HfaE&t=822s) | **Patrones de resultados: dataset, modelo o artefactos** | Se interpretan tres resultados posibles: si sube el rendimiento en el challenge indica debilidad del dataset, si no sube indica debilidad del modelo, y si baja el rendimiento original indica annotation artifacts. |
| [15:46](https://www.youtube.com/watch?v=sZPxZm8HfaE&t=946s) | **Negación como learning target y dataset MoNLI** | Se presenta la propiedad de entailment reversing de la negación y la construcción de MoNLI (positivo y negativo) a partir de SNLI y WordNet, con held-out de palabras para una tarea difícil. |
| [18:27](https://www.youtube.com/watch?v=sZPxZm8HfaE&t=1107s) | **Resultados de BERT y la conclusión sobre el dataset** | BERT entrenado en SNLI tiene casi 0 de accuracy en la parte negativa de MoNLI, pero al hacer fine-tuning con pocos ejemplos negativos el rendimiento sube sin perder en SNLI, lo que indica una debilidad del dataset y no del modelo. |
| [20:03](https://www.youtube.com/watch?v=sZPxZm8HfaE&t=1203s) | **Cognición biológica y tareas aparentemente injustas** | Se muestra que humanos y animales como los cuervos resuelven tareas de igualdad relacional sin entrenamiento suficiente, lo que plantea cómo lograr que los modelos resuelvan tareas que no están del todo respaldadas por los datos. |
