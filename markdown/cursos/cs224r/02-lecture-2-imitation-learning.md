# Lecture 2: Imitation Learning

**CS224R — Deep Reinforcement Learning** · Clase 2 de 19 · 1 h 07 min · [Ver en YouTube](https://www.youtube.com/watch?v=WxRDyObrm_M)

## Resumen

Clase de Stanford CS224R sobre imitation learning: cómo entrenar una policy a partir de demostraciones de un experto. Explica por qué la regresión L2 falla con datos multimodales, cómo representar distribuciones expresivas con redes neuronales (GMM, autoregresivo discretizado, diffusion) y cómo mitigar los compounding errors con DAgger e intervenciones humanas.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** imitation learning, demostraciones del experto, regresión L2 / behavior cloning, distribuciones multimodales, Gaussian mixture model, autoregressive discretizado, diffusion sobre acciones, negative log likelihood, compounding errors, covariate shift, DAgger, algoritmos offline vs online, intervenciones del experto

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=WxRDyObrm_M) | **Repaso y plan de la clase** | Se recapitula la notación (estados, observaciones, acciones, reward, policy) y se presentan los objetivos: imitation learning, distribuciones expresivas y compounding errors. |
| [02:43](https://www.youtube.com/watch?v=WxRDyObrm_M&t=163s) | **Planteo del problema de imitation learning** | Se define el dataset de demostraciones de un experto (ej. manejo autónomo) y el objetivo de igualar la policy del experto. |
| [04:23](https://www.youtube.com/watch?v=WxRDyObrm_M&t=263s) | **Versión 0: regresión supervisada a las acciones** | Se entrena una policy determinística minimizando la diferencia entre la acción predicha y la del demostrador, como aprendizaje supervisado común. |
| [07:01](https://www.youtube.com/watch?v=WxRDyObrm_M&t=421s) | **Por qué falla L2 con datos multimodales** | En el ejemplo de manejo, ir recto o doblar a la izquierda produce una distribución bimodal y L2 predice la media, una acción de baja probabilidad. |
| [14:26](https://www.youtube.com/watch?v=WxRDyObrm_M&t=866s) | **Redes que devuelven parámetros de distribuciones** | La red outputea los parámetros de una distribución sobre acciones: categórica para acciones discretas y Gaussiana para continuas, con sus límites de expresividad. |
| [20:50](https://www.youtube.com/watch?v=WxRDyObrm_M&t=1250s) | **Modelos generativos y mezcla de Gaussianas** | Se conectan diffusion y modelos autoregresivos con la distribución de acciones y se introduce el Gaussian mixture model con número de componentes como hiperparámetro. |
| [26:05](https://www.youtube.com/watch?v=WxRDyObrm_M&t=1565s) | **Modelo autoregresivo con acciones discretizadas** | Se discretizan las dimensiones de la acción y se predice una dimensión por vez condicionando en las anteriores, como en un language model. |
| [36:21](https://www.youtube.com/watch?v=WxRDyObrm_M&t=2181s) | **Entrenamiento con log-likelihood y cross-entropy** | El objetivo común es minimizar el negative log likelihood de las acciones del experto, que en el caso discreto es cross-entropy y en GMM se deriva de la PDF. |
| [44:15](https://www.youtube.com/watch?v=WxRDyObrm_M&t=2655s) | **Diffusion y expresividad de la distribución** | Se menciona diffusion sobre acciones y se aclara que agrandar la red no reemplaza una distribución de salida más expresiva. |
| [47:30](https://www.youtube.com/watch?v=WxRDyObrm_M&t=2850s) | **Resultados empíricos y modelos en robótica** | Experimentos con robots y modelos de gran escala en robótica y conducción muestran que las distribuciones expresivas mejoran el éxito, sobre todo con datos de muchas personas. |
| [51:48](https://www.youtube.com/watch?v=WxRDyObrm_M&t=3108s) | **Resumen y algoritmos offline vs online** | Se resume cuándo usar políticas unimodales o expresivas y se distingue entre algoritmos offline y online, con sus costos y riesgos. |
| [55:00](https://www.youtube.com/watch?v=WxRDyObrm_M&t=3300s) | **Compounding errors y covariate shift** | A diferencia del supervised learning, los errores de la policy la sacan de la distribución del experto y se acumulan, generando covariate shift. |
| [58:40](https://www.youtube.com/watch?v=WxRDyObrm_M&t=3520s) | **DAgger: datos correctivos del experto** | Se ejecuta la policy, se consulta al experto en los estados visitados, se agregan los datos y se re-entrena de forma iterativa. |
| [1:03:19](https://www.youtube.com/watch?v=WxRDyObrm_M&t=3799s) | **Intervenciones del experto y limitaciones** | El experto toma control total ante un error y aporta demostraciones parciales; el rendimiento queda acotado por el experto y la diversidad de los datos correctivos importa. |
