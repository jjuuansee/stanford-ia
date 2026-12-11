# Lecture 13: Intro to Learning

**AA203 — Optimal and Learning-Based Control (Primavera 2026)** · Clase 13 de 19 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=RtJSHiqOdgQ)

## Resumen

Arranca la segunda parte del curso: el pasaje del control óptimo con modelo conocido al control basado en aprendizaje. Se presentan las estrategias para lidiar con incertidumbre, los tres regímenes de aprendizaje (0, 1 y múltiples episodios), system identification con least squares y una introducción a adaptive control con un ejemplo de MRAC analizado con Lyapunov.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** system identification, linear regression / least squares, persistent excitation, adaptive control, MRAC, MIAC, estabilidad de Lyapunov, reference model, adaptation gain, best linear unbiased estimator, regímenes de 0, 1 y múltiples episodios, tracking error

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=RtJSHiqOdgQ) | **Repaso: de control óptimo a aprendizaje** | Se repasa la primera parte (métodos open loop, dynamic programming, MPC) y se plantea que ahora se relaja el supuesto de conocer la dinámica. |
| [02:46](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=166s) | **Tres estrategias ante la incertidumbre** | Se plantea el lazo de control con incertidumbre y se comparan feedback simple, control robusto min-max y métodos data-driven. |
| [07:39](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=459s) | **Qué se aprende: controlador o modelo** | Se distinguen las dos familias de aprendizaje: mejorar el controlador directamente o aprender un modelo de la dinámica y usarlo para mejorarlo. |
| [09:15](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=555s) | **Regímenes: 0, 1 y múltiples episodios** | Se explican los tres modos de experiencia (offline, adaptación online y episodios repetibles como en RL) con ejemplos del drone y del ajedrez, y preguntas de la clase. |
| [16:09](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=969s) | **System identification y least squares** | Se plantea la regresión lineal como herramienta de identificación y se deriva la solución de mínimos cuadrados. |
| [22:01](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=1321s) | **Aprendizaje de dinámica lineal desde datos** | Se mapea el problema x_{t+1}=Ax_t+Bu_t+ruido a una regresión sobre tuplas (x_t,u_t,x_{t+1}) y se mencionan formas recursivas y optimalidad del estimador. |
| [27:34](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=1654s) | **Sesgo, covarianza y persistent excitation** | Se analiza el estimador como variable aleatoria: es insesgado y su covarianza tiende a cero si el sistema se excita persistentemente. |
| [36:09](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=2169s) | **Limitaciones de system identification** | Se discuten el desajuste entre precisión del modelo y desempeño de control, la recolección segura de datos y la expresividad de la familia de modelos. |
| [40:32](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=2432s) | **Adaptive control: MRAC y MIAC** | Se introduce el control adaptativo online y su énfasis en probar la estabilidad del sistema acoplado más que en optimizar un costo. |
| [42:45](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=2565s) | **Repaso del teorema de Lyapunov** | Se repiten las condiciones de estabilidad global asintótica, incluyendo la radial unboundedness. |
| [46:56](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=2816s) | **Ejemplo Lyapunov: masa-resorte-amortiguador** | Se usa la energía como función de Lyapunov y se muestra que su derivada es negativa. |
| [51:07](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=3067s) | **MRAC: ingredientes y masa conocida** | Se definen planta, reference model, ley de control y mecanismo de adaptación, y se muestra convergencia del tracking error con masa conocida. |
| [1:01:57](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=3717s) | **MRAC con masa desconocida y adaptación** | Se derivan las dinámicas en lazo cerrado con estimado m hat y se propone una ley de adaptación para la masa. |
| [1:07:11](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=4031s) | **Prueba de estabilidad con Lyapunov** | Con una función candidata se muestra que V dot es negativa, s converge a cero y por lo tanto el tracking error también. |
| [1:16:21](https://www.youtube.com/watch?v=RtJSHiqOdgQ&t=4581s) | **Preguntas: de dónde salen las funciones** | Se aclara que el análisis es específico de cada caso, que los gains se tunean y que el diseño de referencia, ley y Lyapunov es parte del trabajo. |
