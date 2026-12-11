# Statistical Learning: 6.4 Estimating test error

**STATS-PY — Statistical Learning with Python** · Clase 43 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=48P-oV6cH44)

## Resumen

La clase explica cómo estimar el test error de modelos lineales para poder elegirlos, comparando dos enfoques: ajustar el training error con penalizaciones (Cp, AIC, BIC y R² ajustado) o estimar el error directamente con validación cruzada. Se usa el dataset Credit y se analiza qué criterio funciona mejor según la cantidad de predictores y si se conoce sigma² o el número de parámetros.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** test error, training error, best subset selection, Mallows Cp, AIC, BIC, R² ajustado, sigma hat cuadrado, penalización por complejidad, log n, sobreajuste, validación cruzada

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=48P-oV6cH44) | **Estimar el test error para elegir modelos** | Se plantea la necesidad de estimar el test error de los modelos m0 a mp y se introducen los dos enfoques: ajustar el training error o estimar el error directamente. |
| [01:10](https://www.youtube.com/watch?v=48P-oV6cH44&t=70s) | **Cp, AIC, BIC y R² ajustado en Credit** | Se presenta la figura con Cp, BIC y R² ajustado para el mejor modelo de cada tamaño con best subset selection sobre el dataset Credit. |
| [02:44](https://www.youtube.com/watch?v=48P-oV6cH44&t=164s) | **Cuántos predictores conviene usar** | Se concluye que las curvas se aplanan alrededor de 3 o 4 predictores y que, por simplicidad, conviene elegir el modelo más chico. |
| [03:15](https://www.youtube.com/watch?v=48P-oV6cH44&t=195s) | **Mallows Cp: fórmula y sigma hat cuadrado** | Se define Cp como el RSS más 2dσ² y se explica cómo estimar σ² con el modelo completo para elegir el Cp mínimo. |
| [04:49](https://www.youtube.com/watch?v=48P-oV6cH44&t=289s) | **Limitaciones de Cp cuando p es grande** | Se advierte que Cp no se puede usar si p es mayor o igual que n, y que la estimación de σ² puede ser muy baja cuando p está cerca de n. |
| [05:20](https://www.youtube.com/watch?v=48P-oV6cH44&t=320s) | **AIC y su relación con Cp** | Se define AIC con log-verosimilitud y se muestra que, en modelos lineales, es proporcional a Cp, por lo que eligen el mismo modelo. |
| [06:55](https://www.youtube.com/watch?v=48P-oV6cH44&t=415s) | **BIC y la penalización con log n** | Se presenta BIC como variante bayesiana que reemplaza el 2 de AIC por log n, lo que penaliza más los modelos grandes cuando n es mayor que 7. |
| [09:05](https://www.youtube.com/watch?v=48P-oV6cH44&t=545s) | **Comparación de Cp, AIC y BIC** | Se resume que los tres criterios son casi equivalentes, se minimizan y todos requieren estimar σ², que no siempre está disponible. |
| [09:40](https://www.youtube.com/watch?v=48P-oV6cH44&t=580s) | **R² ajustado: definición y penalización** | Se recuerda el R² clásico, por qué no sirve para comparar modelos de distinto tamaño y cómo el R² ajustado penaliza los modelos grandes con el denominador n menos d menos 1. |
| [11:47](https://www.youtube.com/watch?v=48P-oV6cH44&t=707s) | **Ventajas y críticas del R² ajustado** | Se destaca que no necesita σ² y se aplica con p mayor que n, pero algunos estadísticos le critican la falta de respaldo teórico, aunque es fácil de explicar. |
| [12:50](https://www.youtube.com/watch?v=48P-oV6cH44&t=770s) | **Límites de los criterios analíticos frente a CV** | Se señala que estos criterios no se generalizan a modelos como la regresión logística y que no sirven cuando d no es conocido, como en ridge y lasso. |
| [13:53](https://www.youtube.com/watch?v=48P-oV6cH44&t=833s) | **Cierre: la validación cruzada aplica a cualquier modelo** | Se concluye que cross-validation y el validation set approach se pueden usar con cualquier modelo, sin importar su complejidad ni el número de parámetros. |
