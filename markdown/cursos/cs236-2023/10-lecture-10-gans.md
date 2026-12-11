# Lecture 10 - GANs

**CS236 — Deep Generative Models (2023)** · Clase 10 de 18 · 1 h 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=M3Fkvu78ZXc)

## Resumen

La clase retoma los GANs y muestra que el entrenamiento por juego minimax puede aproximar no solo la Jensen-Shannon sino una familia amplia de f-divergences, usando el conjugado de Fenchel para obtener cotas variacionales que no requieren evaluar likelihoods. Después presenta la distancia de Wasserstein (earth mover), que da gradientes más útiles cuando las distribuciones tienen soportes disjuntos, y cierra con BiGAN para obtener representaciones latentes en un GAN.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** GAN (Generative Adversarial Network), Juego minimax, Likelihood-free learning, Divergencia de Jensen-Shannon, f-divergences, Density ratio, Conjugado de Fenchel, Cota inferior variacional, f-GAN, Distancia de Wasserstein (earth mover), Restricción Lipschitz, BiGAN

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=M3Fkvu78ZXc) | **Repaso del juego minimax entre generador y discriminador** | Se recuerda por qué los GANs evitan la likelihood, cómo el discriminador mide la calidad del generador y qué objetivo minimax se optimiza. |
| [03:46](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=226s) | **Divergencia Jensen-Shannon y entrenamiento práctico con dos redes** | Se muestra que con discriminador óptimo el objetivo equivale a minimizar la Jensen-Shannon, y cómo en la práctica se usan dos redes y una prior gaussiana. |
| [07:27](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=447s) | **Definición de f-divergences y su no negatividad** | Se define la f-divergence con una función f convexa y f(1)=0, y se prueba con Jensen que es no negativa y vale cero solo cuando p y q coinciden. |
| [12:51](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=771s) | **Casos particulares: KL, reverse KL, JS y otras** | Se ve cómo distintas elecciones de f recuperan la KL (con u log u), la reverse KL, la Jensen-Shannon, la Hellinger y la total variation. |
| [14:56](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=896s) | **Por qué hace falta un objetivo que no use likelihoods** | Se explica que las densidades de datos y de modelo no son evaluables, así que el objetivo tiene que depender solo de muestras, lo que habilita modelos implícitos. |
| [21:51](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=1311s) | **Forma de la KL y estimación de density ratios con el discriminador** | Se aclara por qué aparece u log u para la KL y se argumenta que el discriminador óptimo estima los density ratios, lo que permite evitar calcularlos. |
| [24:26](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=1466s) | **Conjugado de Fenchel y cota inferior de f** | Se definen el conjugado f* y el biconjugado, que es convexo y siempre menor o igual que f, y se prueba la desigualdad que sirve de base a la cota. |
| [28:37](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=1717s) | **Reescritura de la f-divergence como diferencia de esperanzas** | Usando el biconjugado, la f-divergence se expresa como un supremo sobre una función T evaluada en muestras de p y de q, lo que da un objetivo tipo discriminador. |
| [36:40](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=2200s) | **Cota inferior, discriminador óptimo y limitaciones** | Se discute que usar una familia de redes da una cota inferior, que es más ajustada cuanto más flexible es la familia, y por qué las cotas superiores son mucho más difíciles. |
| [41:25](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=2485s) | **Ventajas de f-divergences frente a la KL** | Se argumenta que distintas f permiten penalizar de otra manera los errores de densidad, y que la KL no siempre da la mejor calidad de muestra. |
| [45:04](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=2704s) | **Objetivo f-GAN: minimax sobre una f-divergence** | Se plantea el entrenamiento con un discriminador que maximiza la cota sobre f y un generador que minimiza la divergencia estimada, y se comenta que con KL las muestras mejoran en likelihood. |
| [48:44](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=2924s) | **Soportes disjuntos y motivación de Wasserstein** | Con un ejemplo de masa en cero frente a masa en theta se muestra que KL y JS no dan señal de gradiente cuando los soportes no se solapan. |
| [51:58](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=3118s) | **Distancia de Wasserstein como costo de transporte** | Se introduce la distancia earth mover como el mínimo costo esperado sobre acoplamientos con marginales p y q, con costo L1 en una dimensión. |
| [1:03:51](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=3831s) | **Forma variacional de Wasserstein y restricción Lipschitz** | Se escribe la distancia como supremo de diferencias de esperanzas sobre funciones 1-Lipschitz, lo que permite aproximarla con un discriminador. |
| [1:07:03](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=4023s) | **Aproximación práctica: weight clipping y gradient penalty** | Se explica que forzar Lipschitz es difícil, por lo que en la práctica se recorta pesos o se penaliza el gradiente del discriminador, sin garantías formales. |
| [1:10:45](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=4245s) | **Gradientes: WGAN frente al GAN clásico** | Con un ejemplo de dos gaussianas se muestra que el crítico de WGAN da un gradiente útil donde el discriminador clásico queda plano, y se discute si se puede probar que tiene más poder estadístico. |
| [1:17:12](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=4632s) | **Inferencia de representaciones latentes en GANs** | Se plantea que un GAN no tiene encoder ni es invertible, así que las features se pueden tomar del discriminador o hay que entrenar un modelo que invierta el generador. |
| [1:21:57](https://www.youtube.com/watch?v=M3Fkvu78ZXc&t=4917s) | **BiGAN: encoder y discriminador sobre pares (x, z)** | Se describe BiGAN, donde el discriminador distingue pares (x, z) generados de pares reales con z inferido por un encoder determinista, y se compara con la KL del ELBO de un VAE. |
