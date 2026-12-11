# Discussion Section: Learning Theory

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 9 de 21 · 1 h 26 min · [Ver en YouTube](https://www.youtube.com/watch?v=iVOxMcumR4A)

## Resumen

La clase repasa los supuestos de la teoría del aprendizaje y el trade-off entre sesgo y varianza, junto con la descomposición del error en error de aproximación y error de estimación. Después presenta Empirical Risk Minimization y usa union bound y la desigualdad de Hoeffding para llegar a uniform convergence, sample complexity y VC dimension.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Distribución de datos D, Muestras i.i.d., Distribución muestral del estimador, Sesgo (bias) y varianza, Consistencia y eficiencia estadística, Error de Bayes, Error de aproximación y error de estimación, Empirical Risk Minimization (ERM), Union bound, Desigualdad de Hoeffding, Uniform convergence, Sample complexity y VC dimension

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iVOxMcumR4A) | **Agenda y supuestos básicos del aprendizaje** | Se presenta el temario de la clase y se fijan los supuestos de datos i.i.d. muestreados desde una distribución D. |
| [03:15](https://www.youtube.com/watch?v=iVOxMcumR4A&t=195s) | **Hipótesis, estimadores y distribución muestral** | El resultado del algoritmo es una variable aleatoria, mientras que el parámetro verdadero theta estrella es constante pero desconocido. |
| [09:58](https://www.youtube.com/watch?v=iVOxMcumR4A&t=598s) | **Underfitting, overfitting y bias-varianza en parámetros** | Se conectan underfitting y overfitting con sesgo y varianza, visualizados en el espacio de parámetros a partir de distribuciones muestrales. |
| [15:58](https://www.youtube.com/watch?v=iVOxMcumR4A&t=958s) | **Sesgo, varianza, consistencia y eficiencia** | Se explica cómo cae la varianza al crecer m y se definen la eficiencia estadística, la consistencia y el insesgamiento. |
| [21:31](https://www.youtube.com/watch?v=iVOxMcumR4A&t=1291s) | **Cómo reducir la varianza: más datos y regularización** | Más datos concentran la distribución muestral, y la regularización reduce varianza a cambio de agregar algo de sesgo. |
| [24:51](https://www.youtube.com/watch?v=iVOxMcumR4A&t=1491s) | **Hipótesis g, h* y ĥ; riesgo y riesgo empírico** | Se distinguen la mejor hipótesis posible, la mejor dentro de la clase y la aprendida, y se definen el error de generalización y el error empírico. |
| [30:41](https://www.youtube.com/watch?v=iVOxMcumR4A&t=1841s) | **Error de Bayes, aproximación y estimación** | El error total se descompone en error irreducible, error de aproximación (por la clase elegida) y error de estimación (por los datos finitos). |
| [36:40](https://www.youtube.com/watch?v=iVOxMcumR4A&t=2200s) | **Trade-off entre sesgo y varianza al elegir la clase** | Agrandar la clase baja el sesgo pero sube la varianza, y achicarla produce el efecto contrario; la regularización reduce la clase efectiva. |
| [40:31](https://www.youtube.com/watch?v=iVOxMcumR4A&t=2431s) | **Clases de hipótesis, regularización y preguntas** | Se aclara que el algoritmo de entrenamiento no es el modelo aprendido y que la regularización no siempre aumenta el sesgo, con preguntas de la audiencia. |
| [44:56](https://www.youtube.com/watch?v=iVOxMcumR4A&t=2696s) | **Empirical Risk Minimization (ERM)** | ERM es el algoritmo que minimiza el error de entrenamiento y permite obtener resultados teóricos sobre generalización. |
| [49:02](https://www.youtube.com/watch?v=iVOxMcumR4A&t=2942s) | **Preguntas centrales, union bound y Hoeffding** | Se plantean las dos preguntas sobre la generalización del ERM y se enuncian las herramientas union bound y desigualdad de Hoeffding. |
| [57:14](https://www.youtube.com/watch?v=iVOxMcumR4A&t=3434s) | **Hoeffding aplicado a una hipótesis fija** | Se interpreta la desigualdad como una concentración de las curvas de error empírico alrededor del error de generalización al crecer m. |
| [1:08:27](https://www.youtube.com/watch?v=iVOxMcumR4A&t=4107s) | **Por qué hace falta uniform convergence** | Elegir h con los mismos datos rompe la independencia, por lo que hay que acotar la diferencia de riesgos para todas las hipótesis a la vez. |
| [1:10:36](https://www.youtube.com/watch?v=iVOxMcumR4A&t=4236s) | **Cota para clases finitas y sample complexity** | Con union bound la cota se multiplica por K y de ahí se despeja el tamaño de muestra necesario para un margen y una confianza dados. |
| [1:17:50](https://www.youtube.com/watch?v=iVOxMcumR4A&t=4670s) | **Garantía del ERM frente a la mejor hipótesis en clase** | Se acota el error de generalización de ĥ contra el de h* y el término de 2 gamma resume el costo de estimación. |
| [1:23:30](https://www.youtube.com/watch?v=iVOxMcumR4A&t=5010s) | **VC dimension y clases infinitas** | La VC dimension mide el tamaño efectivo de clases infinitas y la sample complexity crece con ella. |
