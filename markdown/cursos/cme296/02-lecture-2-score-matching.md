# Lecture 2 - Score matching

**CME296 — Diffusion & Large Vision Models** · Clase 2 de 8 · 1 h 48 min · [Ver en YouTube](https://www.youtube.com/watch?v=_WaR2fjZpEQ)

## Resumen

Clase 2 de CME296 sobre score matching como segundo paradigma generativo. Se define el score (gradiente del log de la densidad), se estima con denoising score matching y NCSN, se unifica con DDPM mediante SDEs continuas y, finalmente, se deriva la PF-ODE y solvers eficientes como DPM-Solver.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** score, Langevin sampling, denoising score matching, NCSN, annealed Langevin dynamics, SDE, Wiener process, reverse SDE, PF-ODE, NFE, DPM-Solver, variance preserving vs exploding

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_WaR2fjZpEQ) | **Recap de DDPM de la clase anterior** | Se repasa la generación incondicional con DDPM, el ELBO y la loss L2 sobre el ruido predicho. |
| [04:55](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=295s) | **El score como dirección hacia mayor densidad** | Se motiva usar el gradiente del log de p(x) en lugar del gradiente de p(x), por tractabilidad, dirección y estabilidad numérica. |
| [14:50](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=890s) | **Langevin sampling y diversidad** | Seguir solo el score lleva siempre a los modos, por lo que Langevin agrega un término estocástico para explorar. |
| [18:32](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=1112s) | **Cómo estimar el score: métodos de score matching** | Se plantea el problema de no conocer el score verdadero y se mencionan implicit y sliced score matching. |
| [21:11](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=1271s) | **Denoising score matching y score gaussiano** | Se calcula el score de una gaussiana, se define la perturbation kernel y se muestra que la loss condicional es tractable y equivalente. |
| [40:36](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=2436s) | **Trade-off del nivel de ruido sigma** | Con poco ruido el score es inexacto en zonas de baja densidad y con mucho ruido la distribución se aleja de pdata. |
| [49:50](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=2990s) | **NCSN y annealed Langevin dynamics** | Se aprende el score condicionado al ruido y se samplea de mayor a menor ruido, como una brújula que se va refinando. |
| [58:38](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=3518s) | **Relación entre score y predicción de ruido en DDPM** | Se deriva que el score es menos el ruido sobre un coeficiente y se comparan variance preserving y variance exploding. |
| [1:04:27](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=3867s) | **Proceso de Wiener y forward SDE continua** | Se pasa DDPM a tiempo continuo usando el proceso de Wiener y se identifican los términos de drift y difusión. |
| [1:20:18](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=4818s) | **Unificación histórica y reverse SDE** | Se cuenta cómo DDPM y score matching se unificaron vía SDEs y se presenta la reverse SDE con corrección de drift por el score y el solver Euler-Maruyama. |
| [1:30:34](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=5434s) | **Del SDE a la PF-ODE** | Con Fokker-Planck y la ecuación de continuidad se obtiene una ODE determinista que preserva el probability flow. |
| [1:39:02](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=5942s) | **SDE vs PF-ODE: diversidad, calidad y velocidad** | Se comparan ambos enfoques: la ODE es más rápida y de mayor calidad pero con menos diversidad, igual que DDIM vs DDPM. |
| [1:41:16](https://www.youtube.com/watch?v=_WaR2fjZpEQ&t=6076s) | **NFE, Euler, Runge-Kutta y DPM-Solver** | Se introducen los solvers numéricos y DPM-Solver, que aprovecha la parte lineal de la ODE para lograr buena calidad con pocas NFEs. |
