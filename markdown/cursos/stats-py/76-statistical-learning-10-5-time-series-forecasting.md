# Statistical Learning: 10.5 Time Series Forecasting

**STATS-PY — Statistical Learning with Python** · Clase 76 de 108 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=ogx1q2xBHkc)

## Resumen

La clase muestra cómo forecastear una serie temporal financiera (volumen de trading del Dow Jones) usando una RNN, y la compara con un modelo autorregresivo lineal AR(L). Después discute cuándo conviene usar deep learning según la relación señal-ruido de los datos, y prefiere modelos simples cuando el ruido es alto.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** serie temporal, autocorrelación y función de autocorrelación (ACF), split temporal train/test, RNN para forecasting, ventana de lags (L), autoregresión AR(L), R² en test, straw man (baseline de persistencia), overfitting y número de parámetros, relación señal-ruido, Occam's razor, CNN 1D y seq2seq

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ogx1q2xBHkc) | **Dataset financiero y split temporal train/test** | Se presentan tres series financieras diarias de 1962 a 1986 y por qué la división entre train y test tiene que respetar el orden temporal por la autocorrelación. |
| [01:03](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=63s) | **Variables del dataset y objetivo de predicción** | Se definen el log del volumen de trading, el retorno del Dow Jones y la volatilidad, y se fija el objetivo de predecir el log del volumen de mañana. |
| [02:40](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=160s) | **Autocorrelación del volumen en distintos lags** | Se explica la función de autocorrelación calculando la correlación entre Vt y Vt-L, con una correlación de 0.7 en lag 1, y por qué eso hace útil usar valores pasados. |
| [04:45](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=285s) | **Armado de secuencias con lags para la RNN** | Se construyen mini secuencias de L=5 días con tres variables por paso, 6046 pares X-Y y un split de 4281 train y 1770 test. |
| [07:25](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=445s) | **Resultados de la RNN frente al straw man** | La RNN de 12 unidades ocultas por paso logra R² de 0.42 en test, bastante mejor que el R² de 0.18 del baseline de usar el valor de ayer. |
| [08:27](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=507s) | **Modelo autorregresivo lineal AR(L)** | Se plantea la misma estructura de datos pero con regresión lineal, un AR(5) con 16 parámetros y R² de 0.41, casi igual que la RNN. |
| [11:03](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=663s) | **Parámetros, sobreajuste y día de la semana** | Se compara la RNN de 205 parámetros con el AR, se muestra que una red feedforward da el mismo resultado y que sumar el día de la semana sube el R² a 0.46. |
| [12:09](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=729s) | **Variantes de RNN: CNN 1D, capas apiladas y seq2seq** | Se resumen arquitecturas más complejas: convoluciones 1D sobre secuencias, capas ocultas apiladas y seq2seq para traducción con entrada y salida secuenciales. |
| [13:12](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=792s) | **Éxitos de deep learning en imágenes, medicina y lenguaje** | Se repasan los logros de las CNN en imágenes y diagnóstico médico y de las RNN en speech, traducción y forecasting. |
| [14:14](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=854s) | **Relación señal-ruido y cuándo funciona deep learning** | Se explica que el deep learning brilla cuando la señal es alta, como en imágenes, y cae cuando hay mucho ruido, como en datos de poblaciones humanas. |
| [15:18](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=918s) | **Occam's razor: modelos simples en datos ruidosos** | Se muestra que en el dataset de la NYSE un AR(5) iguala a la RNN y que en reseñas de IMDb un modelo lineal con glmnet rinde igual o mejor, así que se prefieren modelos simples e interpretables. |
| [15:52](https://www.youtube.com/watch?v=ogx1q2xBHkc&t=952s) | **Estructura temporal y espacial como ventaja de las redes** | Se cierra señalando que las redes son útiles porque modelan la estructura de orden temporal o espacial de los datos, y que se pueden adaptar a cada problema. |
