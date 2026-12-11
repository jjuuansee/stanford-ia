# Lecture 4: Indirect Methods

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 4 de 19 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=7rejaoMWviw)

## Resumen

Clase de Stanford AA203 sobre métodos indirectos para control óptimo. Se repasa el teorema fundamental del cálculo de variaciones y la ecuación de Euler, se resuelven ejemplos (camino más corto), se extiende a condiciones de borde libres y restricciones, y se derivan las condiciones necesarias de optimalidad con el Hamiltoniano y el costate para control sin cotas.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** cálculo de variaciones, ecuación de Euler, condiciones de borde, funcional, Hamiltoniano, costate, multiplicadores de Lagrange, métodos indirectos, control sin cotas, tiempo final libre, optimize-then-discretize, sistema de primer orden

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7rejaoMWviw) | **Roadmap y repaso de métodos indirectos** | Se ubica la clase en el roadmap del curso y se recapitula el teorema fundamental del cálculo de variaciones como análogo infinito-dimensional de gradiente igual a cero. |
| [03:16](https://www.youtube.com/watch?v=7rejaoMWviw&t=196s) | **Ecuación de Euler y condiciones de borde partidas** | Se recuerda el problema simplificado con extremos fijos y se destaca que la ecuación de Euler es una ODE de segundo orden con split boundary conditions. |
| [06:31](https://www.youtube.com/watch?v=7rejaoMWviw&t=391s) | **Ejemplo: camino más corto entre dos puntos** | Se define el funcional de longitud de arco, se aplica Euler y se concluye que x'' = 0, es decir, la solución es una recta. |
| [17:02](https://www.youtube.com/watch?v=7rejaoMWviw&t=1022s) | **Extensión: estado y tiempo final libres** | Se relajan las condiciones de borde fijas y se muestra cómo obtener las condiciones faltantes a partir de la ecuación general y sus tablas de casos. |
| [23:54](https://www.youtube.com/watch?v=7rejaoMWviw&t=1434s) | **Ejemplo con punto final libre en t=5** | Se resuelve la curva de menor longitud hacia la línea t=5 usando la condición de borde extra, obteniendo x(t)=1. |
| [31:37](https://www.youtube.com/watch?v=7rejaoMWviw&t=1897s) | **Restricciones diferenciales y costate** | Se introducen restricciones que ligan la función con su derivada, tratadas con un costo aumentado y los costates como análogo de los multiplicadores de Lagrange. |
| [38:04](https://www.youtube.com/watch?v=7rejaoMWviw&t=2284s) | **Plan hacia control óptimo y métodos numéricos** | Se presenta la hoja de ruta: control sin cotas hoy, Pontryagin y bang-bang la próxima, y solvers numéricos (optimize then discretize). |
| [40:08](https://www.youtube.com/watch?v=7rejaoMWviw&t=2408s) | **Condiciones de optimalidad con Hamiltoniano** | Se plantea el problema de control óptimo con costo de etapa y terminal y se enuncian las ecuaciones de estado, costate y estacionariedad del Hamiltoniano. |
| [46:34](https://www.youtube.com/watch?v=7rejaoMWviw&t=2794s) | **Preguntas sobre notación y Hamiltoniano** | Se aclara la relación entre el Hamiltoniano, el costo aumentado y el Lagrangiano, y cómo cambia la notación al pasar a control. |
| [53:21](https://www.youtube.com/watch?v=7rejaoMWviw&t=3201s) | **Ejemplo: partícula con doble integrador** | Se plantea llevar una partícula de x=10 al origen minimizando esfuerzo de control y tiempo final libre, pasando a un sistema de primer orden. |
| [1:00:57](https://www.youtube.com/watch?v=7rejaoMWviw&t=3657s) | **Derivación de las ecuaciones del ejemplo** | Se calculan Hamiltoniano, costates y control óptimo u = -p2/b, e integrando se obtienen las constantes de integración. |
| [1:10:07](https://www.youtube.com/watch?v=7rejaoMWviw&t=4207s) | **Condiciones de borde y tiempo final óptimo** | Se reúnen cinco condiciones de borde, incluida la del Hamiltoniano en tf, y se obtiene el tiempo final en función de alpha y b. |
| [1:17:04](https://www.youtube.com/watch?v=7rejaoMWviw&t=4624s) | **Bosquejo de la demostración** | Se da la intuición de cómo se derivan las condiciones: costo aumentado con costates elegidos para anular las variaciones acopladas, dejando solo la variación en u. |
