# Stanford CS229M - Lecture 2:  Asymptotic analysis, uniform convergence, Hoeffding inequality

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 2 de 20 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=Fx3xldCEfsM)

## Resumen

La clase continúa el análisis asintótico de estimadores de ERM: se muestra la distribución de theta_hat − theta* con Taylor y el teorema de la gaussiana, y el caso well-specified con chi-cuadrado y excess risk ~ p/2n. Después se introduce el enfoque no asintótico, la notación big O con constantes universales, la desigualdad de Hoeffding y por qué no se puede aplicar directamente a theta_hat, lo que motiva la convergencia uniforme.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** ERM (Empirical Risk Minimizer), Análisis asintótico, Distribución asintótica de theta_hat, Caso well-specified y log-likelihood, Excess risk ~ p/2n, Análisis no asintótico, Notación big O con constantes universales, Desigualdad de Hoeffding, Dependencia entre theta_hat y los datos, Convergencia uniforme

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Fx3xldCEfsM) | **Repaso del análisis asintótico del ERM** | Se recuerdan la consistencia, el orden 1/√n de theta_hat − theta* y el excess risk de orden 1/n, y se justifica la idea de Taylor alrededor de theta*. |
| [09:43](https://www.youtube.com/watch?v=Fx3xldCEfsM&t=583s) | **Distribución gaussiana del estimador y su covarianza** | Con CLT y el lema de transformación de gaussianas se obtiene la distribución límite de theta_hat − theta* con covarianza (Hessiana)⁻¹ Cov(∇L) (Hessiana)⁻¹. |
| [16:53](https://www.youtube.com/watch?v=Fx3xldCEfsM&t=1013s) | **Caso well-specified: excess risk y chi-cuadrado** | Bajo log-likelihood y modelo bien especificado, la Hessiana iguala la covarianza del gradiente, el excess risk converge a 1/2 χ²_p y su esperanza es p/(2n). |
| [25:28](https://www.youtube.com/watch?v=Fx3xldCEfsM&t=1528s) | **Limitaciones del enfoque asintótico** | La notación o(1/n) oculta dependencias en p, así que dos cotas con igual n pero distinto p no se pueden comparar bien en regímenes finitos. |
| [31:59](https://www.youtube.com/watch?v=Fx3xldCEfsM&t=1919s) | **Enfoque no asintótico y notación big O** | Se define big O como existencia de una función con constante universal, de modo que solo se ocultan constantes absolutas y no dependencias en p. |
| [37:30](https://www.youtube.com/watch?v=Fx3xldCEfsM&t=2250s) | **Forma de las cotas de excess risk** | Se plantea que el objetivo es acotar el excess risk por una función de p y n con constantes universales, y que la descomposición en tres términos reduce el problema a dos condiciones de cercanía. |
| [45:28](https://www.youtube.com/watch?v=Fx3xldCEfsM&t=2728s) | **Desigualdad de Hoeffding y concentración** | Se enuncia Hoeffding para sumas de variables independientes acotadas, se interpreta la varianza proxy y se deduce que la deviación del promedio es del orden 1/√n. |
| [1:00:07](https://www.youtube.com/watch?v=Fx3xldCEfsM&t=3607s) | **Aplicación de Hoeffding a la pérdida empírica** | Para un theta fijo, L̂(theta) − L(theta) es O(√(log n / n)) con alta probabilidad, pero no vale para theta_hat porque depende de los datos. |
| [1:07:39](https://www.youtube.com/watch?v=Fx3xldCEfsM&t=4059s) | **Dependencia de los datos y cuantificadores** | Mostrar que vale para todo theta a la vez con probabilidad alta es más difícil que para un theta fijo; se ilustra con un ejemplo de tres funciones aleatorias. |
| [1:17:14](https://www.youtube.com/watch?v=Fx3xldCEfsM&t=4634s) | **Convergencia uniforme y cierre de la clase** | Se reduce el excess risk a 2·sup_theta \|L − L̂\| y se explica que, para optimización, conviene que la pérdida empírica también imite la forma de la poblacional. |
