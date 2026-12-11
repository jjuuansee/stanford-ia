# Statistical Learning: 4.8 Generalized Linear Models

**STATS-PY — Statistical Learning with Python** · Clase 28 de 108 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=n8Nj64FyjSo)

## Resumen

El video presenta los modelos lineales generalizados (GLM) como un marco unificado para respuestas que no son normales ni binarias. Usa como ejemplo el dataset de alquiler de bicicletas en Washington DC, donde la respuesta es un conteo, y muestra por qué la regresión lineal no alcanza y cómo encaja la regresión de Poisson. Cierra con los links de cada GLM y un repaso de otras familias como gamma, binomial negativa e inversa gaussiana.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Modelos lineales generalizados (GLM), Regresión de Poisson, Link function, Log link, Logit link, Máxima verosimilitud, Función de varianza, Overdispersion, Heterocedasticidad, Distribución gamma, Binomial negativa, Inversa gaussiana

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=n8Nj64FyjSo) | **Modelos lineales generalizados como marco unificado** | Se recuerda que la regresión lineal y la logística son casos de GLM y se presenta la familia como forma de tratar distintos tipos de respuesta. |
| [00:30](https://www.youtube.com/watch?v=n8Nj64FyjSo&t=30s) | **Dataset bikeshare: variables y respuesta de conteo** | Se describe el dataset de alquiler de bicicletas en Washington DC, con la respuesta bikers y variables como temperatura, día laborable y clima. |
| [01:36](https://www.youtube.com/watch?v=n8Nj64FyjSo&t=96s) | **Ajuste lineal inicial y patrones de uso** | Se ajusta una regresión lineal y se interpretan los efectos del mes y la hora del día sobre la cantidad de bicicletas alquiladas. |
| [02:38](https://www.youtube.com/watch?v=n8Nj64FyjSo&t=158s) | **Varianza creciente y límites del modelo lineal** | Se muestra que la varianza crece con la media, que el modelo lineal predice valores negativos y que tomar log no es una solución completa. |
| [04:13](https://www.youtube.com/watch?v=n8Nj64FyjSo&t=253s) | **Distribución de Poisson para datos de conteo** | Se presenta la función de masa de Poisson, controlada por lambda, cuya varianza es igual a la media, y se compara con la distribución binomial. |
| [05:18](https://www.youtube.com/watch?v=n8Nj64FyjSo&t=318s) | **Poisson con log link y estimación por máxima verosimilitud** | Se modela el log de la media como función lineal de las covariables, lo que garantiza predicciones positivas, y el modelo se ajusta por máxima verosimilitud. |
| [06:22](https://www.youtube.com/watch?v=n8Nj64FyjSo&t=382s) | **Interpretación de coeficientes y overdispersion** | Se comparan los resultados con el modelo lineal, se explica que la varianza real supera la media (overdispersion) y que eso vuelve engañosos los p-valores. |
| [07:23](https://www.youtube.com/watch?v=n8Nj64FyjSo&t=443s) | **Link functions y resumen de los GLM vistos** | Se repasan los GLM gaussiano, binomial y Poisson, con su link característico (identidad, logit y log) y su función de varianza. |
| [08:27](https://www.youtube.com/watch?v=n8Nj64FyjSo&t=507s) | **Cómo elegir la familia según la respuesta** | Se explica que la elección depende de la naturaleza de la respuesta: Bernoulli para binarias, Poisson para conteos y Gaussiana para cuantitativas simétricas. |
| [09:00](https://www.youtube.com/watch?v=n8Nj64FyjSo&t=540s) | **Otros GLM: gamma, binomial negativa e inversa gaussiana** | Se mencionan otras distribuciones de la familia, como la gamma para positivos con cola larga, la binomial negativa para conteos con sobredispersión y la inversa gaussiana. |
