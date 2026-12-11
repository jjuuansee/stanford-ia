# Lecture 5 - VAEs

**CS236 — Deep Generative Models (2023)** · Clase 5 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=MAGBUh77bNg)

## Resumen

La clase introduce los modelos con variables latentes como alternativa a los modelos autorregresivos, usando mezclas de Gaussianas como ejemplo sencillo y después el VAE con redes neuronales. Muestra por qué la marginal p(x) es intratable y cómo se aproxima con Monte Carlo, importance sampling y la cota ELBO, que se conecta con EM.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Variables latentes, Modelos autorregresivos y chain rule, Mezcla de Gaussianas, VAE (variational autoencoder), Maximum likelihood, Marginalización de variables latentes, Estimador Monte Carlo, Importance sampling, Desigualdad de Jensen, ELBO, Posterior p(z|x), Relación con EM

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=MAGBUh77bNg) | **Recap de modelos autorregresivos y plan de la clase** | Se repasa la factorización autorregresiva con chain rule, sus ventajas (likelihood tratable) y sus límites (orden, generación lenta, poca representación no supervisada), y se anuncia el tema de variables latentes. |
| [02:43](https://www.youtube.com/watch?v=MAGBUh77bNg&t=163s) | **Motivación de las variables latentes** | Se explica por qué agregar variables z que capturen factores de variación (edad, pose, color de pelo) ayuda a modelar datos complejos como imágenes de personas, aunque esos factores no estén anotados. |
| [08:29](https://www.youtube.com/watch?v=MAGBUh77bNg&t=509s) | **Modelo generativo con z gaussiana y redes neuronales** | Se define p(z) simple y p(x\|z) gaussiana cuyas medias y desvíos salen de redes neuronales, en lugar de un grafo interpretable. |
| [11:07](https://www.youtube.com/watch?v=MAGBUh77bNg&t=667s) | **Aprendizaje con z no observada y preguntas del prior** | Se plantea el problema de actualizar z sin observarla, se compara con un procedimiento tipo EM, y se responde sobre el muestreo (z gaussiana y luego red) y la posibilidad de un prior más complejo. |
| [18:02](https://www.youtube.com/watch?v=MAGBUh77bNg&t=1082s) | **Mezclas de Gaussianas y clustering no supervisado** | Se presenta la mezcla de Gaussianas como modelo latente superficial con z categórica, se ilustra con los datos del géiser Old Faithful y con MNIST, y se discuten los límites del clustering no supervisado. |
| [27:48](https://www.youtube.com/watch?v=MAGBUh77bNg&t=1668s) | **Mezcla infinita de gaussianas y flexibilidad del VAE** | Se explica que la marginal de una mezcla de componentes simples gana forma compleja, y que en el VAE z es continua, así que la mezcla tiene infinitos componentes con medias y desvíos dados por redes en lugar de una tabla. |
| [40:55](https://www.youtube.com/watch?v=MAGBUh77bNg&t=2455s) | **Datos faltantes y costo de marginalizar** | Se muestra el problema de entrenar con partes de la imagen no observadas: evaluar p(x) exige sumar o integrar sobre todas las completaciones posibles de z. |
| [44:41](https://www.youtube.com/watch?v=MAGBUh77bNg&t=2681s) | **Intractabilidad de p(x) y maximum likelihood** | Se muestra que con muchas variables latentes binarias la suma tiene 2 a la 30 términos, y que tanto la evaluación como los gradientes de la log-likelihood son inviables sin aproximaciones baratas. |
| [51:34](https://www.youtube.com/watch?v=MAGBUh77bNg&t=3094s) | **Monte Carlo uniforme y sus límites** | Se reescribe la suma como una esperanza con respecto a una uniforme y se estima con muestras, pero se explica que el estimador tiene varianza enorme porque la mayoría de las z uniformes tienen probabilidad casi nula. |
| [1:04:09](https://www.youtube.com/watch?v=MAGBUh77bNg&t=3849s) | **Importance sampling y elección de la distribución q** | Se introduce q(z) como distribución de propuesta para muestrear completaciones probables, con peso de importancia p(x,z)/q(z), y se aclara que es un estimador insesgado para la probabilidad. |
| [1:07:26](https://www.youtube.com/watch?v=MAGBUh77bNg&t=4046s) | **Sesgo del logaritmo y desigualdad de Jensen** | Se muestra que tomar el log de la estimación introduce sesgo y que, por la concavidad del log, la esperanza del log da una cota inferior de log p(x). |
| [1:13:46](https://www.youtube.com/watch?v=MAGBUh77bNg&t=4426s) | **ELBO y preguntas sobre cotas inferiores y superiores** | Se define la evidence lower bound (ELBO) como la cantidad optimizable, se responde por qué maximizar una cota inferior sirve, y se explica por qué es más fácil conseguir cotas inferiores que superiores. |
| [1:18:00](https://www.youtube.com/watch?v=MAGBUh77bNg&t=4680s) | **Gap de la cota, posterior óptimo y cierre de la clase** | Se descompone la ELBO en log-likelihood conjunta esperada más entropía de q, se muestra que la cota es exacta cuando q es la posterior p(z\|x) (como en el paso E de EM), y se anuncia que la próxima clase entrena p y q juntos. |
