# Lecture 3 - Flow matching

**CME296 — Diffusion & Large Vision Models** · Clase 3 de 8 · 1 h 47 min · [Ver en YouTube](https://www.youtube.com/watch?v=agN3AlfGFrk)

## Resumen

Clase 3 del curso CME296 sobre flow matching, un tercer paradigma generativo donde se aprende un vector field (velocidad) que transporta una distribución de ruido gaussiano hacia la distribución de datos. Se derivan la ecuación de continuidad, las probability paths condicionales y marginales, y la conditional flow matching loss, que es una simple regresión L2 sobre x1 - x0. Se cierra con reflow para enderezar trayectorias y una comparación unificada entre diffusion, score matching y flow matching.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** flow matching, vector field (velocidad), probability path, ecuación de continuidad, divergencia, Lipschitz continuity, conditional flow matching loss, probability path marginal, reflow / rectified flow, ODE y solver de Euler, continuous normalizing flows, stochastic interpolants

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=agN3AlfGFrk) | **Recap de DDPM, score matching y SDE** | Se repasan la lectura 1 (DPM con loss L2 sobre el ruido), la lectura 2 (score y Langevin) y la vista unificada con SDE forward y reverse. |
| [07:06](https://www.youtube.com/watch?v=agN3AlfGFrk&t=426s) | **Idea de flow matching y convenciones** | Se plantea transportar una distribución inicial p0 (ruido) hacia la target p1 (datos) y se aclara que aquí t=0 es ruido y t=1 es dato limpio. |
| [10:55](https://www.youtube.com/watch?v=agN3AlfGFrk&t=655s) | **Notación: trayectoria, flow, probability path, vector field** | Se definen trayectoria, flow psi, probability path y vector field, con la analogía de autos autónomos y la diferencia respecto del score. |
| [18:58](https://www.youtube.com/watch?v=agN3AlfGFrk&t=1138s) | **ODE, Lipschitz y unicidad de trayectorias** | Se plantea la ODE dx/dt = u_t(x) y se explica que la continuidad Lipschitz garantiza trayectorias únicas, con un contraejemplo usando raíz cuadrada. |
| [24:21](https://www.youtube.com/watch?v=agN3AlfGFrk&t=1461s) | **Conservación de masa y divergencia** | Se construye intuitivamente el operador divergencia y la probability flux para llegar a la ecuación de continuidad. |
| [36:24](https://www.youtube.com/watch?v=agN3AlfGFrk&t=2184s) | **Perspectiva micro vs macro y estrategia** | Se contrastan la ODE (una partícula) y la ecuación de continuidad (la densidad), y se define qué significa que un vector field genere una probability path. |
| [41:15](https://www.youtube.com/watch?v=agN3AlfGFrk&t=2475s) | **Aprender el vector field: continuous normalizing flows** | Se describe el enfoque histórico de máxima verosimilitud con integrales numéricas, que es lento e impráctico, y se motiva flow matching. |
| [46:32](https://www.youtube.com/watch?v=agN3AlfGFrk&t=2792s) | **Path condicional hacia un único punto** | Se simplifica el problema transportando a una delta de Dirac con una gaussiana interpolada, cuyo vector field condicional es (x1 - x)/(1 - t) y se reduce a x1 - x0. |
| [1:01:18](https://www.youtube.com/watch?v=agN3AlfGFrk&t=3678s) | **Probability path y vector field marginales** | Se agregan las paths condicionales sobre todos los datos para obtener una mezcla de gaussianas y un vector field marginal ponderado vía Bayes que genera esa path. |
| [1:11:17](https://www.youtube.com/watch?v=agN3AlfGFrk&t=4277s) | **Conditional flow matching loss y equivalencia** | Se muestra que optimizar la flow matching loss equivale a optimizar la conditional, porque sus gradientes respecto de theta coinciden. |
| [1:20:37](https://www.youtube.com/watch?v=agN3AlfGFrk&t=4837s) | **Recap de la estrategia y por qué 'flow'** | Se resume el razonamiento completo y se explica el nombre flow matching por la relación uno a uno entre velocidad y flow cuando el campo es Lipschitz. |
| [1:29:08](https://www.youtube.com/watch?v=agN3AlfGFrk&t=5348s) | **Algoritmos de training e inferencia** | En training se muestrean x0, x1 y t, se arma xt y se regresiona x1 - x0; en inferencia se integra la ODE numéricamente desde ruido. |
| [1:30:44](https://www.youtube.com/watch?v=agN3AlfGFrk&t=5444s) | **Cruce de trayectorias y reflow** | Se explica que los cruces promedian velocidades y curvan las trayectorias, y que reflow reentrena con pares (x0, x1) generados por el modelo para enderezarlas y usar pocos pasos. |
| [1:43:29](https://www.youtube.com/watch?v=agN3AlfGFrk&t=6209s) | **Comparación unificada: diffusion, score y flow** | Se comparan proceso forward, loss y generación de los tres paradigmas y se menciona el paper de Stochastic Interpolants que los une. |
