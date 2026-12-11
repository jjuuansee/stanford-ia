# Lecture 12: Bayesian Networks I

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2025)** · Clase 12 de 20 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=ec2rCf4iIqU)

## Resumen

Clase de Stanford CS221 que introduce las Bayesian networks como forma de representar el estado del mundo bajo incertidumbre. Repasa las reglas de probabilidad (joint, marginalización, condicionamiento) con einops, construye redes en ejemplos (alarma, cold/allergies), muestra el fenómeno de explaining away y cierra con probabilistic programming y rejection sampling.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Bayesian network, joint distribution, marginalización, condicionamiento, einops, probabilistic inference, explaining away, local conditional distribution, probabilistic programming, rejection sampling, model-based vs model-free, hidden Markov model

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ec2rCf4iIqU) | **Repaso del curso y motivación del modelado** | Se repasan machine learning, search, MDPs y games, y la diferencia entre enfoques model-free y model-based que motiva representar el mundo con incertidumbre. |
| [04:14](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=254s) | **Variables aleatorias y distribución conjunta** | Se definen variables, asignaciones y la joint distribution como tabla de probabilidades, representada como tensor en código. |
| [09:37](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=577s) | **Marginalización con einops** | Marginalizar colapsa asignaciones que difieren solo en la variable ignorada, y se expresa con una operación einops. |
| [13:45](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=825s) | **Condicionamiento: seleccionar, calcular evidencia, normalizar** | Se condiciona seleccionando las asignaciones compatibles con la evidencia y renormalizando, también con einops. |
| [19:32](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=1172s) | **Resumen e inferencia probabilística como consultas** | La joint como fuente de verdad y la inferencia como consultas tipo SQL con evidencia, query y variables marginalizadas. |
| [23:41](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=1421s) | **Ejemplo alarma: planteo de la paradoja** | Se presenta el problema de terremoto, robo y alarma, y la pregunta de cómo cambia la probabilidad de robo al saber del terremoto. |
| [27:29](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=1649s) | **Construcción de la red en cuatro pasos** | Se definen variables, aristas dirigidas, distribuciones condicionales locales y su producto para obtener la joint. |
| [35:00](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=2100s) | **Inferencia en la red de alarma** | Se calculan P(B), P(B\|A) y P(B\|A,E), mostrando que la probabilidad de robo baja al observar el terremoto. |
| [42:01](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=2521s) | **Explaining away y notación** | Se explica por qué causas independientes pasan a ser dependientes al observar el efecto, y se aclara la notación p vs P. |
| [47:16](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=2836s) | **Ejemplo médico: cold, allergies, cough, itchy eyes** | Se arma otra red de cuatro nodos y se calcula P(cold\|cough) y P(cold\|cough, itchy eyes), con explaining away indirecto. |
| [58:05](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=3485s) | **Definición general de Bayesian network** | Se formaliza con DAG, una condicional local por nodo (padres juntos) y el problema general de inferencia. |
| [1:00:48](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=3648s) | **Modelos de lenguaje autoregresivos como Bayesian networks** | Se ve un LLM autoregresivo como red y se discute inferir el prompt desde la respuesta, con aplicación a jailbreaking. |
| [1:04:01](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=3841s) | **Probabilistic programs y rejection sampling** | Se define una red como programa que muestrea y se estima inferencia descartando muestras que no cumplen la evidencia, con ejemplos de alarma, cold y HMM. |
| [1:14:33](https://www.youtube.com/watch?v=ec2rCf4iIqU&t=4473s) | **Mindset de Bayesian networks y cierre** | Se contrasta con clasificadores tradicionales, se listan ventajas (datos faltantes, conocimiento previo, interpretabilidad) y se resume la clase. |
