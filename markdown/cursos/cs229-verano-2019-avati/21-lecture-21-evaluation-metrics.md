# Lecture 21 - Evaluation Metrics

**CS229 — Machine Learning (Verano 2019 (Avati))** · Clase 21 de 23 · 1 h 46 min · [Ver en YouTube](https://www.youtube.com/watch?v=Lb1-iNIOLBw)

## Resumen

La clase de CS229 (Stanford, verano 2019) explica las métricas de evaluación para clasificadores binarios, desde la matriz de confusión y el umbral hasta ROC, precision-recall, log-loss y calibración. También cubre cómo elegir métricas según la aplicación y cómo tratar problemas con desbalance de clases.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Métricas de evaluación vs. función de pérdida, Matriz de confusión (TP, TN, FP, FN), Umbral de clasificación sobre scores, Precision (PPV) y recall (sensibilidad), Especificidad y F1 / G-score, Curva ROC y AUROC, Curva precision-recall y AUPRC, Prevalencia y class imbalance, Log-loss como proper scoring rule, Calibración y Brier score, Log-likelihood para sobreajuste en modelos no supervisados, Elección de métrica según restricciones de la aplicación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Lb1-iNIOLBw) | **Introducción y temario de la clase** | Se presenta la lectura 21 sobre métricas de evaluación y consejos prácticos para despliegue en producción. |
| [00:37](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=37s) | **Por qué importan las métricas de evaluación** | Se explica que la loss no siempre refleja el objetivo de negocio y que las métricas sirven para organizar al equipo, medir brechas con el baseline y depurar el modelo. |
| [05:22](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=322s) | **Clasificación binaria y modelos basados en scores** | Se definen las salidas de los clasificadores (clase directa o score real como probabilidad o margen) y cómo el umbral convierte un score en clasificador. |
| [08:29](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=509s) | **Prevalencia y desbalance de clases** | Se define la prevalencia como fracción de positivos en los datos reales y se discute cuándo un problema tiene class imbalance. |
| [11:12](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=672s) | **Umbral y matriz de confusión** | Se muestra cómo, al fijar un umbral (0.5), los ejemplos se clasifican en cuatro celdas y se explica qué cambia y qué permanece fijo en la matriz. |
| [15:25](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=925s) | **Tipos de error: TP, TN, FP y FN** | Se describen los cuatro resultados posibles, los errores tipo 1 y 2, y por qué el costo de falsos positivos y falsos negativos suele ser asimétrico. |
| [19:43](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=1183s) | **Accuracy, 0-1 loss y precisión** | Se define accuracy como la fracción de aciertos, se relaciona con el 0-1 loss y se introduce la precisión como fracción de predichos positivos que son realmente positivos. |
| [22:59](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=1379s) | **Recall, sensibilidad y especificidad** | Se explica el recall como fracción de positivos recuperados, su par con la especificidad (negative recall) y cómo se puede maximizar trivialmente cada una por separado. |
| [29:52](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=1792s) | **F1 y G-score como combinación de métricas** | Se combinan precision y recall con la media armónica (F1) y la geométrica (G-score), que penalizan fuertemente cuando una de las dos es baja. |
| [34:50](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=2090s) | **Métricas por umbral y tabla de trade-offs** | Se muestra cómo cambian TP, FP, recall, precision y F1 al variar el umbral, y que algunas métricas son monótonas mientras otras tienen máximos. |
| [40:17](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=2417s) | **Curva ROC: sensibilidad frente a especificidad** | Se construye la curva ROC barriendo el umbral y se explica cómo se lee el trade-off entre sensibilidad y especificidad. |
| [46:14](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=2774s) | **Interpretación del AUROC y clasificador aleatorio** | Se muestra que un clasificador aleatorio da AUROC 0.5, que el AUROC equivale a la probabilidad de que un positivo tenga mayor score que un negativo, y que es independiente de la prevalencia. |
| [52:04](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=3124s) | **Curva precision-recall y AUPRC** | Se traza la curva precision-recall barriendo el umbral, se describen sus caídas verticales y subidas lentas, y se explica que termina en la prevalencia y tiene un área mínima gratuita. |
| [58:23](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=3503s) | **Dos modelos con el mismo ranking** | Se comparan dos modelos con distribuciones de probabilidad distintas pero igual orden, y se concluye que todas las métricas basadas en ranking los tratan igual. |
| [1:01:34](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=3694s) | **Log-loss y proper scoring rules** | Se presenta el log-loss como log-likelihood del modelo, que premia las predicciones correctas confiadas y castiga fuerte los errores confiados, con la analogía de la apuesta. |
| [1:10:39](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=4239s) | **Calibración y Brier score** | Se explica que un modelo está calibrado si sus probabilidades coinciden con las frecuencias reales, se leen curvas de calibración junto con histogramas y se introduce el Brier score. |
| [1:21:20](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=4880s) | **Log-likelihood para detectar sobreajuste no supervisado** | Se usa la diferencia de log p(x) entre train y test para detectar sobreajuste en GMM o análisis factorial, comparando la brecha con la del caso supervisado. |
| [1:25:05](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=5105s) | **Distorsión de k-means y sus limitaciones** | Se discute por qué la función de distorsión de k-means no sirve bien para detectar sobreajuste y se recurre a visualización y revisión manual de clusters. |
| [1:28:19](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=5299s) | **Métricas frente al desbalance de clases** | Se muestra cómo accuracy, log-loss y AUROC pueden engañar cuando la clase positiva es muy rara, con el ejemplo de detección de fraude. |
| [1:35:43](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=5743s) | **Muestreo para balancear clases y validación** | Se aclara que el upsampling o downsampling se aplica solo al entrenamiento, mientras que la validación debe conservar la prevalencia real. |
| [1:37:48](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=5868s) | **Extensión a multiclase y aprendizaje sensible al costo** | Se extiende la matriz de confusión a k clases, se mencionan micro y macro promedios y se introduce el cost-sensitive learning para pesar errores. |
| [1:40:55](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=6055s) | **Elegir la métrica según la aplicación** | Se presentan plantillas de problemas: precision con recall como restricción, recall fijo con maximizar precision y capacidad top-K, con ejemplos de búsqueda y diagnóstico médico. |
| [1:46:08](https://www.youtube.com/watch?v=Lb1-iNIOLBw&t=6368s) | **Cierre de la clase y preguntas finales** | Se resume el contenido, se responden preguntas del público y se anuncia el descanso. |
