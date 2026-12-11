# Offline RL 3 · Lecture 10

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 10 de 16 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=F6APGIAm5fw)

## Resumen

Clase 10 de CS234 (Stanford, 2024) sobre aprendizaje offline por refuerzo: se parte de la pregunta de si se puede superar a imitation learning usando datos históricos. Después se cubre la evaluación de políticas fuera de la política (model-based, fitted Q evaluation, importance sampling) y, por último, la optimización offline con pesimismo ante la incertidumbre y la falta de cobertura de los datos.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Offline RL, Imitation learning, Policy evaluation, Importance sampling, Fitted Q evaluation, Model misspecification, Coverage / overlap, Pesimismo bajo incertidumbre, Confounding oculto, Behavior policy, Concentrability coefficient, BCQ

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=F6APGIAm5fw) | **Repaso de DPO, RLHF y generalización** | Se corrige un quiz sobre DPO y RLHF y se discute cuánto puede superar una política a sus datos de preferencias, con el caso de ChatGPT. |
| [05:05](https://www.youtube.com/watch?v=F6APGIAm5fw&t=305s) | **Motivación: aprender de datos pasados** | Se introduce la idea de aprender de datos históricos generados por humanos o robots y se plantea si se puede superar a la imitation learning. |
| [07:08](https://www.youtube.com/watch?v=F6APGIAm5fw&t=428s) | **Casos: Refraction, salud y educación** | Ejemplos de políticas adaptativas en el juego Refraction de fracciones y en medicina, donde las decisiones humanas dejan margen para mejorar. |
| [15:26](https://www.youtube.com/watch?v=F6APGIAm5fw&t=926s) | **Off-policy, counterfactuals y por qué Q-learning falla** | Se define el problema counterfactual offline, el deadly triad y se muestra con BCQ que los métodos estándar pueden fallar con datos fijos. |
| [19:39](https://www.youtube.com/watch?v=F6APGIAm5fw&t=1179s) | **Evaluación de políticas con modelos y su sesgo** | Se aprende un modelo de dinámica a partir de datos y se muestra que, al mejorar el ajuste del modelo, la política óptima obtenida empeora por misspecification. |
| [31:44](https://www.youtube.com/watch?v=F6APGIAm5fw&t=1904s) | **Fitted Q evaluation y sus garantías** | Se explica la evaluación de Q sin max sobre una política fija, sus garantías teóricas y la necesidad de realizabilidad. |
| [38:25](https://www.youtube.com/watch?v=F6APGIAm5fw&t=2305s) | **Importance sampling: idea y supuestos** | Se deriva importance sampling para estimar valores bajo otra política, con sus supuestos de soporte y ausencia de confounding oculto. |
| [53:33](https://www.youtube.com/watch?v=F6APGIAm5fw&t=3213s) | **Ejercicio de bandits y cobertura parcial** | Se resuelve el check-your-understanding con tres acciones y se discute por qué sin cobertura completa no hay estimador insesgado. |
| [58:51](https://www.youtube.com/watch?v=F6APGIAm5fw&t=3531s) | **Importance sampling en RL y su varianza** | Se extiende importance sampling a trayectorias, se ve que la dinámica se cancela y se discuten per-decision IS y la alta varianza en horizontes largos. |
| [1:04:10](https://www.youtube.com/watch?v=F6APGIAm5fw&t=3850s) | **Extensiones: doubly robust y estados** | Se mencionan variantes como per-decision IS, estimación doubly robust y el uso de distribuciones de estados en lugar de trayectorias. |
| [1:05:42](https://www.youtube.com/watch?v=F6APGIAm5fw&t=3942s) | **Optimización offline y pesimismo** | Se plantea optimizar políticas con datos de cobertura parcial, penalizando estados-acción poco visitados (MBS-PO) y comparando con BCQ y CQL. |
| [1:16:16](https://www.youtube.com/watch?v=F6APGIAm5fw&t=4576s) | **Métodos model-based pesimistas y comparación** | Se comparan enfoques model-based y model-free con pesimismo en D4RL, y el caso de restricciones de rendimiento en simulación de insulina. |
| [1:18:25](https://www.youtube.com/watch?v=F6APGIAm5fw&t=4705s) | **Restricciones de seguridad y cierre de la clase** | Se mencionan políticas con restricciones de rendimiento en un simulador de diabetes aprobado por la FDA y se resumen los objetivos y el próximo tema sobre exploración de datos. |
