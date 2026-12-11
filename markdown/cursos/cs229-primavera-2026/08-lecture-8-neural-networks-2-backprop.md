# Lecture 8: Neural Networks 2 (Backprop)

**CS229 — Machine Learning (Primavera 2026)** · Clase 8 de 17 · 1 h 02 min · [Ver en YouTube](https://www.youtube.com/watch?v=ne2ngVAoMG8)

## Resumen

Clase sobre backpropagation (auto-differentiation): cómo calcular el gradiente de la loss respecto de los parámetros en tiempo proporcional al forward pass. Se presenta el teorema general para circuitos diferenciables, se interpreta la chain rule como una función backward local y se derivan los backward concretos para multiplicación de matrices y activaciones.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** backpropagation, auto-differentiation, differentiable circuit, forward pass / backward pass, chain rule, Jacobiano transpuesto, gradiente respecto de parámetros, Hessian-vector product, regla de Hebb (outer product), gradiente rank 1, activaciones element-wise, grafo computacional

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ne2ngVAoMG8) | **Repaso de SGD y motivación de backprop** | Se repasa la loss como promedio de costos por ejemplo y el update de SGD, y se plantea el problema de calcular el gradiente de forma eficiente. |
| [03:54](https://www.youtube.com/watch?v=ne2ngVAoMG8&t=234s) | **Circuitos diferenciables y teorema del gradiente** | Se define un circuito diferenciable de tamaño N y se enuncia que el gradiente de una función escalar se calcula en O(N), igual que el forward pass. |
| [10:48](https://www.youtube.com/watch?v=ne2ngVAoMG8&t=648s) | **Costo del gradiente en redes neuronales** | Se aplica el teorema a deep learning: las operaciones son proporcionales a la cantidad de parámetros, así que forward y backward cuestan lo mismo. |
| [13:02](https://www.youtube.com/watch?v=ne2ngVAoMG8&t=782s) | **Aplicaciones avanzadas: segundo orden y Hessian-vector product** | Se muestra que aplicar el teorema dos veces permite diferenciar a través de pasos de gradiente y calcular productos Hessiana-vector eficientemente. |
| [17:55](https://www.youtube.com/watch?v=ne2ngVAoMG8&t=1075s) | **Chain rule como función backward** | Se reinterpreta la chain rule: dado el gradiente respecto de la salida u, se obtiene el del input z con el Jacobiano transpuesto, sin conocer lo que viene después. |
| [27:13](https://www.youtube.com/watch?v=ne2ngVAoMG8&t=1633s) | **Composición de módulos y backprop secuencial** | Se encadenan varios módulos hacia atrás, cada uno con su propia función backward local, como en los módulos de PyTorch. |
| [33:39](https://www.youtube.com/watch?v=ne2ngVAoMG8&t=2019s) | **Gradientes respecto de parámetros y dependencias** | Se explica cómo calcular el gradiente de los parámetros de cada capa, el orden de cómputo, el paralelismo y la liberación de memoria. |
| [42:30](https://www.youtube.com/watch?v=ne2ngVAoMG8&t=2550s) | **Backward de la multiplicación de matrices** | Se deriva que el backward respecto del input es W transpuesta por el gradiente de la salida. |
| [48:26](https://www.youtube.com/watch?v=ne2ngVAoMG8&t=2906s) | **Gradiente respecto de W y regla de Hebb** | Se deriva que el gradiente de W es el outer product del gradiente de la salida con el input, una matriz de rank 1 por ejemplo. |
| [55:56](https://www.youtube.com/watch?v=ne2ngVAoMG8&t=3356s) | **Backward de activaciones element-wise** | El Jacobiano es diagonal, por lo que el backward es un producto entrada a entrada con la derivada de la activación. |
| [59:02](https://www.youtube.com/watch?v=ne2ngVAoMG8&t=3542s) | **Chequeo de costos y preguntas finales** | Se verifica que el backward cuesta lo mismo que el forward en matrices y activaciones, y se comentan activaciones modernas y gating. |
