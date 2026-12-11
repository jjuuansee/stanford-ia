# Statistical Learning: 8.5 Boosting

**STATS-PY — Statistical Learning with Python** · Clase 63 de 108 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=cdl4C2eCOHk)

## Resumen

La clase presenta boosting, un método de ensambles de árboles que se aplica de forma secuencial: cada árbol nuevo se ajusta a los residuos del modelo anterior y se agrega con un factor de reducción (shrinkage). Se explica el algoritmo para regresión, por qué conviene aprender despacio para evitar overfitting, sus parámetros de ajuste y ejemplos comparativos con random forest y bagging, además de cómo medir la importancia de las variables.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** boosting secuencial, árboles de regresión, residuos, shrinkage (lambda), stumps (árboles de profundidad 1), profundidad d e interacciones, número de árboles, overfitting, validación cruzada, bagging y random forest, importancia de variables, índice de Gini

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=cdl4C2eCOHk) | **Boosting frente a bagging y random forest** | Boosting es un método secuencial donde cada árbol mejora al anterior, a diferencia de bagging y random forest, cuyos árboles son equivalentes y el promedio solo reduce la varianza. |
| [01:34](https://www.youtube.com/watch?v=cdl4C2eCOHk&t=94s) | **Algoritmo de boosting para regresión** | Se ajusta un árbol pequeño a los residuos, se suma una versión reducida por lambda al modelo, se actualizan los residuos y el proceso se repite B veces. |
| [02:37](https://www.youtube.com/watch?v=cdl4C2eCOHk&t=157s) | **Aprender despacio para evitar overfitting** | En lugar de un árbol grande que ajusta los datos de golpe, boosting usa árboles chicos y avanza en pasos pequeños para captar la señal sin sobreajustar. |
| [03:42](https://www.youtube.com/watch?v=cdl4C2eCOHk&t=222s) | **Boosting para clasificación y paquete GBM** | Se menciona que boosting también sirve para clasificación, con más detalle en el libro Elements of Statistical Learning, y se presenta el paquete GBM de R usado en los ejercicios. |
| [04:44](https://www.youtube.com/watch?v=cdl4C2eCOHk&t=284s) | **Resultados con datos de expresión génica** | Los stumps con 5000 árboles logran un error de test de alrededor del 7 al 8 %, mejor que random forest (12 a 13 %), y la profundidad 2 rinde algo peor que los stumps. |
| [05:45](https://www.youtube.com/watch?v=cdl4C2eCOHk&t=345s) | **Parámetros de ajuste: profundidad, árboles y shrinkage** | Se explica que la profundidad d controla las interacciones entre predictores, que el número de árboles casi no sobreajusta y que el shrinkage (0.01 o 0.001) se elige con validación cruzada sobre una grilla. |
| [07:47](https://www.youtube.com/watch?v=cdl4C2eCOHk&t=467s) | **Comparación de métodos en housing y spam** | En California Housing y en el dataset de spam se comparan random forest, bagging, GBM y árboles simples, y se concluye que boosting y random forest son comparables en desempeño. |
| [09:52](https://www.youtube.com/watch?v=cdl4C2eCOHk&t=592s) | **Importancia de variables en árboles y ensambles** | Se mide la importancia sumando la caída del RSS (o del índice de Gini) en cada split donde participa una variable, promediando sobre los árboles y normalizando, lo que da un ranking cualitativo como en el dataset de corazón. |
| [11:26](https://www.youtube.com/watch?v=cdl4C2eCOHk&t=686s) | **Cierre: poder predictivo frente a interpretabilidad** | Los árboles simples son interpretables pero poco competitivos, mientras que bagging, random forest y boosting, aunque más difíciles de interpretar, están entre las técnicas más potentes de aprendizaje supervisado. |
