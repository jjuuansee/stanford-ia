# Mechanism Design

**CS329H — Machine Learning from Human Preferences (Otoño 2024)** · Clase 4 de 8 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=zkHTbb-0Gns)

## Resumen

Clase de mecanismo de diseño (mechanism design) aplicada a la elicitación de preferencias: se presentan subastas, second price auction, incentive compatibility, individual rationality y el mecanismo de Myerson para maximizar revenue. Hacia el final se muestran aplicaciones con machine learning en bienes digitales (precios de completions de LLMs) y en compensación por labeling de contenido dañino, usando pairwise feedback y second price sobre valores predichos.

**Temas:** [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** mechanism design, second price auction (Vickrey), incentive compatibility, individual rationality, reserve price, virtual values (Myerson), revenue maximization, type de un buyer, regret y online learning, information asymmetry, pairwise feedback, reverse auction

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zkHTbb-0Gns) | **Introducción al mechanism design** | Se presenta el mechanism design como la ciencia de diseñar reglas para que, aun con actores estratégicos, se llegue a un resultado deseable, y su relación con social choice y game theory. |
| [03:47](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=227s) | **Impacto real: subastas, espectro y ads** | Ejemplos de impacto en la práctica, como la subasta de espectro de radio y los ingresos publicitarios de Google y Facebook basados en auctions. |
| [06:58](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=418s) | **Setup: buyers, ítems y preferencias como precios** | Se plantea el ejemplo del café y el cupcake, donde las preferencias se traducen en valores económicos y los buyers tienen incentivo a ser estratégicos; se discute si maximizar revenue es un buen objetivo. |
| [13:49](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=829s) | **Precio fijo, valores no aditivos y bundles** | Se compara el precio fijo con otras opciones y se explica que el valor de un bundle puede no ser la suma de los valores individuales. |
| [18:33](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=1113s) | **Subastas: first price, second price y reserve price** | Se analizan estrategias en una subasta estándar, se introduce la second price auction y el reserve price para mitigar comportamientos adversariales. |
| [25:51](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=1551s) | **Formalización: types, allocation y payments** | Se define formalmente un mecanismo con m ítems y n buyers, el type de cada buyer, la función de allocation, los payments y el revenue. |
| [29:02](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=1742s) | **Incentive compatibility e individual rationality** | Se presentan las dos propiedades centrales que se buscan en un mecanismo: que los buyers declaren su valor verdadero y que no pierdan por participar. |
| [31:08](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=1868s) | **Por qué second price es incentive compatible** | Argumento informal de que ni ofertar por encima ni por debajo del valor verdadero mejora la utility, y que el mecanismo es individualmente racional. |
| [40:42](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=2442s) | **Niveles de IC y mecanismos no IC** | Se distinguen ex-ante, ex-interim y ex-post IC, y se mencionan mecanismos como first price y generalized second price que no son incentive compatible pero se usan igual. |
| [47:01](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=2821s) | **Mecanismo de Myerson para maximizar revenue** | Se explica que second price no maximiza revenue y se presenta el mecanismo de Myerson con virtual values, que mantiene IC y es óptimo para un solo ítem. |
| [54:23](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=3263s) | **Aprendizaje y mecanismos: regret y learning to bid** | Se repasan trabajos que combinan online learning con mecanismos: regret en pricing, learning to bid, prophet y secretary problems, y revealed preferences. |
| [1:00:16](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=3616s) | **Bienes digitales y asimetría de información** | Se plantea el problema de poner precio a completions de modelos generativos cuando el valor no se conoce hasta que el trabajo ya está hecho. |
| [1:08:09](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=4089s) | **Mecanismo con pairwise preferences y second price predicho** | Se propone aprender a predecir valuaciones a partir de pairwise feedback y thumbs up/down, y cobrar el segundo mejor offer predicho. |
| [1:14:57](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=4497s) | **Compensar labeling dañino con reverse auction** | Aplicación del mismo mecanismo para pagar según el daño potencial en el labeling de contenido tóxico, con resultados de regret frente a baselines. |
| [1:20:14](https://www.youtube.com/watch?v=zkHTbb-0Gns&t=4814s) | **Cierre y referencias** | Resumen de las medidas de evaluación (IC, IR, revenue), anuncio de la clase invitada sobre A/B testing y referencias bibliográficas. |
