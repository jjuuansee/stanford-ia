# Attention

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 37 de 63 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=vJYhPL6U3h4)

## Resumen

Christopher Potts presenta los mecanismos de attention aplicados a natural language inference (NLI), empezando por la intuición de alinear suavemente premisa e hipótesis. Explica global attention con un ejemplo numérico de dos dimensiones y word-by-word attention, y los conecta con el self-attention del transformer. Cierra con variantes como local attention, el trabajo de Rocktäschel et al. y memory networks.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** attention, NLI, alineación suave premisa-hipótesis, global attention, word-by-word attention, dot product como scoring, softmax y pesos de atención, vector de contexto, capa de combinación de atención, self-attention del transformer, local attention, memory networks

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=vJYhPL6U3h4) | **Motivación: attention y alineación suave en NLI** | Se presenta la idea de que el modelo necesita conexiones entre premisa e hipótesis, y que attention puede aprender alineaciones suaves. |
| [01:08](https://www.youtube.com/watch?v=vJYhPL6U3h4&t=68s) | **Global attention con RNN encadenada** | Se introduce global attention como el mecanismo más simple y se plantea el ejemplo de la premisa 'every dog danced' y la hipótesis 'some poodle danced'. |
| [02:10](https://www.youtube.com/watch?v=vJYhPL6U3h4&t=130s) | **Scores por dot product, softmax y vector de contexto** | Se calculan similitudes con dot products entre hC y los estados de la premisa, se normalizan con softmax y se arma el vector de contexto como promedio ponderado. |
| [02:40](https://www.youtube.com/watch?v=vJYhPL6U3h4&t=160s) | **Capa de combinación de atención y clasificador** | Se combinan el contexto y hC mediante concatenación o suma con no linealidad para obtener h tilde, que alimenta al clasificador. |
| [03:13](https://www.youtube.com/watch?v=vJYhPL6U3h4&t=193s) | **Ejemplo numérico con vectores de dos dimensiones** | Se recorre paso a paso un caso con vectores de dos dimensiones para ver cómo los dot products, el softmax y las matrices de pesos producen h tilde. |
| [04:50](https://www.youtube.com/watch?v=vJYhPL6U3h4&t=290s) | **Otras funciones de scoring: bilineal y concatenación** | Se mencionan alternativas al dot product, como formas bilineales o concatenar estados con pesos aprendidos, y el amplio espacio de diseño de attention. |
| [05:52](https://www.youtube.com/watch?v=vJYhPL6U3h4&t=352s) | **Word-by-word attention: mecánica paso a paso** | Se explica cómo, al procesar el estado B, el contexto previo se combina con copias del estado y con parámetros aprendidos para generar pesos sobre la premisa. |
| [06:54](https://www.youtube.com/watch?v=vJYhPL6U3h4&t=414s) | **Ventajas de word-by-word frente a global attention** | Como hay muchos más parámetros aprendidos, el modelo puede conectar cada token de la hipótesis con la premisa a lo largo de toda la secuencia. |
| [07:55](https://www.youtube.com/watch?v=vJYhPL6U3h4&t=475s) | **Conexión con el self-attention del transformer** | Se muestra que el mecanismo de dot product del transformer es idéntico al de global attention, pero aplicado de cada estado a todos los demás. |
| [08:58](https://www.youtube.com/watch?v=vJYhPL6U3h4&t=538s) | **Variantes: local attention y trabajo de Rocktäschel et al.** | Se describe local attention, usada en traducción automática, y se recomienda el paper de Rocktäschel et al. como antecedente de word-by-word attention. |
| [09:30](https://www.youtube.com/watch?v=vJYhPL6U3h4&t=570s) | **Attention recurrente y memory networks** | Se propone agregar la representación de attention al estado oculto del paso siguiente y se mencionan memory networks como otra forma de recordar el contexto previo. |
