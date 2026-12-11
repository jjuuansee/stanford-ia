# Analysis Methods for NLU, Part 1: Overview

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 33 de 50 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=5RZDKW1_HS4)

## Resumen

Christopher Potts abre la unidad de métodos de análisis en NLP y plantea que el testing conductual tiene límites para dar garantías sobre el comportamiento de los modelos. Usa un ejemplo de detector de pares e impares para mostrar por qué hay que mirar los mecanismos internos. Después presenta tres familias de métodos estructurales: probing, feature attribution e intervention-based methods, evaluadas con un scorecard.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Behavioral testing, Métodos estructurales, Detector de pares e impares, Caja negra y opacidad, Sistematicidad y composicionalidad, Saturación de benchmarks, Probing, Feature attribution, Integrated gradients, Intervention-based methods, Causal guarantees, Scorecard de métodos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=5RZDKW1_HS4) | **Introducción: de behavioral testing a métodos estructurales** | Potts presenta la unidad y plantea pasar del testing conductual a los métodos estructurales para entender los mecanismos causales de los modelos. |
| [01:07](https://www.youtube.com/watch?v=5RZDKW1_HS4&t=67s) | **Ejemplo del detector de pares e impares** | Se muestran tres modelos que pasan tests conductuales pero fallan en casos no vistos, y se ve que solo al mirar su funcionamiento interno se revela cómo se rompen. |
| [03:15](https://www.youtube.com/watch?v=5RZDKW1_HS4&t=195s) | **Límites de los modelos opacos de NLP** | Los modelos actuales son redes de pesos y activaciones sin símbolos, por lo que sus patrones internos son difíciles de interpretar y el testing solo no alcanza para garantías. |
| [04:49](https://www.youtube.com/watch?v=5RZDKW1_HS4&t=289s) | **Saturación de benchmarks y sistematicidad** | Potts discute si el rápido progreso en benchmarks refleja capacidad real o soluciones frágiles, y retoma la idea de sistematicidad de Fodor y Pylyshyn. |
| [07:27](https://www.youtube.com/watch?v=5RZDKW1_HS4&t=447s) | **Garantías para seguridad y sesgos sociales** | Para certificar seguridad, ausencia de sesgos y usos aprobados hacen falta garantías analíticas sobre los mecanismos causales, que el testing conductual no provee por sí solo. |
| [08:31](https://www.youtube.com/watch?v=5RZDKW1_HS4&t=511s) | **Probing y representaciones internas de BERT** | Tenney et al. mostraron que las capas de BERT codifican información lingüística sistemática como part of speech, dependencias y roles semánticos, aunque el probing no ofrece garantías causales. |
| [10:36](https://www.youtube.com/watch?v=5RZDKW1_HS4&t=636s) | **Feature attribution y gradientes** | Estos métodos usan gradientes para identificar qué neuronas guían el comportamiento del modelo, con caracterizaciones débiles de las representaciones pero algunas garantías causales, como integrated gradients. |
| [11:39](https://www.youtube.com/watch?v=5RZDKW1_HS4&t=699s) | **Intervention-based methods: manipular estados internos** | Potts presenta los métodos de intervención, que modifican estados internos del modelo para estudiar sus efectos en la salida, y adelanta que los verá en una clase posterior. |
| [12:09](https://www.youtube.com/watch?v=5RZDKW1_HS4&t=729s) | **Scorecard: caracterizar, causalidad y mejora** | Se proponen tres objetivos para evaluar los métodos (caracterizar representaciones, dar claims causales y mejorar modelos) y se compara probing, feature attribution e intervenciones según ese criterio. |
| [13:42](https://www.youtube.com/watch?v=5RZDKW1_HS4&t=822s) | **Cierre y plan de las próximas sesiones** | Potts anuncia que las próximas sesiones profundizarán en cada clase de métodos para entender por qué el scorecard queda como queda. |
