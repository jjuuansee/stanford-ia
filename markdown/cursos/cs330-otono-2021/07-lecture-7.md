# Lecture 7

**CS330 — Deep Multi-Task & Meta Learning (Otoño 2021)** · Clase 7 de 18 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=rKHFyQjeCSs)

## Resumen

Clase sobre Bayesian meta-learning del curso CS330 de Stanford. Explica por qué conviene modelar la incertidumbre sobre los parámetros de cada tarea, y recorre enfoques black-box y basados en optimización (inferencia variacional amortizada, ensembles de MAML, hybrid inference) junto con cómo evaluar estos meta-learners.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Meta-learning bayesiano, Variable latente theta (estructura compartida), Posterior sobre phi, ELBO, Reparameterization trick, Inferencia variacional amortizada, MAML, Empirical Bayes y MAP estimate, Ensembles de MAML, Hybrid inference (estilo HMC), Calibración de incertidumbre, Active learning con incertidumbre

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=rKHFyQjeCSs) | **Logística del curso y objetivos de la clase** | Repasa tutorial de RL, entrega del proyecto y homeworks, y presenta los objetivos: entender el meta-learning como inferencia bayesiana. |
| [02:40](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=160s) | **Repaso de la clase anterior y propiedades algorítmicas** | Resume los enfoques black-box, de optimización y nonparamétricos, y propiedades como expresividad, consistencia y uncertainty awareness. |
| [03:42](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=222s) | **Estructura compartida como variable latente theta** | Define la estructura entre tareas como dependencia estadística sobre una variable latente theta, con ejercicios sobre información mutua y entropía. |
| [08:57](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=537s) | **Ejemplos de theta: sinusoides, traducción y pocas tareas** | Muestra qué captura theta en regresión sinusoidal y traducción multilingüe, y por qué con pocas tareas de meta-entrenamiento aparece overfitting. |
| [12:14](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=734s) | **Por qué no alcanza con un único point estimate** | Discute la ambigüedad y la multimodalidad con un ejemplo de clasificación few-shot sobre atributos como sonrisa, sombrero o edad. |
| [17:29](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=1049s) | **Enfoque black-box: distribución sobre las labels** | Muestra que cross-entropy ya es una versión básica bayesiana sobre labels, pero no modela incertidumbre sobre la función y suele estar mal calibrada. |
| [24:32](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=1472s) | **Herramientas para modelar distribuciones con redes** | Repasa latent variable models, ensembles bayesianos, Bayesian neural networks, normalizing flows y energy-based models/GANs. |
| [28:09](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=1689s) | **Variational inference, ELBO y reparameterization trick** | Deriva el ELBO del VAE y explica cómo el reparameterization trick permite backpropagar a través del muestreo gaussiano. |
| [32:31](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=1951s) | **Inferencia variacional amortizada para meta-learning** | Reemplaza z por phi y x por los datos, condiciona q sobre el training set y deriva el objetivo con un término KL hacia el prior gaussiano. |
| [42:40](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=2560s) | **MAML interpretado como MAP con empirical Bayes** | Relaciona MAML con un MAP estimate bajo prior gaussiano y con gradient descent con early stopping, señalando que sigue siendo un point estimate. |
| [45:49](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=2749s) | **Optimización amortizada: SGD sobre media y varianza** | Propone correr gradient descent sobre mu y sigma de los pesos con reparametrización para obtener una distribución sobre phi en test, con preguntas sobre inner y outer loop. |
| [1:00:02](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=3602s) | **Ensembles de MAML y su diversidad** | Explica EMAML con distintas inicializaciones y seeds, el término de repulsión entre particulas y la variante con backbone compartido para ahorrar memoria. |
| [1:04:55](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=3895s) | **Posteriors no gaussianas y combinación de ensembles** | Discute cuándo importan las distribuciones no gaussianas, por qué la reparametrización exige Gaussianas y cómo combinar predicciones de ensembles con su costo. |
| [1:10:53](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=4253s) | **Hybrid inference: ruido más gradient descent** | Presenta un método estilo HMC que suma ruido a theta y corre pocos pasos de gradient descent, logrando posteriors no gaussianas con una sola instancia a costa de un entrenamiento más complejo. |
| [1:16:10](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=4570s) | **Resumen de métodos y evaluación de meta-learners** | Compara los enfoques vistos y propone evaluarlos con sinusoides, clasificación ambigua, generación de vistas y reliability diagrams, porque accuracy sola no mide la distribución. |
| [1:19:52](https://www.youtube.com/watch?v=rKHFyQjeCSs&t=4792s) | **Active learning y cierre de la clase** | Muestra que elegir qué etiquetar según la incertidumbre mejora la accuracy con menos datos, y cierra anunciando que Karol da RL el miércoles. |
