# Lecture 4: Exponential Family, GLMs Classification

**CS229 — Machine Learning (Primavera 2026)** · Clase 4 de 17 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=8gVi4Rk21Eg)

## Resumen

Clase 4 de CS229 que presenta la familia exponencial como forma unificadora de distribuciones de error (Bernoulli, Gaussiana, Poisson, etc.) y muestra cómo, al fijar η = θᵀx, se obtienen inferencia, aprendizaje y SGD de forma general (GLMs). Luego se desarrolla la clasificación multiclase con softmax, su relación con regresión logística, cross entropy y label smoothing, con la conexión a los LLMs modernos.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** exponential family, sufficient statistic T(y), base measure b(y), log partition function, natural parameter eta, Bernoulli y Gaussiana como exponential family, generalized linear models, maximum likelihood, softmax, one-hot vectors, cross entropy, label smoothing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8gVi4Rk21Eg) | **Panorama de la clase y motivación** | Se presenta el plan: familia exponencial, GLMs y softmax como base de la predicción de tokens en LLMs y de attention. |
| [02:44](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=164s) | **Forma general de la familia exponencial** | Se define la forma p(y;η) con T(y), b(y) y la log partition function a(η) como constante de normalización. |
| [06:52](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=412s) | **Ejemplo: Bernoulli en forma exponencial** | Se reescribe la moneda con log-odds como parámetro natural y se despeja a(η) en función de η. |
| [11:41](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=701s) | **Ejemplo: Gaussiana y distribución del error** | Se muestra que la Gaussiana de least squares también encaja y que el modelo describe el error, no los datos. |
| [14:48](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=888s) | **Propiedades de a(η): media, varianza y convexidad** | Las derivadas de la log partition dan la esperanza y la varianza, y su convexidad garantiza un problema de optimización bien portado. |
| [20:30](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=1230s) | **Por qué importa y preguntas sobre errores** | Se listan otras distribuciones de la familia (Poisson, gamma, Dirichlet) y se discute la idea de pensar en términos de error e inferencia gratis. |
| [28:14](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=1694s) | **Generalized linear models: receta general** | Se fija η = θᵀx, se define inferencia como h(x)=E[y\|x], se aprende por maximum likelihood y SGD con la misma regla de actualización. |
| [33:28](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=2008s) | **Terminología de parámetros y supuestos IID** | Se distinguen parámetros del modelo, natural parameters y canónicos con la link function, y se aclaran los supuestos IID. |
| [37:09](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=2229s) | **Clasificación multiclase y softmax** | Se codifican las clases como one-hot, se define la predicción como distribución y la fórmula softmax con un θ por clase. |
| [41:18](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=2478s) | **Visualización geométrica con hyperplanes** | Se dibujan los hyperplanes θⱼᵀx=0 por clase, la separabilidad en altas dimensiones y las preguntas sobre sampling y multietiqueta. |
| [53:21](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=3201s) | **Scores, probabilidades y dimensiones de θ** | Ejemplo numérico de scores a probabilidades y aclaración de tipos y dimensiones de θ y x. |
| [58:01](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=3481s) | **Caso k=2: softmax colapsa a regresión logística** | Se demuestra algebraicamente que con dos clases softmax equivale a regresión logística con θ = θ₁ − θ₂. |
| [1:00:12](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=3612s) | **Entrenamiento con cross entropy** | Maximizar la probabilidad de la clase correcta equivale a minimizar cross entropy con etiquetas one-hot. |
| [1:03:21](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=3801s) | **Label smoothing y regularización** | Se reparte masa de probabilidad a las otras clases para evitar overfitting y ser robusto a etiquetas ruidosas. |
| [1:07:31](https://www.youtube.com/watch?v=8gVi4Rk21Eg&t=4051s) | **Por qué softmax y preguntas finales** | Se justifica softmax por maximum entropy y estabilidad numérica, y se cierra con el resumen y su rol en los LLMs actuales. |
