# NLP Methods and Metrics, Part 4: Datasets

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 42 de 50 · 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=zFtA0fjaXPE)

## Resumen

La clase plantea que los datasets son el recurso que sostiene todo el progreso en NLP, pero que muchos benchmarks se saturan rápido y pierden validez por artifacts, sesgos y vacíos. Luego discute tres preguntas centrales (datos naturalistas vs. crowdsourcing, casos adversariales vs. casos comunes, y benchmarks sintéticos vs. naturalistas) y sostiene que conviene combinar ambos enfoques, con ejemplos como DynaSent y MoNLI.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** datasets como instrumento central de NLP, saturación de benchmarks, artifacts y sesgos en datasets, crowdsourcing vs. datos naturalistas, DynaSent, adversarial filtering, adversarial testing y challenge sets, benchmarks sintéticos vs. naturalistas, incógnitas causales en la evaluación, negación en NLI, MoNLI, data sheets

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=zFtA0fjaXPE) | **Datasets como base del progreso en NLP** | Presenta la idea de que los datasets sostienen casi todo el trabajo en NLP, usando la cita de Cousteau y el riesgo de que se conviertan en basura si no se construyen bien. |
| [01:37](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=97s) | **Datasets como telescopios y benchmarks que se saturan** | Retoma la metáfora de Aravind Joshi y muestra el gráfico de benchmarks que se saturan cada vez más rápido sin que los sistemas sean realmente superhumanos. |
| [03:12](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=192s) | **Limitaciones de Penn Treebank, SNLI, SQuAD e ImageNet** | Recorre cómo cada dataset recibió críticas por errores, artifacts, sesgos y vacíos, y cómo la popularidad atrae más papers que los señalan. |
| [05:15](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=315s) | **Tres preguntas guía sobre datasets** | Anticipa las tres preguntas centrales (naturalistas vs. crowdsourcing, adversariales vs. casos comunes, sintéticos vs. naturalistas) y la respuesta de que en cada caso conviene usar ambos. |
| [06:18](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=378s) | **Naturalistas vs. crowdsourcing y el caso DynaSent** | Compara abundancia, autenticidad y riesgos de ambos tipos de datos, y muestra que la condición de edición en DynaSent dio más naturalidad, longitud y vocabulario que escribir desde cero. |
| [10:28](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=628s) | **Adversarial vs. casos comunes: crítica de Bowman y Dahl** | Discute el argumento de Bowman y Dahl 2021 contra el filtrado adversarial y defiende incluir tanto casos adversariales como casos típicos en train, dev y test. |
| [13:04](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=784s) | **Cobertura de casos difíciles en sentiment** | Argumenta que un benchmark masivo no cubre todos los fenómenos difíciles, como cambios de perspectiva, lenguaje no literal y creatividad léxica, y que hace falta introducir adversarialidad sin filtrarla. |
| [15:09](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=909s) | **Lecciones del adversarial testing y autoevaluación** | Resume que los sistemas encuentran soluciones no sistemáticas, que entrenar con ejemplos adversariales no empeora el caso general, y que conviene ser el propio adversario antes del despliegue. |
| [16:44](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=1004s) | **Sintéticos vs. naturalistas: dos incógnitas causales** | Explica por qué los datasets naturalistas introducen dos incógnitas (los datos y el modelo) que dificultan atribuir causas a un resultado, y cómo los sintéticos permiten controlar una de ellas. |
| [18:16](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=1096s) | **Negación en NLI y el benchmark MoNLI** | Muestra que BERT ignora la negación en MoNLI y que un fine-tuning leve con ejemplos negados mejora mucho su rendimiento, lo que indica un problema de cobertura de datos y no de capacidad del modelo. |
| [20:51](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=1251s) | **Lecciones analíticas de los benchmarks sintéticos** | Concluye que combinar un benchmark sintético controlado con datos naturalistas permite aprendizajes causales concretos sobre el modelo, cerrando así las tres preguntas. |
| [21:21](https://www.youtube.com/watch?v=zFtA0fjaXPE&t=1281s) | **Otras cuestiones: data sheets, multilingüismo y sesgos** | Menciona otras preguntas abiertas: data sheets para documentar usos y límites, cobertura de lenguas más allá del inglés, poder estadístico y los sesgos sociales embebidos en los datos. |
