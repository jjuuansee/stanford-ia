# Contextual Word Representations, Part 10: Wrap-up

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 13 de 50 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=ni3T4vStzBI)

## Resumen

La clase cierra la serie sobre representaciones contextuales en XCS224U. Repasa arquitecturas que no llegaron a verse (Transformer-XL, XLNet y DeBERTa) y cómo XLNet resuelve la limitación de independencia del MLM de BERT. Después discute la importancia de los datos de preentrenamiento y cierra con tendencias: autoregresivos vs. bidireccionales, seq2seq y el auge de modelos más chicos y eficientes.

**Temas:** [Transformers y atención](../../temas/transformers-y-atencion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Transformer-XL, caché de estados y recurrencia, XLNet, modelado de lenguaje autoregresivo, permutaciones de orden de secuencia, DeBERTa, desacople de palabra y posición, BERT y independencia de tokens enmascarados, datos de preentrenamiento, modelos autoregresivos vs. bidireccionales, seq2seq, modelos pequeños y eficientes

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ni3T4vStzBI) | **Introducción y plan de la clase final** | El profesor anuncia que resumirá la serie, mencionará arquitecturas que no alcanzó a ver y mirará hacia el futuro. |
| [00:35](https://www.youtube.com/watch?v=ni3T4vStzBI&t=35s) | **Transformer-XL y contextos largos** | Se explica cómo Transformer-XL cachea segmentos previos y los conecta recurrentemente para manejar secuencias largas. |
| [01:07](https://www.youtube.com/watch?v=ni3T4vStzBI&t=67s) | **XLNet: contexto bidireccional con pérdida autoregresiva** | XLNet muestrea distintos órdenes de la secuencia para combinar contexto bidireccional con un objetivo de modelado autoregresivo. |
| [01:37](https://www.youtube.com/watch?v=ni3T4vStzBI&t=97s) | **DeBERTa y el desacople de palabra y posición** | DeBERTa separa la representación de contenido de la posicional y usa mecanismos de atención distintos para cada parte, para que la posición no domine a la palabra. |
| [02:07](https://www.youtube.com/watch?v=ni3T4vStzBI&t=127s) | **Limitaciones de BERT y el aporte de XLNet** | Se repasan las cuatro limitaciones de BERT, se asocian con RoBERTa, ELECTRA y XLNet, y se explica el supuesto de independencia entre tokens predichos. |
| [03:41](https://www.youtube.com/watch?v=ni3T4vStzBI&t=221s) | **Datos de preentrenamiento y su auditoría** | Se listan corpus de preentrenamiento como The Pile, Wikipedia o Reddit y se propone auditarlos para entender sus sesgos y limitaciones. |
| [04:15](https://www.youtube.com/watch?v=ni3T4vStzBI&t=255s) | **Tendencias: autoregresivos, seq2seq y modelos pequeños** | Se plantea el auge de los modelos autoregresivos, la vigencia de BERT para representar oraciones y la tendencia hacia modelos más chicos y eficientes. |
| [06:20](https://www.youtube.com/watch?v=ni3T4vStzBI&t=380s) | **Invitación a participar en la innovación** | El profesor cierra alentando a los alumnos a contribuir a desarrollar modelos pequeños que sean eficientes y útiles. |
