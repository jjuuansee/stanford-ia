# Exploration 3 · Lecture 13

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 13 de 16 · 1 h 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=pc7oayCSZmQ)

## Resumen

La clase cierra el bloque de exploración eficiente en RL y pasa de bandits a procesos de decisión de Markov (MDPs). Cubre optimismo bajo incertidumbre (MBIE-EB) con garantías PAC, Thompson sampling extendido a MDPs (PSRL) y su versión concurrente con seed sampling, y termina con extensiones a espacios grandes como contextual bandits y meta-exploración con transformers.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** Thompson sampling, Optimismo bajo incertidumbre (MBIE-EB), Garantías PAC, Simulation Lemma, PSRL (posterior sampling RL), Prior Dirichlet para dinámicas, Compromiso con un MDP por episodio, Exploración concurrente y seed sampling, Contextual bandits lineales, Pseudo-conteos en deep RL, Decision pre-trained transformers, Regret

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pc7oayCSZmQ) | **Repaso de preguntas sobre bandits y Thompson sampling** | Se revisan las respuestas del ejercicio sobre posteriors de bandits Bernoulli y se aclara que Thompson sampling no garantiza cotas superiores de confianza. |
| [03:50](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=230s) | **Motivación: RL para calificar el assignment de Breakout** | Se presenta el caso de agentes de RL que exploran el juego para reemplazar la calificación manual de tareas de programación, que hoy es costosa y lenta. |
| [10:02](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=602s) | **Recap: de bandits a MDPs tabulares** | Se conecta lo visto con bandits (optimismo y Thompson sampling) con su extensión a MDPs tabulares, donde las decisiones afectan el siguiente estado. |
| [11:37](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=697s) | **MBIE-EB: optimismo con bonus en MDPs** | Se construye una cota superior optimista sobre recompensa y dinámica usando contadores, con un bonus grande para pares estado-acción poco visitados que se propaga con backups de Bellman. |
| [17:30](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=1050s) | **Garantías PAC y cotas conservadoras de MBIE-EB** | Se define el criterio PAC (probablemente aproximadamente correcto) para MDPs y se muestra con números concretos que la cota polinomial puede ser muy conservadora frente al desempeño real. |
| [20:37](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=1237s) | **Simulation Lemma: de errores de modelo a errores de Q** | Se demuestra que el error en recompensa y en dinámica acota la diferencia entre las funciones Q de dos MDPs, y se responden preguntas sobre la dependencia con el número de estados. |
| [34:27](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=2067s) | **Bayesian MDPs y PSRL con priors sobre modelos** | Se extiende Thompson sampling a MDPs muestreando un modelo completo al inicio de cada episodio, planificando sobre él y actualizando el posterior con Dirichlet como prior conjugado para las dinámicas. |
| [43:26](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=2606s) | **Ejercicio sobre compromiso con un MDP por episodio** | Se usa un ejemplo de cadena para mostrar que resamplear el MDP en cada paso produce thrashing, y por qué PSRL mantiene el mismo modelo durante todo el episodio. |
| [49:24](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=2964s) | **Exploración concurrente y seed sampling** | Se muestra un video de múltiples agentes que coordinan la exploración para encontrar el queso, y se contrasta que la teoría no exige coordinación mientras la práctica sí la necesita. |
| [54:05](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=3245s) | **PSRL vs seed sampling y desafíos de escala** | Se aclara que PSRL asume un solo agente mientras seed sampling distribuye la exploración entre varios, y se plantea que representar incertidumbre con redes profundas es difícil. |
| [55:41](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=3341s) | **Contextual bandits y recompensa lineal** | Se muestra cómo un modelo lineal con features compartidas reduce el regret frente a UCB sin estructura, y cómo las políticas resultantes pueden ser lineales por partes con incertidumbre sobre el vector theta. |
| [1:01:22](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=3682s) | **Pseudo-conteos y exploración en deep RL** | Se presentan pseudo-conteos para generalizar la bonificación por conteo a espacios enormes, su efecto en Montezuma's Revenge y la aproximación de Thompson con bootstrapping o regresión bayesiana en la última capa. |
| [1:05:35](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=3935s) | **Meta-exploración: DREAM y decision pre-trained transformers** | Se describe cómo aprender estrategias de exploración entrenando sobre múltiples tareas, y cómo un transformer preentrenado puede descubrir la estructura lineal sin que se la especifiquen. |
| [1:09:17](https://www.youtube.com/watch?v=pc7oayCSZmQ&t=4157s) | **Cierre: objetivos de la clase y próxima clase** | Se repasan los conceptos que hay que dominar (tensión exploración-explotación, criterios de bondad como regret y PAC) y se anuncia que la próxima clase cubre Monte Carlo tree search y AlphaGo. |
