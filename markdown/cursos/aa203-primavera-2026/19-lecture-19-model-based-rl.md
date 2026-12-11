# Lecture 19: Model-Based RL

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 19 de 19 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZXMThMHFD_w)

## Resumen

Cierre del curso AA203: se terminan los métodos de policy optimization model-free (TRPO y PPO), se repasan los conceptos centrales de RL model-free y se introduce el RL basado en modelos. Se discute por qué aprender un modelo con redes de alta capacidad falla por distribution shift y explotación de errores, y cómo la cuantificación de incertidumbre (Gaussian processes, ensembles, PETS) ayuda. Termina mostrando cómo se combinan todas las técnicas del curso en un stack de autonomía jerárquico.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** surrogate objective, importance sampling, TRPO, trust region (KL divergence), PPO clipping, model-based RL, distribution shift, MPC con replanning, epistemic vs aleatoric uncertainty, predictive posterior, Gaussian processes, bootstrap ensembles, PETS, sample efficiency, stack de autonomía jerárquico

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZXMThMHFD_w) | **Repaso: policy gradient y limitaciones on-policy** | Se retoma la hoja de ruta y se contrasta la optimización numérica en ML con value-based y policy gradient, que da un solo paso de gradiente por vez. |
| [03:17](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=197s) | **Surrogate objectives e importance sampling** | Se definen dos objetivos sustitutos cuyo gradiente es el policy gradient, y se explica por qué la versión con ratio de importance sampling permite varios pasos con datos viejos. |
| [08:01](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=481s) | **TRPO: trust region con restricción KL** | Se agrega una restricción de KL divergence entre la política vieja y la nueva para mantenerse en una región de confianza, con el costo de métodos de segundo orden como conjugate gradient. |
| [11:43](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=703s) | **PPO: penalización y clipping** | PPO simplifica TRPO con una penalidad por Lagrange o con el objetivo clipped del ratio, que satura gradientes solo cuando conviene. |
| [17:30](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=1050s) | **Resumen de RL model-free** | Repaso de programación dinámica, Monte Carlo, TD learning, aproximación de funciones de valor, generalized policy iteration y policy gradient con baselines y actor-critic. |
| [24:16](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=1456s) | **El esqueleto de RL y trade-offs de eficiencia** | Se muestra el esqueleto común de los algoritmos de RL y se retoman los trade-offs de sample efficiency y estabilidad entre on-policy, actor-critic y off-policy. |
| [26:55](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=1615s) | **Receta básica de model-based RL** | Se plantea aprender el modelo de dinámica con datos de transiciones y planificar sobre él, lo cual funciona en sistemas simples como los lineales. |
| [30:41](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=1841s) | **Distribution shift y mejoras con MPC** | Con dinámicas complejas el modelo extrapola mal fuera de la distribución observada; replanning tipo MPC y reagregar datos reducen el problema. |
| [34:57](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=2097s) | **Overfitting y explotación de errores del modelo** | Un optimizador puede explotar predicciones optimistas de un modelo de alta capacidad que sobreajusta, lo que motiva usar incertidumbre. |
| [37:39](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=2259s) | **Por qué importa la incertidumbre al planificar** | Con un ejemplo del acantilado se muestra que predecir distribuciones permite evaluar la recompensa esperada y penalizar trayectorias riesgosas. |
| [41:32](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=2492s) | **Entropía, incertidumbre aleatoria y epistémica** | Se distingue la entropía de la salida del modelo (aleatoric) de la incertidumbre sobre el modelo mismo (epistemic). |
| [44:49](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=2689s) | **Enfoque bayesiano y predictive posterior** | Se modela una distribución sobre parámetros dado los datos y se promedian las predicciones, ilustrado con regresión lineal que se afina al sumar datos. |
| [50:02](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=3002s) | **Gaussian processes** | Se explica la idea de distribución sobre funciones vía Gaussianas multivariadas, su posterior exacto y su limitación de escala por inversión de matrices. |
| [56:57](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=3417s) | **Bootstrap ensembles** | Se entrenan varios modelos independientes que coinciden donde hay datos y discrepan donde no, aproximando el posterior con distribuciones Dirac sobre distintos mínimos locales. |
| [1:05:18](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=3918s) | **Planificar con incertidumbre y PETS** | Se promedia la recompensa de una secuencia de acciones sobre modelos muestreados del posterior; PETS usa ensembles con cross-entropy method y MPC, logrando mucha mejor sample efficiency que PPO o SAC. |
| [1:13:25](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=4405s) | **Preguntas y elección de métodos** | Se comenta que PPO y soft actor-critic son más maduros para control continuo, mientras model-based RL sigue siendo línea activa de investigación. |
| [1:14:28](https://www.youtube.com/watch?v=ZXMThMHFD_w&t=4468s) | **Stack de autonomía jerárquico y cierre** | Se muestra cómo se combinan dynamic programming, optimización open-loop, MPC, PID y seguridad en un stack de conducción autónoma, y dónde entra hoy el aprendizaje end-to-end. |
