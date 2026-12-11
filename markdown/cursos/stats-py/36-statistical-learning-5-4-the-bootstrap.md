# Statistical Learning: 5.4 The Bootstrap

**STATS-PY — Statistical Learning with Python** · Clase 36 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=h_LweqiIotE)

## Resumen

El video presenta el bootstrap como un método para estimar la incertidumbre de un estimador, como su error estándar, cuando no se puede muestrear la población. Se ilustra con un ejemplo de inversión en dos activos, comparando la distribución muestral obtenida por simulación con la que se obtiene remuestreando los datos con reemplazo. Al final se muestra que ambos resultados son muy parecidos.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** bootstrap, error estándar, distribución muestral, muestreo con reemplazo, muestra bootstrap, estimador alpha, varianza y covarianza, asignación óptima de inversión, simulación de Monte Carlo, población vs. muestra, intervalos de confianza

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=h_LweqiIotE) | **Presentación del bootstrap y origen del nombre** | Se introduce el bootstrap como método para estimar incertidumbre y error estándar, y se explica su origen en la fábula del barón de Münchhausen. |
| [01:35](https://www.youtube.com/watch?v=h_LweqiIotE&t=95s) | **Ejemplo de inversión en dos activos** | Se plantea el problema de elegir la fracción alpha a invertir en el activo x para minimizar la varianza de la inversión total. |
| [02:38](https://www.youtube.com/watch?v=h_LweqiIotE&t=158s) | **Fórmula poblacional y su estimación con datos** | Se explica que la fórmula óptima depende de cantidades poblacionales desconocidas, que se pueden estimar con varianzas y covarianzas muestrales. |
| [04:14](https://www.youtube.com/watch?v=h_LweqiIotE&t=254s) | **Simulación de la distribución de alpha hat** | Se simulan poblaciones con datos de x e y, se repite el cálculo 1000 veces y se arma el histograma de los valores estimados de alpha. |
| [05:48](https://www.youtube.com/watch?v=h_LweqiIotE&t=348s) | **Definición de error estándar y distribución muestral** | Se define el error estándar como la desviación estándar de la distribución muestral del estimador, y se estima en unos 0.083 en la simulación. |
| [06:51](https://www.youtube.com/watch?v=h_LweqiIotE&t=411s) | **Limitación: no se tiene acceso a la población** | Se señala que en la práctica solo hay una muestra y no se pueden generar nuevos datos, por lo que la simulación no es aplicable directamente. |
| [07:58](https://www.youtube.com/watch?v=h_LweqiIotE&t=478s) | **Muestreo con reemplazo y muestras bootstrap** | Se propone usar los propios datos como población y se explica el muestreo con reemplazo con un ejemplo de tres observaciones tipo bolas en una bolsa. |
| [09:36](https://www.youtube.com/watch?v=h_LweqiIotE&t=576s) | **Cálculo del error estándar con bootstrap** | Se aplica el estimador a cada muestra bootstrap, se repite 1000 veces y se usa la desviación estándar de esos valores como estimación del error estándar. |
| [10:09](https://www.youtube.com/watch?v=h_LweqiIotE&t=609s) | **Comparación entre bootstrap y muestreo poblacional** | Se comparan los histogramas y boxplots de ambos métodos, que dan resultados parecidos, con un error estándar bootstrap de 0.087 frente a 0.083. |
| [11:16](https://www.youtube.com/watch?v=h_LweqiIotE&t=676s) | **Cierre y anticipo de la próxima sección** | Se cierra con la idea de que el bootstrap usa los datos como población, y se anticipa que la próxima sección tratará el método de forma más general. |
