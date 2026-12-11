# Stanford Seminar - Human-Centered Explainable AI: From Algorithms to User Experiences

**Videos sueltos de IA** · Clase 47 de 98 · 58 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZxPV_KVq-tI)

## Resumen

Charla de Q. Vera Liao sobre Explainable AI (XAI) centrada en las personas: cómo navegar la caja de herramientas de algoritmos de explicación, a partir de preguntas de usuarios y casos de diseño. Además, muestra estudios empíricos que revelan riesgos como el over-reliance, y propone explicaciones selectivas y evaluación contextualizada.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Explainable AI (XAI), Over-reliance, Feature importance, Explicaciones contrafactuales, Explicaciones basadas en ejemplos, Modelo de decisión vs. decisión de la tarea, Explicaciones selectivas, Preguntas de usuario como boundary object, Evaluación contextualizada, Procesamiento cognitivo (sistema 1 y 2), Diseño centrado en el usuario, Toolkits de XAI (AIX360, InterpretML)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZxPV_KVq-tI) | **Introducción: explicabilidad como enfoque centrado en personas** | Se define explicabilidad como hacer la IA comprensible para las personas y se presenta el foco en la interacción y el diseño, no solo en el modelo. |
| [03:24](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=204s) | **Panorama de algoritmos XAI y toolkits open source** | Se repasan modelos interpretables, explicaciones post-hoc, globales y locales, feature importance y contrafactuales, junto con toolkits como AIX360 e InterpretML. |
| [06:02](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=362s) | **Metáfora de la caja de herramientas y contribuciones HCI** | Se propone ver los métodos técnicos como una caja de herramientas para practitioners y se organizan las contribuciones HCI en navegar, evaluar y expandir esa caja. |
| [07:34](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=454s) | **Stakeholders, objetivos y preguntas de explicabilidad** | Se describe qué actores necesitan explicaciones (desarrolladores, decision makers, personas afectadas, reguladores) y cómo los objetivos y las preguntas definen la granularidad de las necesidades. |
| [12:21](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=741s) | **Banco de preguntas de usuarios y mapeo a técnicas** | Se presenta el estudio con diseñadores que recopiló más de 50 preguntas agrupadas en nueve categorías, se mapean a técnicas disponibles y se identifican brechas. |
| [15:58](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=958s) | **Proceso de diseño XAI guiado por preguntas (caso Watson Health)** | Se explican los cuatro pasos del proceso de diseño xAI basado en preguntas y se muestra su aplicación con médicos en un sistema de predicción de hospitalizaciones. |
| [18:06](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=1086s) | **Over-reliance en decision support y sus riesgos** | Un experimento muestra que mostrar explicaciones de feature importance puede empeorar el desempeño y aumentar la confianza ciega en el modelo, incluso cuando se equivoca. |
| [22:17](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=1337s) | **Procesamiento cognitivo, engagement y decision boundaries** | Se discuten el sistema 1 y el sistema 2, la falta de engagement cognitivo y la diferencia entre el decision boundary del modelo y el de la tarea. |
| [25:53](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=1553s) | **Cómo las personas hacen override de la IA** | Un estudio con think-aloud compara explicaciones feature-based y example-based, identificando tres caminos de override y la complementariedad del segundo tipo. |
| [34:45](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=2085s) | **Causas raíz de los pitfalls de XAI** | Se atribuyen los problemas a la desconexión entre el output de la IA y los procesos de razonamiento humanos, y a que el desarrollo técnico ignora los casos de uso reales. |
| [35:47](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=2147s) | **Explicaciones selectivas basadas en creencias humanas** | Se propone filtrar explicaciones existentes según relevancia, anomalía y cambiabilidad aprendidas de anotaciones humanas, con el ejemplo de clasificación de sentimiento en reseñas de películas. |
| [41:02](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=2462s) | **Resultados de las explicaciones selectivas** | Las explicaciones selectivas mejoran la comprensión subjetiva, la utilidad percibida y el desempeño, y reducen el over-reliance, según el experimento y un ejemplo concreto. |
| [44:09](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=2649s) | **Evaluación contextualizada según caso de uso** | Se presenta una metodología basada en escenarios para determinar qué criterios de evaluación de explicaciones importan según el caso de uso y sus objetivos. |
| [48:18](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=2898s) | **Lecciones aprendidas del trabajo en la interfaz algoritmo-usuario** | Se resumen cuatro aprendizajes: reencuadrar la técnica con enfoque humano, usar la investigación de forma responsable, expandir la caja de herramientas con diseño y comprometerse con el despliegue. |
| [50:22](https://www.youtube.com/watch?v=ZxPV_KVq-tI&t=3022s) | **Preguntas de la audiencia: costo cognitivo, feedback al modelo y generativos** | Se responden preguntas sobre el costo de leer ejemplos, si conviene usar el feedback humano para mejorar el modelo, cómo aplicar esto a modelos generativos y cómo tratar tareas que las personas no dominan. |
