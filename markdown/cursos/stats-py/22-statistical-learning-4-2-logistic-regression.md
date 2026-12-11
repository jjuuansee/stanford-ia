# Statistical Learning: 4.2 Logistic Regression

**STATS-PY — Statistical Learning with Python** · Clase 22 de 108 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=kr_Be9NVXOM)

## Resumen

El video introduce la regresión logística como modelo lineal que predice probabilidades entre 0 y 1 mediante la transformación logit. Explica cómo se estiman los coeficientes con máxima verosimilitud, cómo leer en R la salida del ajuste (errores estándar, z y p-valores) y cómo interpretar las pendientes según las unidades de la variable. Cierra con predicciones de probabilidad de default usando balance y la variable binaria student.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** regresión logística, función logística, log-odds (logit), probabilidad condicional p(x), máxima verosimilitud, verosimilitud conjunta, coeficientes beta, error estándar, estadístico z, p-valor, interpretación de pendientes por unidad, variable binaria codificada 0/1, probabilidad de default, interacciones entre predictores

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kr_Be9NVXOM) | **Forma de la función logística** | Se presenta la ecuación de la regresión logística con e elevado a un modelo lineal y se explica por qué la salida queda entre 0 y 1. |
| [01:39](https://www.youtube.com/watch?v=kr_Be9NVXOM&t=99s) | **Transformación logit y log-odds** | Se muestra que el logit de la probabilidad es lineal en x, lo que da el nombre de logística al modelo y explica que se modela un lineal en escala no lineal. |
| [02:10](https://www.youtube.com/watch?v=kr_Be9NVXOM&t=130s) | **Máxima verosimilitud y su origen con Fisher** | Se introduce la estimación por máxima verosimilitud como método popular para ajustar el modelo y se atribuye su desarrollo a Ronald Fisher en los años 1920. |
| [03:12](https://www.youtube.com/watch?v=kr_Be9NVXOM&t=192s) | **Verosimilitud conjunta de datos binarios** | Se construye la probabilidad de la secuencia observada de ceros y unos multiplicando p(xi) o 1 menos p(xi) bajo independencia, y se busca maximizarla con respecto a los parámetros. |
| [04:15](https://www.youtube.com/watch?v=kr_Be9NVXOM&t=255s) | **Ajuste con glm en R y coeficientes** | Se muestra la función glm de R, que estima los coeficientes (intercepto de -10 y pendiente de 0.0055 para balance) junto con errores estándar, z y p-valores. |
| [04:46](https://www.youtube.com/watch?v=kr_Be9NVXOM&t=286s) | **Errores estándar, z y p-valores** | Se explica que el estadístico z es una pendiente estandarizada y que el p-valor de balance es menor a 0.001, por lo que la pendiente es significativa. |
| [05:17](https://www.youtube.com/watch?v=kr_Be9NVXOM&t=317s) | **Unidades de balance e interpretación del intercepto** | Se aclara que la pendiente depende de las unidades en dólares (0.0055 por dólar equivale a 5 por cada $1,000) y que el p-valor del intercepto importa menos que el de la pendiente. |
| [06:51](https://www.youtube.com/watch?v=kr_Be9NVXOM&t=411s) | **Predicción de probabilidad con balance** | Se calcula la probabilidad estimada de default con balance de $1,000 (0.006) y $2,000 (0.586), mostrando el fuerte aumento al subir el balance. |
| [07:55](https://www.youtube.com/watch?v=kr_Be9NVXOM&t=475s) | **Variable binaria student como predictor** | Se codifica student como variable 0/1 y se ajusta un modelo logístico simple con coeficiente de 0.4049, que resulta significativo. |
| [08:26](https://www.youtube.com/watch?v=kr_Be9NVXOM&t=506s) | **Probabilidad de default según student** | Se comparan las probabilidades de default para estudiantes (0.04) y no estudiantes (0.029), y se anticipa que más adelante se examinarán las interacciones entre student y balance. |
