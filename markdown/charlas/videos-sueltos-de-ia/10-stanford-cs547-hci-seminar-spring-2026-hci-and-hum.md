# Stanford CS547 HCI Seminar | Spring 2026 | HCI and Human-Centered AI for Digital Health

**Videos sueltos de IA** · Clase 10 de 98 · 50 min · [Ver en YouTube](https://www.youtube.com/watch?v=Q_UxyEepuQA)

## Resumen

Charla de Stanford CS547 sobre IA centrada en el humano para salud digital, con foco en modelos personalizados que predicen eventos de salud intervenibles a partir de datos de wearables. Se discuten el aprendizaje self-supervised personalizado, los desafíos de HCI (carga del usuario, elección de métricas, umbrales de decisión y sesgos) y el valor del engagement con comunidades y clínicos.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** Personalized machine learning (un modelo por persona), Self-supervised learning personalizado, Foundation models para biosignals, Intervenciones just-in-time, Active learning, Precision vs. sensibilidad y especificidad, Umbral de decisión (decision threshold), Alert fatigue en clínicos, Engagement vs. adherencia, Sesgo algorítmico y métricas de fairness, Confounders en estudios clínicos (medicación en Parkinson), Co-diseño con comunidades

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Q_UxyEepuQA) | **Introducción a IA para salud digital y eventos intervenibles** | Presentación del campo, de los datos de wearables como inputs y de predecir eventos de salud para intervenir a tiempo. |
| [00:42](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=42s) | **Intervenciones just-in-time en consumo de sustancias** | Ejemplo de vaping y craving en adultos jóvenes, donde el momento de la intervención determina su eficacia y adherencia. |
| [02:13](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=133s) | **Predicción de picos de presión y estrés** | Se predicen picos de presión arterial y estrés con datos de Fitbit, enfocándose en eventos accionables más que en valores exactos. |
| [03:48](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=228s) | **Personalized ML: un modelo por persona** | Cada persona tiene su propio modelo entrenado con datos tempranos y evaluado en despliegue posterior, con menos etiquetas que en datos generales. |
| [04:51](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=291s) | **Self-supervised learning y analogía con GPT** | Se explica cómo el preentrenamiento con next-word prediction no requiere etiquetas y permite luego hacer fine-tuning con pocas. |
| [07:26](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=446s) | **Modelos fundacionales personalizados para biosignals** | Se predice la porción faltante de una señal biométrica usando el resto, incluso multimodal, y los resultados muestran mejor desempeño que modelos generales con pocas etiquetas. |
| [10:01](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=601s) | **Fallas por baja adherencia y etiquetado inconsistente** | Caso de enfermeras durante COVID con etiquetas ruidosas e inconsistentes, que muestra que la innovación en AI no resuelve problemas de comportamiento humano. |
| [11:03](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=663s) | **Reducir la carga del usuario con active learning** | Se usan las probabilidades del modelo para pedir calibración solo cuando hay incertidumbre, y se propone un diagrama causal entre timing, carga, receptividad y adherencia. |
| [14:44](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=884s) | **Métricas por defecto de scikit-learn y precision** | Se critica usar precision, recall y F1 sin criterio, y se explica que precision depende de la prevalencia de la población. |
| [21:26](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=1286s) | **Umbral de decisión y tradeoff sensibilidad-especificidad** | Con el mismo modelo, cambiar el umbral de 0.5 a otro valor cambia la sensibilidad y especificidad, con implicancias clínicas distintas. |
| [24:32](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=1472s) | **Caso sepsis en Epic y Apple Watch** | El modelo de sepsis de Epic tuvo baja precision y generó alert fatigue, mientras que Apple priorizó especificidad en su alerta de hipertensión. |
| [29:42](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=1782s) | **Parkinson: co-diseño comunitario y sesgos por dispositivo y mano** | Se describe el trabajo con la comunidad de Parkinson en Hawaii y los hallazgos de peor desempeño en Windows y en zurdos. |
| [33:50](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=2030s) | **Métricas de fairness y qué optimizar** | Se comparan métricas de sesgo (equalized odds, disparate impact) que pueden entrar en conflicto, y se plantea la pregunta de qué optimizar. |
| [35:54](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=2154s) | **Lecciones de clínicos: medicación, asimetría y workflow** | Los clínicos señalaron confounders como la medicación levodopa, la asimetría de síntomas y la necesidad de integrarse al flujo de trabajo en el EHR. |
| [39:33](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=2373s) | **Q&A: responsabilidad legal y regulación FDA** | Se responde sobre implicancias de optimizar sensibilidad o especificidad, la necesidad de aprobación FDA y quién es responsable. |
| [42:08](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=2528s) | **Q&A: limitaciones publicadas y estudios iterativos** | Se discute cómo reportar limitaciones aprendidas después de publicar y por qué los estudios previos funcionan como prototipos. |
| [45:12](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=2712s) | **Q&A: intervenciones cognitivas, chatbots y estándares** | Se mencionan terapias cognitivo-conductuales, LLMs y chatbots, y se plantea la falta de estándares para especificaciones de modelos en empresas privadas. |
| [47:15](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=2835s) | **Estudio de uso de sustancias en Hawaii y contexto cultural** | Se cuenta cómo los participantes nativos hawaianos pidieron cambiar el horario de los pings por la presencia de la familia (pau hana). |
| [48:51](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=2931s) | **Engagement vs. adherencia: cómo medirlos** | Se distingue engagement (uso de la app) de adherencia (seguir la conducta pedida) y cómo se mide cada uno. |
| [49:52](https://www.youtube.com/watch?v=Q_UxyEepuQA&t=2992s) | **Cierre y agradecimientos** | Cierre de la charla con agradecimientos al laboratorio y a las fuentes de financiamiento, y última ronda de preguntas. |
