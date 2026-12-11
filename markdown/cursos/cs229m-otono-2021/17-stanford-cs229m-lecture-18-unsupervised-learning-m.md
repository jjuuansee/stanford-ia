# Stanford CS229M - Lecture 18: Unsupervised learning, mixture of Gaussians, moment methods

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 17 de 20 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=4xDEsLUkdG4)

## Resumen

La clase cierra el tema de regularización implícita del ruido: explica por qué la traza del Hessiano es un objetivo razonable y prueba el teorema de convergencia al margen máximo con gradient flow. Después arranca el bloque de aprendizaje no supervisado con el método de momentos para modelos de variables latentes, como la mezcla de Gaussianas, y muestra por qué el primer y segundo momento no alcanzan cuando hay más de dos componentes.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Hessiano, Descomposición Gauss-Newton, Regularización implícita, Gradient flow, Margen máximo (max margin), Smooth margin, Modelos de variables latentes, Mezcla de Gaussianas, Método de momentos, Tensor de tercer orden, Método espectral, Ambigüedad por rotaciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4xDEsLUkdG4) | **Repaso y agenda de la clase** | Se recuerdan los temas pendientes de la clase anterior sobre regularización implícita del ruido y se anuncia el bloque de aprendizaje no supervisado. |
| [01:16](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=76s) | **Hessiano y descomposición Gauss-Newton** | Se deriva el Hessiano de la pérdida empírica y se muestra que, con pérdidas convexas, el primer término es PSD y el segundo suele ser pequeño. |
| [11:05](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=665s) | **Lipschitzness respecto de parámetros y capas** | Se conecta minimizar la traza del Hessiano con minimizar la Lipschitzness del modelo, y ésta con el all-layer margin mediante la regla de la cadena. |
| [15:29](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=929s) | **Teorema de convergencia al margen máximo** | Se recuerda el resultado de gradient flow en clasificación lineal que converge a la dirección del max margin, y la idea de que la pérdida logarítmica aproxima al margen. |
| [25:11](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=1511s) | **Prueba con smooth margin y cotas de crecimiento** | Se define el smooth margin, se acota su crecimiento con la norma de w y se concluye con un argumento de sandwich que converge al margen máximo. |
| [38:30](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=2310s) | **Cierre de la regularización implícita** | Se resumen las fuentes de sesgo implícito vistas: inicialización pequeña, margen máximo en clasificación y ruido en el optimizador. |
| [40:51](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=2451s) | **Plan del bloque de aprendizaje no supervisado** | Se explica que se verán métodos clásicos basados en momentos, en contraste con EM, y enfoques modernos como self-training y contrastive learning. |
| [44:01](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=2641s) | **Modelos de variables latentes y mezcla de Gaussianas** | Se formaliza el modelo generativo con variables latentes, se describe la mezcla de Gaussianas y se mencionan HMM e ICA como ejemplos. |
| [49:57](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=2997s) | **Idea general del método de momentos** | Se presenta el método de momentos como estimar momentos empíricos y recuperar los parámetros a partir de ellos, con el ejemplo del primer momento que no aporta información. |
| [52:03](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=3123s) | **Mezcla de dos Gaussianas: momentos y recuperación de mu** | Se calculan el primer y segundo momento de la mezcla simétrica y se recupera mu a partir de mu mu transpuesta más la identidad. |
| [59:06](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=3546s) | **Método espectral y robustez a errores** | Se justifica recuperar mu con el autovector superior del segundo momento y se argumenta que los algoritmos son razonablemente robustos al error muestral. |
| [1:04:58](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=3898s) | **Tensores de tercer orden y momentos superiores** | Se define M3 como tensor de tercer orden y se describe la receta: diseñar un algoritmo que recupere parámetros desde momentos y aplicarlo a los momentos empíricos. |
| [1:09:35](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=4175s) | **Mezcla de k Gaussianas: ambigüedad por rotaciones** | Se muestra que M1 y M2 no alcanzan para k mayor que 3, construyendo rotaciones que dejan iguales ambos momentos aunque cambien las medias. |
| [1:18:52](https://www.youtube.com/watch?v=4xDEsLUkdG4&t=4732s) | **Preguntas sobre cantidad de componentes y pesos** | Se discute cómo inferir k a partir del rango de la matriz de medias y por qué en la práctica se usan métodos no paramétricos. |
