# Stanford Seminar - How can you trust machine learning? Carlos Guestrin

**CS521 — AI Safety Seminar** · Clase 5 de 8 · 52 min · [Ver en YouTube](https://www.youtube.com/watch?v=xPLLbueK4NY)

## Resumen

Carlos Guestrin propone tres principios para que la confianza en machine learning sea razonable: clarity (claridad), competence (competencia) y alignment (alineación). Ilustra cada uno con ejemplos como el detector de lobos y husky que en realidad detectaba nieve, las pruebas tipo software de CheckList y los sesgos en datos y traducción automática. El video cierra con preguntas sobre cómo resolver conflictos de valores que no tienen una respuesta única.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Confianza en ML (clarity, competence, alignment), Brecha entre loss y métrica de negocio, Interpretabilidad y modelos black box, LIME, Anchors (condiciones suficientes), Correlación espuria, Perturbaciones semánticamente equivalentes, CheckList: testing de modelos de NLP, Trade-offs multicriterio, Teorema de imposibilidad en fairness, Sesgo en datos y representación, Augmentation vs. replacement

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xPLLbueK4NY) | **Introducción: el mito de la matemática y la confianza** | Se presenta la pregunta de cómo podemos confiar en machine learning y se contrasta la visión de que todo es solo matemática con las decisiones humanas que rodean al modelo. |
| [01:44](https://www.youtube.com/watch?v=xPLLbueK4NY&t=104s) | **Las decisiones humanas en el pipeline de ML** | Se explica que la verdadera complejidad está en definir el problema, preparar datos, elegir el modelo, desplegarlo y evaluarlo, pasos llenos de decisiones humanas. |
| [02:45](https://www.youtube.com/watch?v=xPLLbueK4NY&t=165s) | **Confianza humana: competencia, comunicación y agencia** | Se toman como base los tres componentes de confianza en medicina (competencia técnica, competencia interpersonal y agencia) para pensar la confianza en sistemas de IA. |
| [04:20](https://www.youtube.com/watch?v=xPLLbueK4NY&t=260s) | **Tres principios de confianza y el caso del husky** | Se presentan clarity, competence y alignment, y se usa el caso del detector husky/lobo con 95% de accuracy para discutir si la métrica elegida es la correcta. |
| [07:58](https://www.youtube.com/watch?v=xPLLbueK4NY&t=478s) | **Explicaciones que revelan una correlación espuria** | Las visualizaciones de atribución muestran que el modelo en realidad detectaba nieve en vez de lobos, y la encuesta con 27 sujetos muestra cómo las explicaciones cambian la confianza. |
| [10:00](https://www.youtube.com/watch?v=xPLLbueK4NY&t=600s) | **Interpretabilidad, LIME, anchors y aplicaciones clínicas** | Se compara la precisión de árboles simples con modelos complejos, se describen LIME y anchors como métodos black box, y se menciona el uso de explicaciones para detectar hipoxemia en quirófano. |
| [16:47](https://www.youtube.com/watch?v=xPLLbueK4NY&t=1007s) | **Competencia: evaluación más allá del test set** | Se argumenta que los benchmarks y test sets son un proxy débil del mundo real y que hay que evaluar sistemáticamente como en la ingeniería de software. |
| [18:22](https://www.youtube.com/watch?v=xPLLbueK4NY&t=1102s) | **Perturbaciones naturales y paráfrasis que rompen modelos** | Se muestra que cambios semánticamente equivalentes en preguntas de visual question answering y QA alteran las respuestas, lo que expone problemas de cobertura de datos. |
| [21:31](https://www.youtube.com/watch?v=xPLLbueK4NY&t=1291s) | **CheckList: testing sistemático de modelos de NLP** | Se presenta CheckList con tests de funcionalidad mínima, negación y perturbaciones tipo metamórfico, con fallas de hasta 15, 20 y 34 por ciento en APIs comerciales. |
| [25:38](https://www.youtube.com/watch?v=xPLLbueK4NY&t=1538s) | **Brecha entre loss y métrica de negocio** | Con el ejemplo de Netflix (de rating a binge watching y churn) y el trabajo en Apple, se muestra cómo ajustar la loss function durante el entrenamiento para acercarla a la métrica real. |
| [30:20](https://www.youtube.com/watch?v=xPLLbueK4NY&t=1820s) | **Trade-offs de producto: falsos aceptados y rechazados** | El caso del gesto para activar el asistente en el Apple Watch ilustra por qué los falsos aceptados pesan más que los falsos rechazados y cómo se fijan criterios de producto. |
| [32:54](https://www.youtube.com/watch?v=xPLLbueK4NY&t=1974s) | **Sesgos, valores y representación en datos** | Se revisan recidivismo y el teorema de imposibilidad de fairness, Paw Patrol, las Shirley cards de Kodak y el sesgo de género en traducción automática, para mostrar que cada decisión de diseño expresa valores. |
| [39:18](https://www.youtube.com/watch?v=xPLLbueK4NY&t=2358s) | **Preguntas: capas de principios y conflictos de valores** | En la sesión de preguntas se discute cómo clarity, competence y alignment se construyen en capas, por qué no hay una única respuesta ética y cómo articular perspectivas y stakeholders. |
| [48:38](https://www.youtube.com/watch?v=xPLLbueK4NY&t=2918s) | **Preguntas finales: augmentation, AGI y valores contextuales** | Se plantea privilegiar la IA como herramienta de augmentation sobre el reemplazo, y se discute cómo traducir valores humanos y preferencias contextuales al comportamiento de sistemas como un auto autónomo. |
