# Overview of Analysis Methods in NLP

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 49 de 63 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=rSO_vOynrEw)

## Resumen

Christopher Potts presenta el primer screencast de la unidad de métodos de análisis en NLP, orientada a mejorar los proyectos finales. Cubre dos familias de evaluación: las behavioral evaluations, con adversarial testing (ejemplos del paper Breaking NLI), y las structural evaluations, con probing y feature attribution mediante Integrated Gradients.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** adversarial testing, Breaking NLI, natural language inference (NLI), robustez sistemática, adversarial training, probing de representaciones, representaciones latentes, BERT (capas), feature attribution, Integrated Gradients, evaluaciones conductuales vs. estructurales, RoBERTa fine-tuned en MultiNLI

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=rSO_vOynrEw) | **Introducción al módulo de métodos de análisis** | Potts presenta la unidad y los cuatro métodos que va a cubrir, orientados a mejorar los proyectos finales. |
| [01:08](https://www.youtube.com/watch?v=rSO_vOynrEw&t=68s) | **Motivaciones para analizar sistemas de NLP** | Se explica que encontrar límites, entender el comportamiento interno y lograr sistemas más robustos son los objetivos principales del análisis. |
| [02:12](https://www.youtube.com/watch?v=rSO_vOynrEw&t=132s) | **Aporte de estos métodos a la sección de análisis** | Estas técnicas sirven como guía concreta para escribir secciones de análisis de papers, que suelen ser abiertas y poco estructuradas. |
| [02:43](https://www.youtube.com/watch?v=rSO_vOynrEw&t=163s) | **Adversarial testing con Breaking NLI** | Se muestran ejemplos de SNLI modificados con cambios léxicos mínimos (negación, champagne vs. wine) que revelan falta de sistematicidad en modelos de inferencia. |
| [03:44](https://www.youtube.com/watch?v=rSO_vOynrEw&t=224s) | **Resultados de modelos previos a los transformers** | Los modelos de 2018 rinden bien en SNLI pero caen fuerte en el test adversarial, salvo WordNet y KIM, que tenían acceso indirecto al recurso léxico usado. |
| [04:15](https://www.youtube.com/watch?v=rSO_vOynrEw&t=255s) | **RoBERTa-MNLI supera el test adversarial** | Un RoBERTa fine-tuned en MultiNLI obtiene más de 90 de F1 en el Breaking NLI sin haber sido diseñado para ello, lo que sugiere un progreso real. |
| [05:16](https://www.youtube.com/watch?v=rSO_vOynrEw&t=316s) | **Adversarial training y datasets adversariales** | Se mencionan datasets grandes construidos con dinámicas adversariales en razonamiento de sentido común, NLI, QA, sentimiento y discurso de odio, útiles para entrenar y evaluar robustez. |
| [05:48](https://www.youtube.com/watch?v=rSO_vOynrEw&t=348s) | **Probing de representaciones internas** | Los probes son modelos supervisados simples entrenados sobre las representaciones internas para detectar qué información codifican latentemente. |
| [06:19](https://www.youtube.com/watch?v=rSO_vOynrEw&t=379s) | **Resultados de probing por capas de BERT** | Las capas bajas codifican información sintáctica y las altas, contenido semántico y discursivo como coreferencia y extracción de relaciones. |
| [06:51](https://www.youtube.com/watch?v=rSO_vOynrEw&t=411s) | **Feature attribution con Integrated Gradients** | Integrated Gradients asigna importancia a cada palabra en la predicción, mostrando cómo las features influyen en la salida del modelo. |
| [07:21](https://www.youtube.com/watch?v=rSO_vOynrEw&t=441s) | **Análisis de un modelo de sentimiento con variaciones** | Con una frase de sentido ambiguo y variantes verbales, el modelo mayormente predice bien, pero cambia a negativo con 'he sells', lo que pone en duda su robustez. |
