# Noisy Quadratic Model, Momentum & Weight Decay

**CS312 — Deep Learning Alchemy** · Clase 4 de 12 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=wdjnAOrS7f8)

## Resumen

Clase de optimización en deep learning que usa el noisy quadratic model (NQM) para entender cómo interactúan batch size, momentum y preconditioning, mostrando que sus beneficios aparecen recién con batches grandes. Luego explica por qué crece la norma de los pesos con layer norms, cómo el weight decay controla el effective learning rate, y presenta hyperball como optimizador que proyecta los pesos a una esfera.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** noisy quadratic model, batch size crítico, momentum (overdamped/underdamped), preconditioning, steady-state loss, AdamW y weight decay desacoplado, scale invariance con layer norm, effective learning rate, crecimiento de la norma de los pesos, hyperball, hyperparameter transfer, learning rate schedule

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=wdjnAOrS7f8) | **Por qué importa la optimización** | Se presenta la optimización como pieza central del ML, los avances de SGD a Adam y Muon, y por qué el deep learning ignora gran parte de la teoría convexa clásica. |
| [03:14](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=194s) | **Componentes: learning rate, batch, preconditioner, momentum** | Repaso del SGD básico y de las variaciones clave (learning rate, batch size, preconditioning, momentum con regímenes sub y sobreamortiguados) y cómo se estructura la clase. |
| [10:01](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=601s) | **Preguntas de la clase y AdamW** | Se plantean las preguntas a estudiar (batch, learning rate y normas) y se recuerda la definición de AdamW con momentum, preconditioning y decoupled weight decay. |
| [13:39](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=819s) | **Optimizadores de deep learning vs. optimización clásica** | Se explican las diferencias de prioridades: soluciones aproximadas, coevolución de arquitectura y optimizador, y el bug de convergencia de Adam que en la práctica no importa. |
| [19:19](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=1159s) | **Pensar en comportamiento macroscópico y plan** | Se propone razonar top-down sobre el efecto de los hiperparámetros y se anticipan las dos partes: noisy quadratic model y normas de los pesos. |
| [21:53](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=1313s) | **Definición del noisy quadratic model** | Se construye el NQM como cuadrática diagonalizada con ruido alineado a los ejes, y se muestra por qué predice el critical batch size y la relación lineal entre batch y learning rate. |
| [27:34](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=1654s) | **Dinámica del NQM: steady state y límite de estabilidad** | Cada coordenada converge a un steady-state loss que se intercambia por velocidad de convergencia, y el learning rate máximo 2/h explica los rendimientos decrecientes del batch. |
| [30:39](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=1839s) | **Momentum en el NQM** | Se analizan los regímenes overdamped y underdamped y se muestra que momentum ayuda solo si el learning rate de SGD está limitado, por lo que rinde con batches grandes. |
| [36:24](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=2184s) | **Preguntas sobre momentum y evidencia empírica** | Respuestas sobre estabilidad y por qué el overdamped limita la convergencia, más evidencia en language modeling, CIFAR-10 y GPT-3 de que con batch pequeño SGD casi no pierde. |
| [45:14](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=2714s) | **Preconditioning y límites del NQM** | El mismo trade-off aparece con preconditioning: mejora la convergencia pero empeora el steady state, así que sirve con batches grandes; también se advierte dónde el modelo cuadrático deja de valer. |
| [52:02](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=3122s) | **Preguntas: ruido, batch y learning rate schedules** | Se discute por qué agregar ruido no ayuda, de dónde viene el límite del batch size y cómo los schedules reducen el steady-state error al final del entrenamiento. |
| [54:40](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=3280s) | **Crecimiento de la norma y scale invariance** | Las layer norms vuelven al loss invariante a la escala, los gradientes son tangentes a la esfera y el weight decay equilibra la norma, lo que explica el gráfico del quiz. |
| [59:25](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=3565s) | **Norma y effective learning rate** | Una norma que crece reduce el paso efectivo (learning rate sobre norma al cuadrado), así que se pierde control sobre el learning rate real durante los schedules. |
| [1:02:33](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=3753s) | **Preguntas sobre invarianza y AdamC** | Se aclara qué partes del transformer son invariantes a la norma y se presenta AdamC, que ajusta el weight decay con el learning rate para mantener la norma constante. |
| [1:06:44](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=4004s) | **Weight decay como control del learning rate** | Evidencia histórica y reciente de que en entrenamiento one-pass el weight decay controla el effective learning rate y no la complejidad del modelo. |
| [1:08:53](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=4133s) | **Hyperball: proyectar los pesos a la esfera** | Se presenta hyperball, que normaliza la actualización y proyecta los pesos internos a un radio fijo, con resultados mejores en escala y mejor hyperparameter transfer. |
| [1:16:42](https://www.youtube.com/watch?v=wdjnAOrS7f8&t=4602s) | **Conclusiones sobre ciencia del deep learning** | Resumen: el weight decay controla el effective learning rate, teoría y empírica se complementan, y hace falta buena intuición empírica para desarrollar algoritmos. |
