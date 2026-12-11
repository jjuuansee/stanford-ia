# Lecture 3: Calculus of Variations

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 3 de 19 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=duZJ2_ajLso)

## Resumen

Daniele Gammelli cierra el tema de optimización de dimensión finita con las condiciones KKT para restricciones de desigualdad y arranca con los métodos indirectos de control óptimo. Introduce el cálculo de variaciones (functionals, normas, variación de un funcional) y el teorema fundamental, que aplica al problema más simple de control para llegar a la ecuación de Euler.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** restricciones activas e inactivas, condiciones KKT, multiplicadores de Lagrange, métodos indirectos vs directos, optimize then discretize, functional, norma de una función, variación de un funcional, teorema fundamental del cálculo de variaciones, integración por partes, lema fundamental, ecuación de Euler

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=duZJ2_ajLso) | **Repaso y plan de la clase** | Se recapitula la formulación general del problema de control óptimo y la optimización finita vista la semana pasada, y se presenta el plan: restricciones de desigualdad y luego cálculo de variaciones. |
| [03:20](https://www.youtube.com/watch?v=duZJ2_ajLso&t=200s) | **Restricciones de desigualdad y active set** | Se define el problema con restricciones de desigualdad y el concepto de restricciones activas e inactivas con un ejemplo gráfico. |
| [07:03](https://www.youtube.com/watch?v=duZJ2_ajLso&t=423s) | **Mínimo local sin restricciones inactivas** | Se esboza por contradicción que un mínimo local del problema completo lo es también del problema que solo mantiene las restricciones activas, con preguntas sobre el borde. |
| [13:58](https://www.youtube.com/watch?v=duZJ2_ajLso&t=838s) | **Condiciones necesarias y teorema KKT** | Se reutiliza el Lagrangiano del caso con igualdades para obtener las condiciones KKT, con multiplicadores no negativos y nulos en restricciones inactivas. |
| [25:22](https://www.youtube.com/watch?v=duZJ2_ajLso&t=1522s) | **Ejemplo resuelto de KKT** | Se minimiza x² + y² con 2x + y ≤ 2 analizando los casos de restricción activa e inactiva, y se descarta el primero por dar multiplicador negativo. |
| [33:35](https://www.youtube.com/watch?v=duZJ2_ajLso&t=2015s) | **Hoja de ruta: métodos indirectos y directos** | Se ubica el curso en métodos open loop, y se contrasta optimize-then-discretize (indirectos) con discretize-then-optimize (directos) y su utilidad práctica. |
| [39:26](https://www.youtube.com/watch?v=duZJ2_ajLso&t=2366s) | **Functionals y calculus of variations** | Se plantea el problema de control como optimización sobre funciones y se introduce el cálculo de variaciones, mapeándolo al caso finito dimensional. |
| [43:12](https://www.youtube.com/watch?v=duZJ2_ajLso&t=2592s) | **Functionals lineales y normas de funciones** | Se definen functional, linealidad (homogeneidad y aditividad) y norma de una función como medida de cercanía, con ejemplos y preguntas. |
| [50:41](https://www.youtube.com/watch?v=duZJ2_ajLso&t=3041s) | **Extremos, incremento y variación de un functional** | Se define mínimo local de un functional, el incremento y la noción de diferenciabilidad que da la variación como parte lineal. |
| [58:50](https://www.youtube.com/watch?v=duZJ2_ajLso&t=3530s) | **Teorema fundamental del cálculo de variaciones** | Se enuncia que la variación del functional debe anularse en un extremal, análogo a gradiente igual a cero, con intuición de qué es delta x. |
| [1:05:05](https://www.youtube.com/watch?v=duZJ2_ajLso&t=3905s) | **Problema simple y variación vía Taylor** | Se aplica el teorema a minimizar la integral de g(x, x dot, t) con extremos fijos, extrayendo la parte lineal con expansión de Taylor. |
| [1:13:41](https://www.youtube.com/watch?v=duZJ2_ajLso&t=4421s) | **Integración por partes y condiciones de borde** | Se usa integración por partes para expresar todo en términos de delta x y se anula el término de frontera porque las variaciones admisibles en los extremos son nulas. |
| [1:20:27](https://www.youtube.com/watch?v=duZJ2_ajLso&t=4827s) | **Lema fundamental y ecuación de Euler** | El lema fundamental implica que el integrando debe ser cero en todo el intervalo, lo que da la ecuación de Euler como condición necesaria. |
