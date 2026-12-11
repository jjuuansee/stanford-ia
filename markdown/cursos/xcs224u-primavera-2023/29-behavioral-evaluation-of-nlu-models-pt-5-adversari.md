# Behavioral Evaluation of NLU Models, Pt 5: Adversarial Testing

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 29 de 50 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=486mTOQnhgU)

## Resumen

La clase presenta casos históricos de testing adversarial en NLU: SQuAD, con los distractores de Jia y Liang, y NLI, con Breaking NLI de Glockner et al. y el benchmark de Naik et al. Muestra cómo los leaderboards pueden exagerar el progreso y qué lecciones dejan estos adversarios sobre overfitting, sistematicidad y diagnóstico de fallas.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Transformers y atención](../../temas/transformers-y-atencion.md)

**Conceptos:** testing adversarial, SQuAD y exact match, oraciones distractoras (Jia y Liang, 2017), reentrenamiento con datos adversariales, overfitting al benchmark, leaderboards y rankings, SNLI y MultiNLI, Breaking NLI (Glockner et al., 2018), sistematicidad y composicionalidad, RoBERTa fine-tuned en MultiNLI, inoculación por fine-tuning, dataset artifacts vs. model weaknesses

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=486mTOQnhgU) | **Introducción al testing adversarial en NLU** | Se retoma la unidad de testing conductual y se justifica por qué conviene mirar casos adversariales recientes con una perspectiva histórica. |
| [00:35](https://www.youtube.com/watch?v=486mTOQnhgU&t=35s) | **Leaderboard de SQuAD y la comparación con humanos** | Se muestra que los sistemas superan al rendimiento humano (~87% exact match) en SQuAD, lo que genera titulares engañosos sobre la comprensión lectora de las máquinas. |
| [01:41](https://www.youtube.com/watch?v=486mTOQnhgU&t=101s) | **Adversario de Jia y Liang con oraciones distractoras** | Se agregan o anteponen oraciones falsas a los pasajes de SQuAD, los modelos se distraen y responden 'Leland Stanford', y reentrenar con esos datos solo cubre el adversario puntual. |
| [03:46](https://www.youtube.com/watch?v=486mTOQnhgU&t=226s) | **Ranking desordenado en el leaderboard adversarial** | El ranking original se reordena por completo bajo el adversario, sin correlación entre rendimiento original y adversarial, lo que sugiere overfitting al problema original; también se plantea que faltan datos sobre transformers. |
| [04:49](https://www.youtube.com/watch?v=486mTOQnhgU&t=289s) | **Progreso en NLI: SNLI y MultiNLI** | En SNLI los sistemas publicados superan al rendimiento humano con una tendencia casi monótona, mientras que MultiNLI en Kaggle muestra más oscilación por la competencia sin comunicación entre participantes. |
| [06:52](https://www.youtube.com/watch?v=486mTOQnhgU&t=412s) | **Breaking NLI: sinónimos y relaciones léxicas** | Glockner et al. reemplazan palabras como 'sad' por 'unhappy' o 'wine' por 'champagne', y los sistemas cambian sus predicciones de entailment a contradiction o neutral, revelando fallas en sistematicidad y lexicón. |
| [08:58](https://www.youtube.com/watch?v=486mTOQnhgU&t=538s) | **Resultados de Glockner et al. y modelos pre-transformer** | Los modelos del mejor desempeño en SNLI caen fuerte en el nuevo test set, y se señala que eran RNN con atención, justo antes de la era de los transformers. |
| [10:01](https://www.youtube.com/watch?v=486mTOQnhgU&t=601s) | **RoBERTa resuelve el adversario de Glockner** | Un RoBERTa fine-tuned en MultiNLI obtiene F1 muy altos en el challenge set de Glockner, incluso con cambio de dominio, lo que aparece como un caso de progreso real. |
| [11:02](https://www.youtube.com/watch?v=486mTOQnhgU&t=662s) | **Benchmark de Naik et al. y sus categorías** | Se presenta un benchmark adversarial más grande con categorías como antónimos, numéricos, solapamiento de palabras, negación y ruido agregado al final de los ejemplos, donde los sistemas fallan casi en todos los splits. |
| [12:38](https://www.youtube.com/watch?v=486mTOQnhgU&t=758s) | **Diagnóstico: weakness, artifact o dataset weakness** | Desde el paper de inoculación por fine-tuning, las mismas categorías de Naik et al. se leen de tres formas distintas, y esto muestra que las herramientas permiten entender mejor por qué fallan los modelos. |
