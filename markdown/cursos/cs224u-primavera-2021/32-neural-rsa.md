# Neural RSA

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 32 de 63 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=aTEX9C2JBsE)

## Resumen

Christopher Potts presenta la sexta parte de la serie sobre Grounded Language Understanding, dedicada a neural RSA, la combinación del Rational Speech Acts model con modelos de machine learning. Explica cómo entrenar un literal speaker y un literal listener neurales y usarlos como base para construir speakers y listeners pragmáticos en la tarea colors in context, y cierra con variantes y trabajos relacionados.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Rational Speech Acts (RSA), Neural RSA, Colors in context, Literal speaker neural, Literal listener neural, Speaker pragmático, Listener pragmático, Normalización por muestreo, Regla de Bayes, Racionalidad acotada, RSA a nivel palabra y carácter, Aprendizaje end-to-end de RSA

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=aTEX9C2JBsE) | **Bienvenida y alcance de neural RSA** | Potts ubica la clase dentro de la serie sobre Grounded Language Understanding y anuncia que combinará RSA con modelos de machine learning. |
| [00:36](https://www.youtube.com/watch?v=aTEX9C2JBsE&t=36s) | **Motivación y limitaciones de RSA clásico** | Se repasan las tareas que se beneficiarían del razonamiento RSA y los obstáculos de escalabilidad, variación en los datos y falta de racionalidad acotada. |
| [02:10](https://www.youtube.com/watch?v=aTEX9C2JBsE&t=130s) | **La tarea colors in context** | Se describen los roles de speaker y listener en el juego de tres parches de color, donde el speaker describe un target y el listener debe identificarlo. |
| [03:13](https://www.youtube.com/watch?v=aTEX9C2JBsE&t=193s) | **Literal speaker y listener neurales** | Los agentes base se entrenan como cajas negras encoder-decoder en lugar de definir a mano una gramática semántica o un lexicón. |
| [04:18](https://www.youtube.com/watch?v=aTEX9C2JBsE&t=258s) | **Speaker pragmático y normalización por muestreo** | El speaker pragmático usa el literal listener, y la suma sobre todos los mensajes se aproxima muestreando utterances del literal speaker. |
| [05:53](https://www.youtube.com/watch?v=aTEX9C2JBsE&t=353s) | **Listener pragmático y combinaciones ponderadas** | Aplicando la regla de Bayes al speaker pragmático se obtiene el listener pragmático, y las mezclas ponderadas con el literal listener dieron los mejores resultados. |
| [06:24](https://www.youtube.com/watch?v=aTEX9C2JBsE&t=384s) | **Trabajos relacionados sobre pragmática y semántica** | Se mencionan extensiones que van desde la composición semántica y el parsing en línea hasta la interacción humano-robot y la traducción. |
| [07:29](https://www.youtube.com/watch?v=aTEX9C2JBsE&t=449s) | **RSA por timestep y aprendizaje end-to-end** | Se presenta RSA aplicado en cada paso de decodificación a nivel palabra o carácter, y luego el aprendizaje end-to-end de RSA como alternativa más ambiciosa al preentrenamiento de agentes base. |
