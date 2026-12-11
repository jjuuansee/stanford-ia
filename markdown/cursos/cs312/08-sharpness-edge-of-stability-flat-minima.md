# Sharpness, Edge of Stability & Flat Minima

**CS312 — Deep Learning Alchemy** · Clase 8 de 12 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=Om_E0KNlXrE)

## Resumen

Clase final de optimización sobre sharpness y el fenómeno del edge of stability. Se analiza cómo la sharpness se autoestabiliza en 2/eta con gradient descent full batch, usando central flow, y cómo interactúan momentum, batch size y optimizadores adaptativos como RMSProp. Se cierra con el rol de la sharpness en la generalización y con Sharpness-Aware Minimization (SAM).

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** sharpness, edge of stability, umbral 2/eta, autoestabilización, central flow, progressive sharpening, momentum, scalar RMSProp, effective sharpness, preconditioner diagonal, flat minima, Sharpness-Aware Minimization (SAM)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Om_E0KNlXrE) | **Introducción y plan de la clase** | Anuncios de tutorials y panorama de los tres bloques: edge of stability, sharpness con datos limitados y optimización de la sharpness. |
| [02:13](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=133s) | **Intuición clásica del umbral 2/eta** | En una cuadrática el entrenamiento diverge si la sharpness supera 2/eta, así que se esperaría que quede siempre por debajo. |
| [03:49](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=229s) | **Fenómeno empírico: la sharpness se estabiliza** | En redes reales la sharpness supera el umbral, oscila y luego baja, estabilizándose en 2/eta en lugar de explotar. |
| [08:34](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=514s) | **Self-stabilization y expansión de Taylor** | El tercer término de la expansión de Taylor equivale al gradiente de la sharpness y la reduce, explicando la autoestabilización. |
| [11:14](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=674s) | **Gradient flow vs central flow** | El gradient flow falla al cruzar el edge of stability; el central flow promedia las oscilaciones e incluye la regularización de sharpness. |
| [16:34](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=994s) | **Derivación del noise schedule del central flow** | Imponiendo que la sharpness no cambie se despeja el sigma cuadrado y se verifican las predicciones de loss y eigenvalues. |
| [19:10](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=1150s) | **Preguntas y river valley mental model** | Se discute qué predice el central flow, su relación con el river valley y cómo el annealing y el progressive sharpening afectan la sharpness. |
| [30:04](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=1804s) | **Momentum y batch size en el edge of stability** | Con full batch momentum sube el umbral por 1+beta; con mini-batch dominado por ruido lo baja por 1-beta. |
| [36:23](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=2183s) | **Scalar RMSProp y effective sharpness** | Se define la effective sharpness, que se estabiliza en 2 mientras la sharpness real crece, con dos fuerzas de estabilización (beta2 y nu). |
| [43:14](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=2594s) | **Central flow para RMSProp y step size adaptativo** | RMSProp adapta el step size a la curvatura y además regulariza la sharpness, lo que acelera el entrenamiento. |
| [49:27](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=2967s) | **RMSProp completo como preconditioner diagonal** | Se analiza el preconditioner que RMSProp converge a resolver y su relación con usar el Hessian. |
| [55:17](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=3317s) | **Resumen y problemas abiertos** | Limitaciones con cross-entropy, batch size y optimizadores modernos, y misterio de progressive sharpening. |
| [57:28](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=3448s) | **Sharpness y generalización** | Intuición de flat minima, evidencia mixta en estudios empíricos y contraejemplos por reparametrización. |
| [1:02:44](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=3764s) | **Sharpness-Aware Minimization (SAM)** | SAM optimiza la peor loss en un vecindario; funciona bien con label noise, aunque probablemente por otras razones. |
| [1:06:25](https://www.youtube.com/watch?v=Om_E0KNlXrE&t=3985s) | **Flat minima, fine-tuning y cierre** | Sharpness-aware pretraining reduce el forgetting en fine-tuning; cierre sobre lo escurridizo de la sharpness como mental model. |
