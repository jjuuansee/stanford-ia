# Analysis Methods for NLU, Part 3: Feature Attribution

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 35 de 50 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=p0dzR6iaFmc)

## Resumen

La clase presenta feature attribution para entender qué partes de la entrada o de los estados internos de un modelo influyen en su predicción, con foco en Integrated Gradients (Sundararajan et al., 2017). Explica los axiomas de sensitivity e implementation invariance, por qué gradients by inputs falla el primero y cómo IG lo resuelve. Cierra con un ejemplo práctico de análisis de sentimiento con RoBERTA en captum y con una evaluación de alcances y límites del método.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Feature attribution, Integrated Gradients, Gradients by inputs, Axioma de sensitivity, Implementation invariance, Baseline (vector cero), Interpolación entre baseline y ejemplo, Atribución con respecto a etiqueta predicha vs. verdadera, Counterfactuals, Captum, Atribución causal, BERT / RoBERTa

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=p0dzR6iaFmc) | **Introducción y recursos para feature attribution** | Se presenta el alcance de la clase, centrada en Integrated Gradients, y se recomiendan captum.ai y el notebook del curso para profundizar. |
| [01:07](https://www.youtube.com/watch?v=p0dzR6iaFmc&t=67s) | **Axiomas de atribución: sensitivity e implementation invariance** | Se explican los axiomas de sensitivity, con un ejemplo de dos entradas que cambian la predicción, y de implementation invariance, que exige atribuciones iguales para modelos behaviorísticamente idénticos. |
| [02:39](https://www.youtube.com/watch?v=p0dzR6iaFmc&t=159s) | **Gradients by inputs como método base** | Se define el método como el gradiente respecto de un feature multiplicado por su valor, y se muestra que se generaliza a cualquier neurona o estado del modelo. |
| [03:42](https://www.youtube.com/watch?v=p0dzR6iaFmc&t=222s) | **Etiquetas predichas vs. verdaderas en la atribución** | Se muestra con un clasificador sintético mal entrenado que atribuir respecto de la etiqueta predicha o la verdadera da resultados muy distintos, y que la elección depende del objetivo del análisis. |
| [05:15](https://www.youtube.com/watch?v=p0dzR6iaFmc&t=315s) | **Fallo de gradients by inputs ante sensitivity** | Se presenta el contraejemplo de Sundararajan et al., 1 - ReLU(1 - x), donde gradients by inputs da atribución cero aunque la salida cambia. |
| [06:49](https://www.youtube.com/watch?v=p0dzR6iaFmc&t=409s) | **Integrated Gradients: baseline, interpolación e integración** | Se describe la intuición contrafáctica de IG y su cálculo paso a paso: interpolar entre baseline y ejemplo, calcular gradientes, promediarlos como aproximación de la integral y escalar. |
| [08:53](https://www.youtube.com/watch?v=p0dzR6iaFmc&t=533s) | **IG resuelve el contraejemplo de sensitivity** | Se muestra que, en el mismo modelo, IG da una atribución cercana a 1 y que el método cumple sensitivity de forma demostrable. |
| [09:24](https://www.youtube.com/watch?v=p0dzR6iaFmc&t=564s) | **IG aplicado a modelos tipo BERT** | Se explica que IG permite atribuir respecto de cualquier neurona o estado de un modelo tipo BERT, con garantías causales sobre el comportamiento entrada-salida. |
| [10:26](https://www.youtube.com/watch?v=p0dzR6iaFmc&t=626s) | **Ejemplo práctico con RoBERTa en captum** | Se recorre el código para cargar un clasificador de sentimiento en Hugging Face, definir las funciones de predicción y forward, y calcular las atribuciones con layer integrated gradients. |
| [12:02](https://www.youtube.com/watch?v=p0dzR6iaFmc&t=722s) | **Lectura de visualizaciones y colores de atribución** | Se interpretan las visualizaciones HTML de captum, con el código de colores por evidencia a favor o en contra de la etiqueta verdadera, y se analizan ejemplos correctos y errores del modelo. |
| [13:37](https://www.youtube.com/watch?v=p0dzR6iaFmc&t=817s) | **Conclusiones: alcances y límites de la atribución** | Se resume que la atribución da escalares de importancia útiles pero no un camino directo para mejorar el modelo, y que IG ofrece garantías causales a cambio de ser un método heurístico. |
