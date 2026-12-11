# Lecture 5 - Bayesian Meta-Learning

**CS330 — Deep Multi-Task and Meta Learning (2019)** · Clase 5 de 14 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=QY8JXpnllb0)

## Resumen

La clase de CS330 (Stanford, 2019) presenta el meta-learning bayesiano: por qué conviene modelar la incertidumbre sobre la función subyacente y no solo sobre las predicciones. Repasa la idea de estructura compartida entre tareas con un modelo gráfico, y luego recorre métodos basados en variational inference, ensembles y muestreo tipo Hamiltonian Monte Carlo, junto con formas de evaluarlos.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Incertidumbre sobre la función (no solo sobre los datos), Modelo gráfico con parámetros compartidos Theta y específicos Phi, Ambigüedad en few-shot learning, Point estimate vs. distribución posterior, ELBO (evidence lower bound), Amortized variational inference, Reparametrization trick, Ensembles de MAML y Stein variational gradient descent, Muestreo tipo Hamiltonian Monte Carlo en test-time, Calibración de la incertidumbre, Active learning guiado por entropía predictiva, Meta-overfitting a nivel de tareas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:04](https://www.youtube.com/watch?v=QY8JXpnllb0&t=4s) | **Logística: homework, proyecto y poster** | Se anuncian las fechas del homework 2, la propuesta de proyecto y la sesión de posters. |
| [01:06](https://www.youtube.com/watch?v=QY8JXpnllb0&t=66s) | **Disclaimers y repaso de la clase anterior** | Se advierte que el tema es muy activo y avanzado, y se repasan la perspectiva de grafos de cómputo y las propiedades algorítmicas de los métodos de meta-learning. |
| [03:14](https://www.youtube.com/watch?v=QY8JXpnllb0&t=194s) | **Incertidumbre y motivación del enfoque bayesiano** | Se define la incertidumbre como la capacidad de razonar sobre la ambigüedad y se explica su utilidad para active learning, exploración en RL y seguridad. |
| [04:51](https://www.youtube.com/watch?v=QY8JXpnllb0&t=291s) | **Estructura compartida entre tareas y modelo gráfico** | Se formaliza la estructura como dependencia estadística de una variable latente compartida Theta, con Phi independientes condicionadas a Theta. |
| [07:26](https://www.youtube.com/watch?v=QY8JXpnllb0&t=446s) | **Ejercicios: cuándo Theta acelera el aprendizaje** | Se discute en qué casos aprender Phi a partir de Theta es más rápido que desde cero, según la entropía condicional. |
| [11:12](https://www.youtube.com/watch?v=QY8JXpnllb0&t=672s) | **Qué captura Theta y riesgo de pocas tareas** | Se ilustra con sinusoides y traducción qué información contiene Theta y se explica el meta-overfitting cuando hay pocas tareas. |
| [14:21](https://www.youtube.com/watch?v=QY8JXpnllb0&t=861s) | **Limitación de los point estimates y ambigüedad** | Se muestra con un ejemplo de atributos (sonrisa, sombrero, edad) que en few-shot la función puede ser ambigua y que sampling permite cuantificarla para active learning. |
| [19:07](https://www.youtube.com/watch?v=QY8JXpnllb0&t=1147s) | **Salidas como distribuciones sobre las etiquetas** | Se presenta el enfoque más simple, que hace que la red prediga los parámetros de una distribución sobre y, con sus ventajas y límites de calibración. |
| [22:48](https://www.youtube.com/watch?v=QY8JXpnllb0&t=1368s) | **Máxima verosimilitud sobre los parámetros Phi** | Se discute si es posible modelar una distribución sobre Phi con máxima verosimilitud y por qué no hay labels directos para Phi. |
| [26:35](https://www.youtube.com/watch?v=QY8JXpnllb0&t=1595s) | **Toolbox de deep learning bayesiano** | Se repasan variational inference, ensembles, distribuciones sobre pesos, normalizing flows y energy-based models/GANs como herramientas para representar distribuciones. |
| [31:18](https://www.youtube.com/watch?v=QY8JXpnllb0&t=1878s) | **ELBO, VAE y reparametrization trick** | Se deriva la evidence lower bound con desigualdad de Jensen, se describen p(x\|z), p(z) y q(z\|x), y se explica el reparametrization trick para backpropagation. |
| [43:31](https://www.youtube.com/watch?v=QY8JXpnllb0&t=2611s) | **Amortized variational inference para black-box meta-learning** | Se plantea una red que, dado el dataset de entrenamiento, produce una distribución sobre Phi, con el ELBO adaptado a meta-learning. |
| [52:15](https://www.youtube.com/watch?v=QY8JXpnllb0&t=3135s) | **Gradient descent dentro de la inferencia y ensembles** | Se presenta la inferencia con SGD sobre media y varianza de los pesos, y luego los ensembles de MAML con Stein variational gradient descent para diversidad. |
| [1:00:20](https://www.youtube.com/watch?v=QY8JXpnllb0&t=3620s) | **Muestreo en test-time con ruido y gradient descent** | Se describe un método híbrido que muestrea Theta, aplica unos pasos de gradient descent y obtiene soluciones multimodales con una sola instancia del modelo, junto con el resumen comparativo de métodos. |
| [1:08:54](https://www.youtube.com/watch?v=QY8JXpnllb0&t=4134s) | **Evaluación: benchmarks, toy examples y casos reales** | Se discuten las limitaciones de MiniImageNet para medir incertidumbre y se muestran ejemplos toy, generación de imágenes y clasificación con atributos ambiguos, junto con métricas de calibración. |
| [1:17:23](https://www.youtube.com/watch?v=QY8JXpnllb0&t=4643s) | **Active learning como evaluación y cierre** | Se evalúa la selección de datos por entropía predictiva frente a muestreo aleatorio y se anuncian los temas de la próxima clase y de reinforcement learning. |
