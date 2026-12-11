# Statistical Learning: 13.Py Multiple Testing

**STATS-PY — Statistical Learning with Python** · Clase 106 de 108 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=SBeMlJvijbQ)

## Resumen

El video es un lab del capítulo 13 de Statistical Learning con Python sobre comparaciones múltiples. Simula muchos tests de hipótesis y muestra cómo se cuentan los falsos positivos y falsos negativos. Después aplica los controles de family-wise error rate (Bonferroni y Holm) y el ajuste de Tukey sobre datos de fund managers.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** family-wise error rate (FWER), false discovery rate (FDR), false discovery proportion (FDP), falsos positivos y falsos negativos, tabla 2x2 de decisiones, p-value ajustado, Bonferroni, Holm, Tukey HSD, t-test de una muestra, t-test pareado, data snooping

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=SBeMlJvijbQ) | **Objetivos del lab y funciones de test** | Se presentan los objetivos (FWER y FDR) y las funciones de t-test de scipy y multipletests de statsmodels. |
| [01:03](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=63s) | **Simulación de 100 tests de una muestra** | Se generan 100 columnas con 50 medias en 0.5 y 50 nulas, y se calcula el p-value del primer t-test, que resulta muy alto. |
| [02:38](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=158s) | **Tabla 2x2 de decisiones y tasa de falsos positivos** | Se arma la tabla de nulos verdaderos y falsos rechazados contra no rechazados, y se define el FDP como V/R. |
| [05:21](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=321s) | **Señal más fuerte y falsos negativos** | Con media 1 aumentan los descubrimientos, y se explica el falso negativo como no rechazar una hipótesis que sí era falsa. |
| [06:25](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=385s) | **Family-wise error rate y el problema de comparaciones** | Se define el FWER como la probabilidad de cometer al menos un falso positivo, y por qué usar 5% en cada test no alcanza. |
| [08:02](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=482s) | **Curva de FWER según el umbral y Bonferroni** | Con tests independientes el FWER crece con la cantidad de tests, y dividir 0.05 entre m (0.0005 para 100) lo controla. |
| [09:07](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=547s) | **Carga del dataset de fund managers** | Se carga el dataset con load_data y se plantea el caso de muchos managers como problema de comparaciones múltiples. |
| [09:37](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=577s) | **Test de cinco fund managers contra cero** | Se hace un t-test de una muestra para cada manager para ver si le ganan al mercado, y algunos p-values salen bajos. |
| [10:41](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=641s) | **Ajuste de p-values con Bonferroni y Holm** | Con multipletests se ajustan los p-values por Bonferroni y Holm, y se compara qué managers siguen rechazando al 5%. |
| [12:47](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=767s) | **Comparación pareada entre manager 1 y manager 2** | Se usa ttest_rel porque las observaciones son los mismos trimestres, y el p-value da cerca de 0.04. |
| [14:20](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=860s) | **Data snooping y corrección para 10 comparaciones** | Como los managers se eligieron mirando los datos, al corregir por las 10 comparaciones posibles el p-value sube cerca de 0.3. |
| [15:24](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=924s) | **Tukey HSD y p-values ajustados por pares** | Tukey ajusta todas las comparaciones de a pares y da p-values algo mejores que Bonferroni, pero siguen sin bajar de 5%. |
| [16:25](https://www.youtube.com/watch?v=SBeMlJvijbQ&t=985s) | **Gráfico de intervalos de Tukey** | Se explica cómo leer el gráfico: intervalos que no se solapan indican diferencia significativa, y es más compacto cuando hay muchos grupos. |
