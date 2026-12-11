# Stanford CS229M - Lecture 1: Overview, supervised learning, empirical risk minimization

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 1 de 20 · 1 h 04 min · [Ver en YouTube](https://www.youtube.com/watch?v=I-tmjGFaaBg)

## Resumen

La clase presenta el marco formal del aprendizaje supervisado: datos IID, función de pérdida, riesgo poblacional, exceso de riesgo y el algoritmo de Empirical Risk Minimization (ERM). Después hace un análisis asintótico (n → ∞) que, con expansión de Taylor y el teorema central del límite, sugiere que θ̂ se acerca a θ* a velocidad 1/√n y que el exceso de riesgo decae como 1/n.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** aprendizaje supervisado, riesgo poblacional, riesgo empírico, exceso de riesgo (excess risk), Empirical Risk Minimization (ERM), clase de hipótesis, pérdida cuadrática y 0-1 loss, familias paramétricas y modelos lineales, análisis asintótico, consistencia en probabilidad, teorema central del límite, matriz Hessiana y expansión de Taylor

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=I-tmjGFaaBg) | **Definiciones básicas del aprendizaje supervisado** | Se introducen el espacio de entrada, las etiquetas, la distribución conjunta p, la función de pérdida, el predictor y el riesgo poblacional. |
| [05:24](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=324s) | **Clase de hipótesis y exceso de riesgo** | Se define la clase de hipótesis H como familia de funciones y el exceso de riesgo como la diferencia con el mejor predictor dentro de esa familia. |
| [09:13](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=553s) | **Ejemplos de regresión y clasificación** | Se ilustran los casos con pérdida cuadrática para regresión y 0-1 loss para clasificación, y se aclara que en la práctica se usa cross entropy. |
| [11:50](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=710s) | **Empirical Risk Minimization y su justificación** | Se define ERM como minimizar el riesgo empírico y se muestra que su esperanza coincide con el riesgo poblacional, lo que justifica el método. |
| [16:04](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=964s) | **Familias paramétricas y ERM paramétrico** | Se pasa de hipótesis a parámetros θ, se da el ejemplo de modelos lineales y se explica que el objetivo es acotar el exceso de riesgo de θ̂. |
| [23:11](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=1391s) | **Panorama de temas del curso** | Se anticipa que el curso verá optimización computacional, las complicaciones del deep learning y otros temas, con el marco clásico dejando de aplicar en algunos casos. |
| [24:49](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=1489s) | **Análisis asintótico y notación θ̂ y θ*** | Se plantea una cota de la forma c/n cuando n tiende a infinito, se define θ* como el mejor modelo poblacional y se explica por qué 1/n es la tasa correcta. |
| [29:54](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=1794s) | **Consistencia y convergencia en probabilidad** | Se define la consistencia de θ̂ hacia θ* como convergencia en probabilidad y se aclara que es un supuesto del problema y de la parametrización. |
| [33:03](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=1983s) | **Hessiana de rango completo y notación op(1)** | Se explica qué es la Hessiana, el supuesto de rango completo, la notación op(1) y la unicidad del minimizador. |
| [36:56](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=2216s) | **Distribución asintótica de θ̂ y del exceso de riesgo** | Se enuncia que √n(θ̂ − θ*) converge a una Gaussiana centrada en cero y que n veces el exceso de riesgo converge en distribución a una variable con esperanza del orden de 1/(2n). |
| [40:47](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=2447s) | **Preguntas sobre supuestos y límites con n finito** | Se responde que los supuestos dependen del problema y que el enfoque asintótico necesita n muy grande, lo que limita su aplicación a modelos modernos con muchos parámetros. |
| [45:01](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=2701s) | **Prueba informal con expansión de Taylor** | Se plantea la expansión de Taylor alrededor de θ* y el gradiente empírico igualado a cero en θ̂ para relacionar θ̂ − θ* con la Hessiana y el gradiente. |
| [49:17](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=2957s) | **Ley de los grandes números y teorema central del límite** | Se usan la ley de los grandes números para reemplazar el gradiente y la Hessiana empíricos por los poblacionales, y el teorema central del límite para medir la diferencia. |
| [55:37](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=3337s) | **Orden de θ̂ − θ* y del exceso de riesgo** | Se concluye de forma heurística que θ̂ − θ* es del orden de 1/√n y el exceso de riesgo del orden de 1/n, y se anticipa la expansión de segundo orden. |
| [1:00:28](https://www.youtube.com/watch?v=I-tmjGFaaBg&t=3628s) | **Preguntas finales sobre regularidad y formalización** | Se aclara que la expansión de segundo orden da el término 1/n, que hacen falta condiciones de regularidad y que las demostraciones formales se verán en la próxima clase. |
