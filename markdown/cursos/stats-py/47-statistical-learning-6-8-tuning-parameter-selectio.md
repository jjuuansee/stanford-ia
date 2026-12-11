# Statistical Learning: 6.8 Tuning parameter selection

**STATS-PY — Statistical Learning with Python** · Clase 47 de 108 · 5 min · [Ver en YouTube](https://www.youtube.com/watch?v=KV1Kt6I8rYs)

## Resumen

Un fragmento de clase de STATS-PY sobre cómo elegir el parámetro de tuning (lambda) en Ridge y Lasso. Se explica por qué no sirven Cp, AIC y BIC (no está claro el número de parámetros d) y se usa cross-validation con k partes para elegir lambda, con ejemplos sobre datos simulados.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Tuning parameter (lambda), Ridge regression, Lasso, Regularización, Cross-validation (k-fold), Curva de cross-validation en U, Grados de libertad efectivos, Cp, AIC y BIC, Shrinkage de coeficientes, Norma L1 escalada, Selección de variables con Lasso

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=KV1Kt6I8rYs) | **Importancia de elegir lambda en Ridge y Lasso** | Se explica que lambda determina fuertemente la solución, que va desde mínimos cuadrados (lambda 0) hasta coeficientes en cero (lambda infinito), y por qué conviene usar cross-validation. |
| [00:30](https://www.youtube.com/watch?v=KV1Kt6I8rYs&t=30s) | **Por qué no sirven Cp, AIC y BIC** | Se muestra que Cp, AIC y BIC requieren conocer d, el número de parámetros, y que con shrinkage ese número no es claro: el modelo Ridge con lambda 100 sigue teniendo 11 coeficientes no nulos. |
| [02:06](https://www.youtube.com/watch?v=KV1Kt6I8rYs&t=126s) | **Cross-validation k-fold para elegir lambda** | Se describe el procedimiento: dividir los datos en k partes (por ejemplo 10), ajustar Ridge para un rango de lambdas, medir el error en la parte de validación, promediar y obtener la curva de CV en función de lambda. |
| [03:09](https://www.youtube.com/watch?v=KV1Kt6I8rYs&t=189s) | **Resultados de CV y perfiles de coeficientes en Ridge** | Se analiza la curva de error de CV en Ridge, con mínimo cerca de lambda 0.05, y cómo los coeficientes estandarizados se achican al aumentar lambda, con tres variables activas en los datos simulados. |
| [04:14](https://www.youtube.com/watch?v=KV1Kt6I8rYs&t=254s) | **Cross-validation en Lasso con norma L1 escalada** | Se grafica el error de CV contra la norma L1 escalada (de 0 a 1) para la solución Lasso, con forma de U y mínimo alrededor de 0.1, un shrinkage severo. |
| [04:47](https://www.youtube.com/watch?v=KV1Kt6I8rYs&t=287s) | **Lasso recupera las variables verdaderas** | En el ejemplo simulado, Lasso con el lambda óptimo selecciona exactamente las dos variables no nulas verdaderas y pone el resto en cero. |
