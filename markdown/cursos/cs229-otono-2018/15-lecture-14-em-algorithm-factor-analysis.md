# Lecture 14 - EM Algorithm & Factor Analysis

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 15 de 21 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=tw6cmL5STuY)

## Resumen

La clase continúa con el algoritmo EM: repasa cómo derivar los pasos E y M para la mixtura de Gaussianas y explica cómo monitorear su convergencia como coordinate ascent. Luego presenta el modelo de factor analysis para datos de muy alta dimensión con pocos ejemplos, con sus propiedades de las Gaussianas y la derivación de EM, donde el paso E y el paso M requieren trucos algebraicos clave.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Expectation maximization (EM), Cota inferior de la log-likelihood (Jensen), Paso E y responsabilidades w_ij, Paso M y derivadas respecto de los parámetros, Coordinate ascent, Mixtura de Gaussianas, Matriz de covarianza singular, Factor analysis, Variables latentes continuas, Covarianza diagonal y covarianza isotrópica, Marginales y condicionales de Gaussianas, Esperanza como integral en el paso M

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tw6cmL5STuY) | **Agenda: repaso de EM y factor analysis** | Se presenta el plan de la clase: repasar EM, mapear sus pasos a la mixtura de Gaussianas y estudiar factor analysis. |
| [01:38](https://www.youtube.com/watch?v=tw6cmL5STuY&t=98s) | **Repaso de EM: cota inferior y pasos E y M** | Se recuerda que el paso E ajusta Q para que la cota inferior toque la log-likelihood y el paso M maximiza esa cota respecto de theta. |
| [03:14](https://www.youtube.com/watch?v=tw6cmL5STuY&t=194s) | **EM para mixtura de Gaussianas: pasos E y M** | Se derivan las responsabilidades w_ij con Bayes y las actualizaciones de phi, mu y Sigma igualando a cero las derivadas del objetivo. |
| [11:57](https://www.youtube.com/watch?v=tw6cmL5STuY&t=717s) | **Anticipo: de variables discretas a continuas** | Se explica que en factor analysis z es continua, por lo que la suma se reemplaza por una integral y los pasos de Jensen siguen valiendo. |
| [14:11](https://www.youtube.com/watch?v=tw6cmL5STuY&t=851s) | **EM como coordinate ascent y convergencia** | Se interpreta EM como maximización alternada de la función J sobre Q y sobre theta, y se propone monitorear J o L para ver si converge. |
| [17:04](https://www.youtube.com/watch?v=tw6cmL5STuY&t=1024s) | **Comparación: mixtura de Gaussianas vs factor analysis** | Se contrasta el caso con m mucho mayor que n, donde conviene la mixtura, con el caso de pocos ejemplos y muchas dimensiones. |
| [18:45](https://www.youtube.com/watch?v=tw6cmL5STuY&t=1125s) | **Motivación: sensores de temperatura y detección de anomalías** | Se plantea el ejemplo de 100 sensores con 30 días de datos para modelar p(x) y detectar anomalías como ventanas abiertas. |
| [21:24](https://www.youtube.com/watch?v=tw6cmL5STuY&t=1284s) | **Problema de la matriz de covarianza singular** | Con m menor o igual a n, la MLE de Sigma es singular, el determinante se anula y la densidad gaussiana queda indefinida, con el ejemplo 2D como ilustración. |
| [26:58](https://www.youtube.com/watch?v=tw6cmL5STuY&t=1618s) | **Origen en psicometría y alternativas de covarianza** | Se menciona el ejemplo de tests psicológicos con 30 personas y 100 preguntas, y se evalúan covarianzas diagonal e isotrópica con sus limitaciones. |
| [32:49](https://www.youtube.com/watch?v=tw6cmL5STuY&t=1969s) | **Idea de factor analysis y regularización con Wishart** | Se busca un modelo que capture algunas correlaciones sin necesitar una covarianza completa, y se comenta el prior Wishart como parche técnico. |
| [35:58](https://www.youtube.com/watch?v=tw6cmL5STuY&t=2158s) | **Digresión: small data frente a big data** | Se discute por qué los problemas de pocos datos reciben menos atención que el big data y cómo cambia el mejor algoritmo según la escala. |
| [40:16](https://www.youtube.com/watch?v=tw6cmL5STuY&t=2416s) | **Definición del modelo de factor analysis** | Se define z con gaussiana estándar de dimensión d menor que n, x = mu + Lambda z + epsilon con Psi diagonal, y se listan los parámetros del modelo. |
| [43:34](https://www.youtube.com/watch?v=tw6cmL5STuY&t=2614s) | **Intuición: factores latentes y datos cerca de subespacios** | Con ejemplos 1D en R2 y 2D en R3 se muestra que los datos caen cerca de una línea o un plano, con ruido axis-aligned fuera del subespacio. |
| [54:54](https://www.youtube.com/watch?v=tw6cmL5STuY&t=3294s) | **Limitaciones del modelo y plan para derivar EM** | Se aclara que el modelo funciona mal si los datos no están cerca de un subespacio y se anuncia que la derivación de EM es de las más difíciles. |
| [57:00](https://www.youtube.com/watch?v=tw6cmL5STuY&t=3420s) | **Marginales y condicionales de Gaussianas** | Se repasa cómo obtener la marginal de X1 integrando X2 y la condicional de X1 dado X2, que sigue siendo gaussiana. |
| [1:02:32](https://www.youtube.com/watch?v=tw6cmL5STuY&t=3752s) | **Distribución conjunta de z y x por bloques** | Se calcula el vector de medias y los bloques de covarianza de (z, x), con el bloque de x igual a Lambda Lambda transpuesta más Psi. |
| [1:09:42](https://www.youtube.com/watch?v=tw6cmL5STuY&t=4182s) | **Paso E: posterior gaussiana de z_i dado x_i** | Como no hay solución cerrada para la MLE, se usan las fórmulas de condicionales para representar Q_i como gaussiana con media y covarianza que se guardan en la E-step. |
| [1:13:33](https://www.youtube.com/watch?v=tw6cmL5STuY&t=4413s) | **Paso M: esperanzas y truco del logaritmo** | Se explica que una integral del tipo E[z] es simplemente la media ya calculada en el paso E y que el log de la gaussiana simplifica la maximización a una cuadrática. |
| [1:19:36](https://www.youtube.com/watch?v=tw6cmL5STuY&t=4776s) | **Cierre y examen parcial** | Se cierra la clase remitiendo a las notas de clase para las fórmulas completas y se desea buena suerte con el parcial. |
