# Locally Weighted & Logistic Regression

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 3 de 21 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=het9HFqo1TQ)

## Resumen

La clase continúa el aprendizaje supervisado con locally weighted regression, un método no paramétrico para ajustar funciones no lineales sin diseñar features a mano. Luego presenta la interpretación probabilística de la regresión lineal (error gaussiano, IID y maximum likelihood estimation), que lleva a la regresión logística para clasificación binaria y a su optimización con gradient ascent y el método de Newton.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Locally weighted regression, Modelos paramétricos vs no paramétricos, Función de pesos y ancho de banda tau, Interpretación probabilística de la regresión lineal, Supuestos de error gaussiano e IID, Maximum likelihood estimation (MLE), Regresión logística y función sigmoide, Log-likelihood y gradient ascent, Por qué no usar regresión lineal para clasificar, Método de Newton y Hessiana, Convergencia cuadrática, Costo computacional en alta dimensión

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=het9HFqo1TQ) | **Repaso de regresión lineal y plan de la clase** | Se recuerda la regresión lineal vista la clase anterior y se anuncian los temas de hoy: locally weighted regression, interpretación probabilística y regresión logística. |
| [01:37](https://www.youtube.com/watch?v=het9HFqo1TQ&t=97s) | **Notación de ejemplos, features y hipótesis lineal** | Se repasa la notación de los ejemplos de entrenamiento, el feature x_0 igual a 1 y la función de costo que se minimiza para ajustar los parámetros theta. |
| [04:54](https://www.youtube.com/watch?v=het9HFqo1TQ&t=294s) | **Motivación: ajustar relaciones no lineales** | Se muestra que una recta no siempre alcanza y que elegir features como x², raíz de x o log x es difícil, lo que motiva un método alternativo. |
| [05:58](https://www.youtube.com/watch?v=het9HFqo1TQ&t=358s) | **Modelos paramétricos vs no paramétricos** | Se distingue entre algoritmos con un número fijo de parámetros y algoritmos cuya memoria crece con el tamaño del training set, como locally weighted regression. |
| [08:13](https://www.youtube.com/watch?v=het9HFqo1TQ&t=493s) | **Idea intuitiva de locally weighted regression** | Para predecir en un punto, se ajusta una recta usando sobre todo los ejemplos cercanos a ese punto en el eje x. |
| [11:34](https://www.youtube.com/watch?v=het9HFqo1TQ&t=694s) | **Función de costo ponderada y pesos wi** | Se modifica la función de costo agregando pesos wi que valen cerca de 1 para ejemplos cercanos y cerca de 0 para ejemplos lejanos del punto de predicción. |
| [16:57](https://www.youtube.com/watch?v=het9HFqo1TQ&t=1017s) | **Ancho de banda tau, overfitting y underfitting** | Se explica que tau, un hiperparámetro, controla el tamaño del vecindario: si es muy grande suaviza de más y si es muy chico produce un ajuste muy irregular. |
| [20:40](https://www.youtube.com/watch?v=het9HFqo1TQ&t=1240s) | **Extrapolación, tau variable y costo computacional** | Se responden preguntas sobre extrapolar fuera del dataset, elegir tau variable y el costo de resolver el sistema lineal cuando hay muchos ejemplos. |
| [21:44](https://www.youtube.com/watch?v=het9HFqo1TQ&t=1304s) | **Interpretación probabilística y por qué el error cuadrático** | Se anuncia que se justificará el uso del error cuadrático suponiendo que los precios reales son lineales más un término de error aleatorio. |
| [22:24](https://www.youtube.com/watch?v=het9HFqo1TQ&t=1344s) | **Supuestos: error gaussiano e IID** | Se define el término de error epsilon_i como gaussiano de media cero y varianza sigma², y se discute que la independencia entre casas es un supuesto idealizado. |
| [26:44](https://www.youtube.com/watch?v=het9HFqo1TQ&t=1604s) | **Densidad condicional y notación parametrizada por theta** | Se deriva que p(y\|x; theta) es gaussiana con media theta transpose x, y se aclara la diferencia entre la coma y el punto y coma en la notación. |
| [30:37](https://www.youtube.com/watch?v=het9HFqo1TQ&t=1837s) | **Likelihood de los parámetros y su diferencia con la probabilidad** | Se define la likelihood como el producto de las probabilidades de cada ejemplo, y se aclara que los datos se toman fijos y theta varía. |
| [36:59](https://www.youtube.com/watch?v=het9HFqo1TQ&t=2219s) | **Log-likelihood, MLE y equivalencia con least squares** | Se toma el logaritmo de la likelihood, se maximiza mediante MLE y se muestra que el resultado coincide con minimizar el error cuadrático, incluyendo preguntas sobre la CLT y los errores no IID. |
| [42:45](https://www.youtube.com/watch?v=het9HFqo1TQ&t=2565s) | **Del regression framework a la clasificación binaria** | Se resume el procedimiento (supuesto sobre p(y\|x) y luego MLE) y se muestra por qué usar regresión lineal con umbral 0.5 falla ante un outlier. |
| [46:23](https://www.youtube.com/watch?v=het9HFqo1TQ&t=2783s) | **Regresión logística y función sigmoide** | Se elige la hipótesis h(x) = g(theta transpose x) con g la función sigmoide o logística, que devuelve valores entre 0 y 1. |
| [50:47](https://www.youtube.com/watch?v=het9HFqo1TQ&t=3047s) | **Modelo Bernoulli y forma compacta de la probabilidad** | Se asume que p(y=1\|x) es h(x) y p(y=0\|x) es 1 menos h(x), y se compacta en una sola ecuación usando exponentes 0 y 1. |
| [55:42](https://www.youtube.com/watch?v=het9HFqo1TQ&t=3342s) | **Log-likelihood logística y gradient ascent** | Se escribe la likelihood y la log-likelihood para la regresión logística y se actualiza theta con gradient ascent, con el signo más porque se maximiza. |
| [1:02:13](https://www.youtube.com/watch?v=het9HFqo1TQ&t=3733s) | **Concavidad, sin óptimos locales y sin forma cerrada** | Se explica que la log-likelihood es cóncava, así que hay un único máximo global, pero no existen ecuaciones normales para la regresión logística. |
| [1:05:30](https://www.youtube.com/watch?v=het9HFqo1TQ&t=3930s) | **Método de Newton: idea en una dimensión** | Se presenta el método de Newton para encontrar raíces de f(theta) = 0 usando rectas tangentes, y luego se aplica a la derivada de L para maximizarla. |
| [1:11:59](https://www.youtube.com/watch?v=het9HFqo1TQ&t=4319s) | **Regla de actualización y convergencia cuadrática** | Se deduce la regla theta_t+1 = theta_t menos L' sobre L'' y se explica que la convergencia es cuadrática, por lo que pocas iteraciones alcanzan buena precisión. |
| [1:16:12](https://www.youtube.com/watch?v=het9HFqo1TQ&t=4572s) | **Versión vectorial de Newton y matriz Hessiana** | Se generaliza el método a theta vectorial usando la inversa de la Hessiana, que es una matriz de derivadas parciales de dimensión igual al número de parámetros. |
| [1:17:22](https://www.youtube.com/watch?v=het9HFqo1TQ&t=4642s) | **Costo en alta dimensión y cuándo usar Newton** | Se comparan Newton y gradient descent: Newton converge en pocas iteraciones con pocos parámetros, pero invertir la Hessiana es costoso cuando hay decenas de miles de parámetros. |
| [1:19:02](https://www.youtube.com/watch?v=het9HFqo1TQ&t=4742s) | **Cierre y anuncio de la próxima clase** | Se anuncia que la siguiente clase tratará modelos lineales generalizados, a cargo de Anand, y se despide la sesión. |
