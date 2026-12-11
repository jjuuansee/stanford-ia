# AI & Cybersecurity: Dan Boneh Interviews Nicolas Carlini

**Artificial Intelligence** · Clase 30 de 58 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=qCBfc8sfAJo)

## Resumen

Dan Boneh entrevista a Nicholas Carlini, investigador de seguridad en IA, sobre ataques y defensas en modelos de machine learning y LLMs. Se recorren ejemplos adversariales, prompt injection, extracción de modelos y datos de entrenamiento, y el impacto de la IA generativa en la programación y la formación profesional.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** adversarial examples, FGSM, transferabilidad, jailbreak, prompt injection, model extraction, distillation, membership inference, differential privacy, data poisoning, filtros de seguridad (classifiers), generación de código y seguridad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qCBfc8sfAJo) | **Presentación del invitado y su trayectoria** | Boneh presenta a Carlini, su trabajo en ataques a sistemas de IA y su paso por Google DeepMind y Anthropic. |
| [01:04](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=64s) | **Historia de los ejemplos adversariales** | Carlini cuenta cómo llegó a la seguridad en IA y cómo el área creció desde unos pocos papers de 2013-2014. |
| [02:38](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=158s) | **Ocultar pesos del modelo y transferabilidad** | Se discute si ocultar los pesos sirve como defensa, dado que los ejemplos adversariales se transfieren entre modelos. |
| [07:18](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=438s) | **Impacto real de los ataques y clasificadores de abuso** | Se analiza si engañar a un clasificador (cat vs guacamole) importa en la práctica, y cómo cambian las amenazas con los LLMs. |
| [08:53](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=533s) | **Jailbreaks y entrenamiento contra respuestas dañinas** | Se explica por qué un LLM rechaza preguntas como fabricar una bomba, cómo se entrena esa negativa y por qué se puede burlar con prompts o sufijos adversariales. |
| [18:08](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=1088s) | **Filtros de entrada y salida basados en modelos** | Se evalúan clasificadores externos (constitutional classifiers) que filtran lo que entra y sale del modelo, y sus límites frente a ataques automatizados. |
| [21:14](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=1274s) | **Envenenamiento de datos para proteger rostros y arte** | Se discute usar ejemplos adversariales para proteger imágenes personales o estilos artísticos frente a entrenamientos no autorizados. |
| [26:22](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=1582s) | **Prompt injection en agentes** | Se explica por qué la inyección de prompts es el principal riesgo para agentes que actúan en nombre del usuario y por qué las soluciones actuales son limitadas. |
| [34:08](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=2048s) | **Carrera en seguridad de IA y demanda laboral** | Se reflexiona sobre si la seguridad de IA es un campo duradero y cuánta demanda de expertos existe en la industria. |
| [36:42](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=2202s) | **Extracción de modelos y destilación** | Se explica cómo consultar un modelo remoto permite reconstruir sus pesos o copiar su comportamiento, y qué es la destilación. |
| [47:00](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=2820s) | **Defensas contra la extracción de modelos** | Se revisan medidas como restringir la API (top-k, logit bias), agregar ruido y limitar la cantidad de bits que salen del modelo. |
| [49:35](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=2975s) | **Extracción de datos de entrenamiento y memorización** | Se muestra cómo un modelo puede revelar datos de entrenamiento privados, cómo influye el tamaño del modelo y qué ofrece differential privacy. |
| [57:18](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=3438s) | **Generación de código con IA y su seguridad** | Se analiza la calidad y seguridad del código generado por LLMs, y el riesgo de que el software funcione pero sea inseguro. |
| [1:05:04](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=3904s) | **Futuro del programador y de la formación en CS** | Se discute si el trabajo pasará de escribir código a auditarlo, qué enseñar en la carrera y por qué sigue valiendo entender cómo funciona la computadora. |
| [1:14:22](https://www.youtube.com/watch?v=qCBfc8sfAJo&t=4462s) | **Consejos finales para quienes entran a la IA** | Carlini aconseja seguir las novedades sin prejuicios y estudiar la seguridad de las tecnologías que la gente realmente usa. |
