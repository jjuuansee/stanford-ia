# Lecture 16

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 16 de 17 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=x-Ca8mvNdPQ)

## Resumen

Clase final del curso CS330 de Stanford sobre frontier research en meta-learning: cómo adaptar modelos ante distribution shift usando solo datos no etiquetados, cómo editar LLMs con ediciones puntuales sin reentrenarlos, y cómo meta-aprender optimizadores genéricos y simetrías de arquitecturas. Cierra con una lista de problemas abiertos y una reflexión sobre avanzar hacia una IA más general.

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** distribution shift, concept drift, adaptive risk minimization, MAML con loss aprendida, distributionally robust optimization, adaptación con datos no etiquetados, model editing, scope de una edición, MEND (editor de gradientes), SERAC (editing semi-paramétrico), optimizador aprendido (VeLO), equivariancia y weight sharing

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=x-Ca8mvNdPQ) | **Logística: poster session, reporte final y soluciones** | Se anuncian las fechas del poster session y del reporte final, y se explica por qué no se publican las soluciones de los homeworks. |
| [01:42](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=102s) | **Agenda: frontera de la investigación en meta-learning** | Se presenta el plan de la clase: adaptación a distribution shift, meta-learning de optimizadores y simetrías, y problemas abiertos. |
| [03:16](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=196s) | **Por qué importa el distribution shift en producción** | El mundo cambia constantemente, los sistemas degradan por concept drift y en la práctica se entrenan de forma continua en vez de quedarse estáticos. |
| [05:24](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=324s) | **Limitaciones del fine-tuning y repaso de domain shift** | El fine-tuning exige datos etiquetados y cómputo, y es una herramienta poco precisa para cambios chicos; se recuerda qué es el domain shift con una variable de dominio. |
| [08:04](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=484s) | **Distributionally robust optimization y su pesimismo** | Optimizar para el peor dominio da robustez pero sacrifica el rendimiento promedio, lo que motiva adaptar con un poco de datos no etiquetados por dominio. |
| [09:42](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=582s) | **Adaptación en test con datos no etiquetados** | Se plantea adaptive risk minimization: meta-aprender la adaptación a partir de un lote no etiquetado, ya sea con un loss aprendido en el inner loop o con un enfoque black-box que usa un contexto. |
| [15:59](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=959s) | **Experimentos: Federated EMNIST y CIFAR-C** | Se comparan accuracy promedio y del peor usuario o corrupción contra ERM, DRO y upweighting, con un ejemplo cualitativo donde el modelo distingue una a minúscula de un 2. |
| [21:55](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=1315s) | **Concept shift en LLMs: conocimiento desactualizado** | Cambia P(y\|x) (por ejemplo, el Reino Unido ya no está en la UE o cambió el primer ministro) y reentrenar o hacer fine-tuning de un LLM es caro, por lo que aparece la idea de model editing. |
| [25:41](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=1541s) | **Scope de las ediciones y formulación como meta-learning** | Se definen ejemplos in-scope, out-of-scope y los casos difíciles, y se explica que un edit dataset enseña a un model editor a aplicar cambios puntuales. |
| [30:26](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=1826s) | **Editar pesos con MEND: transformar el gradiente** | Un editor transforma el gradiente de fine-tuning en una actualización que funciona en un solo paso, y aprovecha que el gradiente de un ejemplo es rank 1 para reducir la dimensionalidad de la entrada. |
| [35:52](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=2152s) | **Editing semi-paramétrico con SERAC** | Se congela el modelo base y se le agrega una memoria de ediciones, un scope classifier y un modelo contrafactual, y se discuten la escalabilidad y alternativas como anteponer la edición al prompt. |
| [43:15](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=2595s) | **Resultados de editing y caso de sentimiento** | Se mide edit success menos drawdown: SERAC se mantiene al crecer el número de ediciones, mientras los métodos que editan pesos se degradan; también se muestra cómo cambiar el sentimiento sobre vacunas. |
| [46:53](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=2813s) | **Meta-learning de optimizadores genéricos: arquitectura y entrenamiento** | Un LSTM genera las MLPs que actualizan cada parámetro, con un meta-objetivo entrenado por evolution strategies, curriculum y millones de tareas, lo que costó unos 4.000 TPU-meses. |
| [54:27](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=3267s) | **VeLO: resultados, out-of-distribution y limitaciones** | Supera a Adam con learning rate tuneado en muchas tareas y también en problemas fuera de distribución como NeRF, pero tiene unas 10x de overhead, falla en modelos grandes y en reinforcement learning. |
| [1:00:45](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=3645s) | **Meta-learning de simetrías en arquitecturas** | Se reparametrizan los pesos como filtros compartidos más una matriz de sharing, y así se recupera la estructura de una convolución 1D a partir de datos con equivariancia traslacional. |
| [1:07:34](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=4054s) | **Problemas abiertos: supuestos, multimodalidad y benchmarks** | Se listan desafíos como generalizar a colas largas, aprender priors entre modalidades, decidir cuándo conviene multitarea, crear benchmarks más amplios y hacer los algoritmos más baratos y teóricamente comprendidos. |
| [1:13:16](https://www.youtube.com/watch?v=x-Ca8mvNdPQ&t=4396s) | **Cierre: hacia una IA más general** | Se compara la especialización de sistemas como AlphaGo y GPT-3 con la generalidad humana, se repasan los temas del curso y se despide la clase. |
