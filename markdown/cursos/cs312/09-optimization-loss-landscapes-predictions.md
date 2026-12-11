# Optimization Loss Landscapes Predictions

**CS312 — Deep Learning Alchemy** · Clase 9 de 12 · 23 min · [Ver en YouTube](https://www.youtube.com/watch?v=EIxxGpRHZHQ)

## Resumen

Repaso del Quiz 2 de CS312 con Tatsunori Hashimoto, resolviendo pregunta por pregunta: mode connectivity y weight averaging vs ensemble, intervenciones de learning rate a mitad del entrenamiento (river valley, cooldown, área removida), EMA, edge of stability, sharpness con weight decay y entrenamiento en el top eigenspace del Hessian con Adam.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** linear mode connectivity, weight averaging vs ensemble, river valley, learning rate × weight decay, RMS norm y effective learning rate, cooldown, EMA, área removida del schedule, edge of stability, progressive sharpening, sharpness y reparametrización, Hessian top eigenspace, Adam second-moment normalization

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=EIxxGpRHZHQ) | **Q1a: ensemble, average y best con LR alto** | Se rankean ensemble, weight average y best en las corridas de A3 con learning rate 0.01, donde la corrida más cercana a la barrera cambia el orden. |
| [02:00](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=120s) | **Q1b: forma de la barrera según el fork** | Se razona qué curva es plausible para la brecha entre best y weight average según el punto de bifurcación, descartando las opciones dramáticas. |
| [03:15](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=195s) | **Q2a: subir el learning rate a mitad de run** | Una intervención de LR primero ayuda y luego penaliza, porque el mayor RMS norm baja el effective learning rate y actúa como cooldown implícito (river valley). |
| [06:25](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=385s) | **Q2b: restaurar un learning rate demasiado bajo** | Cuanto más tarde se revierte la perturbación, más afecta el transiente hasta el final, por eso el orden es 20, 40, none, 60. |
| [07:45](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=465s) | **Q3: EMA con learning rate constante** | EMA cierra parte de la brecha con constant LR pero los learning rates siguen siendo altos, y al final el cooldown sigue siendo mejor que EMA. |
| [10:11](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=611s) | **Q4a: dips transitorios y área bajo el schedule** | El overshoot posterior depende del área removida del learning rate schedule, no de la forma del dip. |
| [12:00](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=720s) | **Q4b: revertir cooldown vs rewarm gradual** | El rewarm gradual es mucho peor porque remueve más área en el régimen de LR alto, subtentrenando el modelo. |
| [13:40](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=820s) | **Q5a: edge of stability según N y learning rate** | Mayor learning rate eleva el overshoot de sharpness sobre 2/eta y un dataset más grande demora la caída, dejando la sharpness entre 3 y 6. |
| [16:29](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=989s) | **Q5b: efecto de la profundidad en EoS** | Las redes más profundas alcanzan el edge of stability más rápido por progressive sharpening, aunque está confundido con la velocidad de entrenamiento. |
| [18:05](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=1085s) | **Q6a: weight decay en las RMS norm gains** | Al decaer también las gains, desaparece el juego de reparametrización y la sharpness baja respecto de la asignación (ratio cerca de 0.7). |
| [19:43](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=1183s) | **Q6b: LR × weight decay y sharpness** | Para sharpness lo determinante es el weight decay solo; el producto learning rate × weight decay es un distractor. |
| [20:48](https://www.youtube.com/watch?v=EIxxGpRHZHQ&t=1248s) | **Q7: Adam sobre gradientes proyectados al top eigenspace** | Proyectar gradientes pequeños y ruidosos del top-10 Hessian y pasarlos por Adam amplifica el ruido por la normalización de segundo momento y la loss explota. |
