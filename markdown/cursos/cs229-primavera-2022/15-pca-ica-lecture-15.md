# PCA/ICA · Lecture 15

**CS229 — Machine Learning (Primavera 2022)** · Clase 15 de 19 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=FVLZG_oHUIw)

## Resumen

Segunda mitad de la clase de CS229 (Stanford, 2022). Se termina PCA con la derivación de los componentes principales como eigenvectores de la matriz de covarianza y la elección de K, y después se presenta ICA con el problema del cocktail party, donde la no-Gaussianidad de las fuentes permite recuperarlas por MLE. Al final, el profesor cierra con una introducción a weak supervision y su modelo de estimación de precisión de las fuentes de etiquetas.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** PCA, Eigenvector principal, Matriz de covarianza, Descomposición espectral, Residual de proyección, Centrado y escalado de datos, ICA (Independent Component Analysis), Matriz de mezcla y matriz de desmezcla, Ambigüedad de escala y de permutación, Cambio de variable con determinante, MLE y descenso por gradiente, Weak supervision

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=FVLZG_oHUIw) | **Plan de la clase: PCA e ICA** | Se presenta lo que se va a cubrir hoy (cerrar PCA y arrancar ICA), el tipo de tarea del homework y la nota de que weak supervision es opcional. |
| [01:37](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=97s) | **Repaso de PCA: subespacios y ejemplo de MPG** | Se recuerda que PCA busca un subespacio lineal no probabilístico y se motiva con el ejemplo de autos con millas por galón en ciudad y en ruta. |
| [02:41](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=161s) | **Centrado de datos y base ortogonal** | Se explica por qué hay que centrar los datos para que los subespacios pasen por el origen y cómo escribir cada punto en una base ortogonal con coordenadas alfa. |
| [05:47](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=347s) | **Coordenadas y reducción de dimensión** | Se aclara que los coeficientes pueden ser negativos y que quedarse con las primeras K coordenadas es la compresión que define la reducción de dimensión. |
| [08:23](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=503s) | **Preprocesamiento: centrado y escalado de variables** | Se justifica dividir cada componente por su varianza para que unidades distintas, como millas y pies por galón, no dominen el cálculo. |
| [09:24](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=564s) | **Proyección sobre una recta y residual** | Se deriva el coeficiente alfa como el producto punto con el vector unitario minimizando la distancia al punto, y se define el residual. |
| [13:37](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=817s) | **Proyección sobre subespacios de dimensión k** | Se generaliza la proyección a k vectores ortogonales usando la ortogonalidad para simplificar la derivada del error. |
| [16:16](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=976s) | **Minimizar residual o maximizar varianza** | Se plantean las dos formulaciones equivalentes de PCA en el espacio euclídeo y se escribe el problema de maximizar la varianza proyectada. |
| [18:51](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=1131s) | **Descomposición espectral de matrices simétricas** | Se recuerdan los hechos de álgebra lineal: la diagonalización ortogonal de matrices simétricas, los eigenvalues reales ordenados y por qué el máximo se logra en el eigenvector principal. |
| [28:04](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=1684s) | **Covarianza y eigenvector principal en PCA** | Se reescribe la varianza proyectada como u transpuesta por la matriz de covarianza, de modo que la solución óptima es el eigenvector principal de esa matriz. |
| [32:21](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=1941s) | **Representación en K componentes** | Se muestra cómo mapear los datos a los K eigenvectores principales y por qué eso reduce dimensión sin tirar la mayor parte de la varianza. |
| [34:26](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=2066s) | **Elección de K por varianza explicada** | Se explica usar la traza de la matriz (suma de eigenvalues) para estimar cuánta varianza se captura con K componentes sin calcular el SVD completo, y el riesgo de sobreajuste con K grande. |
| [39:05](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=2345s) | **ICA: el problema del cocktail party** | Se presenta la historia de dos personas hablando frente a dos micrófonos y el objetivo de recuperar las señales originales a partir de las mezclas registradas. |
| [41:40](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=2500s) | **Modelo de mezcla X = A·S** | Se formaliza que cada micrófono registra una combinación lineal fija de las fuentes en cada instante, con la misma cantidad de micrófonos y de hablantes. |
| [46:35](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=2795s) | **Ambigüedades del modelo y matriz de desmezcla W** | Se introduce W como la inversa de A y se señalan las ambigüedades de identidad de las fuentes y de escala, que no se pueden determinar. |
| [49:51](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=2991s) | **Por qué las fuentes no pueden ser Gaussianas** | Se muestra que con fuentes Gaussianas la distribución es invariante a rotaciones y el modelo no es identificable, por lo que hace falta una distribución no Gaussiana. |
| [53:36](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=3216s) | **Cambio de variable y determinante del Jacobiano** | Se explica con un ejemplo uniforme cómo la densidad de una transformación lineal depende del valor absoluto del determinante. |
| [58:36](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=3516s) | **ICA como MLE y descenso por gradiente** | Se escribe la verosimilitud de W con una función sigmoide como densidad de las fuentes y se plantea optimizarla por gradiente, incluyendo el término log det de W. |
| [1:03:52](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=3832s) | **Preguntas sobre la distribución G de las fuentes** | Se responde por qué cualquier densidad no rotacionalmente invariante sirve como prior de las fuentes y cómo se normaliza una función para que sea densidad. |
| [1:07:58](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=4078s) | **Weak supervision y data-centric AI: motivación** | Se explica que los modelos son commodities y que el cuello de botella es el training data ruidoso, que motiva el enfoque de weak supervision. |
| [1:10:31](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=4231s) | **Funciones de voto para NER sin etiquetas** | Se muestra con un ejemplo de reconocimiento de entidades cómo varias fuentes ruidosas votan personas o hospitales y el objetivo de estimar la etiqueta correcta. |
| [1:12:37](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=4357s) | **Modelo generativo y estructura de la inversa de la covarianza** | Se describe el modelo de precisión de cada fuente y cómo la inversa de la matriz de covarianza permite resolver las precisiones de forma exacta, a diferencia de EM. |
| [1:15:43](https://www.youtube.com/watch?v=FVLZG_oHUIw&t=4543s) | **Uso en producción y cierre de la clase** | Se comenta que estas técnicas siguen en producción en search ads, YouTube, Gmail y productos de Apple, y se cierra la clase pasando la posta. |
