# Lecture 18 - GNNs in Computational Biology

**CS224W — Machine Learning with Graphs** · Clase 57 de 60 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=_hy9AgZXhbQ)

## Resumen

Marinka Zitnik presenta aplicaciones de redes neuronales de grafos (GNNs) en biología y medicina, partiendo de la idea de que los efectos de fármacos y enfermedades se propagan por redes biológicas. Recorre tres casos: predicción de efectos adversos de combinaciones de fármacos (Decagon), clasificación de subgrafos para diagnóstico de enfermedades (SubGNN) y repurposing de fármacos para COVID-19 con meta-learning few-shot (G-Meta).

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Graph neural networks (GNNs), Hipótesis de la localidad (local hypothesis), Redes de interacción proteína-proteína (PPI), Polifarmacia y efectos adversos, Grafo multirelacional, Factorización tensorial para predicción de enlaces, Embeddings de subgrafos, Message passing jerárquico por canales, Few-shot learning, Meta-learning, Drug repurposing, AUROC y validación experimental

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_hy9AgZXhbQ) | **Introducción: biología como sistema interconectado** | Se presenta el interés en GNNs para biología y se argumenta que los efectos biológicos son fenómenos de red a distintas escalas. |
| [02:45](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=165s) | **Hipótesis de la localidad en redes de proteínas** | Se explica que proteínas asociadas a la misma enfermedad tienden a agruparse en vecindarios de la red de interacción, lo que permite encontrar nuevos candidatos. |
| [07:02](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=422s) | **Desafíos de las redes biológicas: heterogeneidad, ruido e incompletitud** | Se describen tres problemas: construir grafos a partir de datos heterogéneos, integrar fuentes diversas y tratar datos ruidosos e incompletos. |
| [09:08](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=548s) | **Polifarmacia y efectos adversos de combinaciones de fármacos** | Se define el problema de polifarmacia, su riesgo de efectos adversos no lineales y la explosión combinatoria de posibles combinaciones. |
| [13:55](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=835s) | **Decagon: grafo multimodal y encoder relacional** | Se describe el grafo de fármacos y proteínas con aristas de distinto tipo y la arquitectura de message passing por tipo de arista. |
| [22:24](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=1344s) | **Decodificador, dataset y comparación con baselines** | Se explica la decodificación por factorización tensorial, el dataset de FDA con millones de aristas y la comparación con RESCAL, factorización multirelacional y node2vec. |
| [26:09](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=1569s) | **Diagnóstico de enfermedades a partir de fenotipos** | Se plantea el diagnóstico como clasificación de subgrafos de fenotipos dentro de una red de fenotipos humanos. |
| [29:16](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=1756s) | **SubGNN: motivación y message passing en tres canales** | Se introduce SubGNN para aprender embeddings de subgrafos de tamaño variable usando anchor patches y canales de posición, vecindario y estructura. |
| [39:22](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=2362s) | **Experimentos sintéticos y datasets de fenotipos HPO** | Se validan los canales en datasets sintéticos con etiquetas de densidad y otras métricas, y luego se muestran resultados en HPO-METAB y HPO-NEURO. |
| [42:41](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=2561s) | **Eficacia de fármacos y repurposing para COVID-19** | Se contrasta la seguridad con la eficacia como endpoint clave y se motiva el repurposing de fármacos ante una pandemia. |
| [45:22](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=2722s) | **Repurposing como predicción de enlaces con pocos datos** | Se formula el repurposing como predicción de enlaces entre fármacos y enfermedades, con el desafío de enfermedades nuevas que casi no tienen etiquetas. |
| [48:29](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=2909s) | **Meta-learning y few-shot learning** | Se explican los conceptos de meta-learning, tareas como datasets pequeños y la notación k-shot n-class. |
| [52:49](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=3169s) | **G-Meta: subgrafos locales para transferir conocimiento** | Se presenta G-Meta, que usa subgrafos alrededor de nodos etiquetados para transferir conocimiento entre tareas aprovechando estructura local y propagación de etiquetas. |
| [57:35](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=3455s) | **Construcción del dataset para COVID-19** | Se describe cómo se representa COVID-19 como 332 proteínas humanas de interacción viral, junto con la red PPI humana y los módulos de fármacos. |
| [1:00:19](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=3619s) | **Ranking de fármacos, AUROC y validación de laboratorio** | Se muestran el ranking de fármacos por cercanía en el espacio de embeddings, la evaluación con AUROC y la validación experimental con virólogos. |
| [1:05:42](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=3942s) | **Resumen de la clase** | Se recapitulan las aplicaciones de GNNs en combinaciones de fármacos, diagnóstico y terapias para enfermedades emergentes. |
| [1:06:16](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=3976s) | **Preguntas: desafíos y adopción clínica de GNNs** | Se discuten problemas abiertos en biomedicina, el diagnóstico de enfermedades raras, la falta de adopción clínica de modelos de grafos y la necesidad de explicabilidad. |
| [1:13:11](https://www.youtube.com/watch?v=_hy9AgZXhbQ&t=4391s) | **Preguntas técnicas: grafos, features y comparación bayesiana** | Se responde por qué los grafos son esenciales en biología, qué features se usaron para fármacos y proteínas, y cómo G-Meta podría compararse con modelos bayesianos. |
