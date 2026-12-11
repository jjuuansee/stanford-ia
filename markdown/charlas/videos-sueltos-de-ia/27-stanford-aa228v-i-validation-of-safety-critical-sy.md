# Stanford AA228V I Validation of Safety Critical Systems I Guest Lecture: Anthony Corso, Terra AI

**Videos sueltos de IA** · Clase 27 de 98 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=v6edojW2vJI)

## Resumen

Anthony Corso, de Stanford y Terra AI, presenta cómo usar adaptive stress testing para encontrar las fallas más probables de sistemas autónomos, con ejemplos en aviación, conducción y un sistema de taxi aéreo. Luego aplica las mismas ideas de optimización y modelos generativos a la gestión del subsuelo, en particular al almacenamiento geológico de CO2 y la búsqueda de recursos para la transición energética.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** adaptive stress testing, falsificación de sistemas, Monte Carlo tree search (MCTS), aprendizaje por refuerzo como adversario, simulador de caja negra, métodos de orden cero vs. primer y segundo orden, responsabilidad y reglas de tránsito formalizadas, GANs para modelar tráfico, modelos de difusión para muestreo de fallas, verificación de redes neuronales pequeñas, POMDP para decisiones bajo incertidumbre, modelos sustitutos de simulaciones físicas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=v6edojW2vJI) | **Repaso de falsificación con búsqueda en árboles** | Se recapitula la clase anterior sobre falsificación, con búsqueda heurística y MCTS como métodos para encontrar fallas. |
| [00:36](https://www.youtube.com/watch?v=v6edojW2vJI&t=36s) | **Falsificación como problema adversario con refuerzo** | Se plantea el testeo como un oponente que perturba el sistema y recibe recompensa al acercarlo a la falla, y se muestra cómo generalizar a muchos estados iniciales. |
| [06:27](https://www.youtube.com/watch?v=v6edojW2vJI&t=387s) | **Adaptive stress testing y criterios para elegir método** | Se define adaptive stress testing como la búsqueda de fallas más probables y se discute cómo elegir método según la rareza de las fallas y el tipo de simulador. |
| [12:10](https://www.youtube.com/watch?v=v6edojW2vJI&t=730s) | **Presentación del invitado y agenda de la charla** | Se presenta la trayectoria de Anthony Corso en Stanford y Terra AI y se explica la estructura de la charla en dos partes. |
| [16:17](https://www.youtube.com/watch?v=v6edojW2vJI&t=977s) | **Motivación: autonomía segura y límites de simulación** | Se analizan los beneficios de la autonomía en aviación y tránsito, casos como el accidente de Uber y Tesla, y el costo de validar tasas de falla de 10^-9 con simulaciones. |
| [20:30](https://www.youtube.com/watch?v=v6edojW2vJI&t=1230s) | **AST en aviación con MCTS sobre semillas** | Se explica el primer trabajo de AST sobre el sistema de evasión de colisiones ACAS X, donde MCTS busca semillas que producen colisiones entre aviones. |
| [26:14](https://www.youtube.com/watch?v=v6edojW2vJI&t=1574s) | **Definir el objetivo de falla: caso peatón y responsabilidad** | Se muestra que una función de recompensa mal definida encuentra fallas irrelevantes, y se propone usar Responsibility-Sensitive Safety para enfocar la búsqueda en la culpa del vehículo. |
| [31:52](https://www.youtube.com/watch?v=v6edojW2vJI&t=1912s) | **Sesgo del ruido del sensor y escalado de escenarios** | Se interpreta que la falla aparece cuando el ruido del sensor tiene sesgo, sin que eso implique un modelo real de ruido, y se discute cómo generar escenarios a escala. |
| [35:00](https://www.youtube.com/watch?v=v6edojW2vJI&t=2100s) | **Modelado del entorno con datos y GANs** | Se describe la dificultad de simular comportamiento humano y sensores, y cómo las GANs aprendidas de datos de tráfico generan agentes realistas. |
| [39:42](https://www.youtube.com/watch?v=v6edojW2vJI&t=2382s) | **TaxiNet: perturbaciones en imágenes y verificación** | Se analiza un sistema de taxi aéreo basado en una red neuronal pequeña, usando verificación para hallar el peor ruido por paso y MCTS para encontrar trayectorias que salen de la pista. |
| [48:28](https://www.youtube.com/watch?v=v6edojW2vJI&t=2908s) | **Cuándo parar la búsqueda y uso de resultados** | Se discute que no hay una condición clara de término para dar un sistema por seguro y que los resultados pueden usarse como especificaciones o datos de entrenamiento. |
| [52:07](https://www.youtube.com/watch?v=v6edojW2vJI&t=3127s) | **DIFFS: muestreo de fallas con modelos de difusión** | Se presenta un método iterativo que entrena un modelo de difusión condicionado al riesgo para generar perturbaciones cada vez más cercanas a las fallas, con resultados en péndulo invertido y F-16. |
| [59:25](https://www.youtube.com/watch?v=v6edojW2vJI&t=3565s) | **Seguridad holística y reutilización de resultados entre versiones** | Se plantea que AST es una pieza de un proceso completo de seguridad y que sus resultados pueden servir como warm start cuando el sistema cambia. |
| [1:01:59](https://www.youtube.com/watch?v=v6edojW2vJI&t=3719s) | **Subsuelo, minerales y almacenamiento de CO2 como POMDP** | Se explica por qué el subsuelo es un recurso clave para la transición energética y cómo se modela el almacenamiento de CO2 como POMDP con modelos sustitutos de simulaciones físicas. |
| [1:09:56](https://www.youtube.com/watch?v=v6edojW2vJI&t=4196s) | **Riesgos: sismicidad inducida y fugas de CO2** | Se describen los riesgos de activar fallas geológicas por geotermia y de fugas de CO2, con el caso del lago Nyos como ejemplo extremo. |
| [1:13:02](https://www.youtube.com/watch?v=v6edojW2vJI&t=4382s) | **Discusión sobre evaluación de seguridad y cierre** | Se pide a la audiencia ideas para evaluar la seguridad en estos problemas geológicos y se cierra con la oferta de pasantías de verano. |
