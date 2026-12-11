# NLP Methods and Metrics, Part 6: Model Evaluation & Conclusion

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 44 de 50 · 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=7zZRaoHr-8g)

## Resumen

Clase final de la serie sobre métodos y métricas de NLU, enfocada en cómo evaluar modelos de forma rigurosa para el proyecto final. Cubre baselines, optimización de hiperparámetros, comparación estadística de clasificadores, convergencia en deep learning y la variabilidad por inicialización aleatoria.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** baselines, ablations, hypothesis-only baseline, hyperparameter optimization, grid search y explosión combinatoria, random y guided sampling, Wilcoxon signed-rank test, McNemar's test, early stopping, incremental dev-set testing, inicialización aleatoria, XOR y fallas por inicialización

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7zZRaoHr-8g) | **Presentación y agenda de la clase** | Se anuncian los temas: baselines, hiperparámetros, comparación de clasificadores, convergencia y inicialización, orientados al proyecto final. |
| [00:36](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=36s) | **Por qué las métricas necesitan baselines** | Un F1 solo tiene sentido si se compara con baselines simples y con el desempeño humano como referencia superior. |
| [02:43](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=163s) | **Ablations y baselines aleatorios** | Las ablations quitan componentes para estimar su importancia, y los baselines aleatorios sirven como cota inferior y para depurar el sistema. |
| [03:46](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=226s) | **Baselines específicos de tarea en NLU** | Los hypothesis-only baselines en NLI y los baselines de solo final en Story Cloze muestran que los benchmarks pueden tener sesgos explotables. |
| [05:49](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=349s) | **Motivación de la optimización de hiperparámetros** | Se explora el espacio de hiperparámetros para dar a cada modelo su mejor chance en la comparación y para medir la estabilidad de la arquitectura, siempre sin usar datos de test. |
| [07:24](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=444s) | **El costo exponencial del grid search** | El producto cartesiano de hiperparámetros con validación cruzada crece tan rápido que puede volver inviable el protocolo completo. |
| [10:01](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=601s) | **Compromisos prácticos para reducir el costo** | Se revisan alternativas como random y guided sampling, búsqueda con pocas épocas o subconjuntos de datos, heurísticas y reutilizar hiperparámetros de otros trabajos. |
| [12:44](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=764s) | **Herramientas para búsqueda de hiperparámetros** | Scikit-Learn ofrece utilidades básicas y Scikit-Optimize permite una búsqueda guiada por modelo con presupuesto fijo. |
| [13:15](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=795s) | **Cómo comparar dos clasificadores** | Se presentan diferencias prácticas, intervalos de confianza, el test de Wilcoxon signed-rank y el test de McNemar cuando solo hay una corrida. |
| [14:50](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=890s) | **Modelos que no convergen y criterios de parada** | Las redes rara vez llegan a loss cero, y la pérdida baja no siempre implica mejor desempeño en test, por lo que el criterio de parada debe pensarse con cuidado. |
| [16:24](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=984s) | **Incremental dev-set testing y early stopping** | Se evalúa el dev set periódicamente durante el entrenamiento, porque la curva de loss puede esconder overfitting mientras el desempeño empeora. |
| [17:29](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=1049s) | **Mirar curvas completas en vez de tablas** | Los gráficos de F1 por época muestran que las diferencias entre modelos pueden desaparecer con entrenamiento largo, algo que una tabla de puntos no revela. |
| [18:33](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=1113s) | **Variabilidad por inicialización aleatoria** | Distintas inicializaciones pueden producir diferencias estadísticamente significativas, y en el ejemplo XOR una red simple falla en 2 de cada 10 corridas. |
| [20:09](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=1209s) | **Conexión con el protocolo del proyecto final** | Todas las lecciones apuntan a que los estudiantes piensen críticamente su protocolo y definan una base sólida para el proyecto. |
| [20:41](https://www.youtube.com/watch?v=7zZRaoHr-8g&t=1241s) | **Innovación en métricas, evaluación y tareas** | Se argumenta que la innovación debería enfocarse más en métricas, evaluaciones y tareas que en arquitecturas, y que la búsqueda exhaustiva de hiperparámetros debe pesarse frente a los costos. |
