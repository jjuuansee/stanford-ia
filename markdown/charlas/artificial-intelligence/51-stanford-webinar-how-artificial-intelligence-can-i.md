# Stanford Webinar - How Artificial Intelligence Can Improve Healthcare

**Artificial Intelligence** · Clase 51 de 58 · 53 min · [Ver en YouTube](https://www.youtube.com/watch?v=7rs79MUDId0)

## Resumen

Dr. Nigam Shah, de Stanford, presenta un enfoque de 'pensar más allá del modelo' para aplicar IA en salud: la importancia de los datos fragmentados del paciente, la política de acción, la capacidad limitada y los daños potenciales. Ilustra con ejemplos propios (Advanced Care planning, calibración por subgrupos y curvas de utilidad) y responde preguntas sobre generalización, interoperabilidad, datos faltantes e interpretabilidad.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Patient timeline, Fragmentación de datos clínicos, Política de decisión y umbral de riesgo, Restricción de capacidad y curva de utilidad, Calibración por subgrupos, Fairness y stakeholders, Interpretabilidad ingenieril vs. causal, Trade-off equidad-utilidad (frontera), Advanced Care planning, Imputación de datos faltantes, Ontologías médicas, Generalización y transferibilidad, Interoperabilidad, Deuda técnica oculta en sistemas de ML

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7rs79MUDId0) | **Presentación del orador y enfoque del webinar** | Se presenta a Dr. Shah y se plantea la idea central de 'thinking beyond the model' para usar IA en salud. |
| [00:42](https://www.youtube.com/watch?v=7rs79MUDId0&t=42s) | **Timeline del paciente y fragmentación de datos** | Se describe la historia clínica como una línea de tiempo con múltiples tracks de datos que están dispersos en distintos sistemas. |
| [04:16](https://www.youtube.com/watch?v=7rs79MUDId0&t=256s) | **Caso clínico de Laura: anticoagulación en lupus** | Se usa el caso de una adolescente con lupus y anticuerpos antifosfolípidos para mostrar cómo se construye una cohorte y se estima el riesgo de trombosis. |
| [07:51](https://www.youtube.com/watch?v=7rs79MUDId0&t=471s) | **Decisiones sin evidencia y los tres componentes** | Se señala que la mayoría de las decisiones médicas no tienen base en datos y se separan riesgo, umbral de acción y qué hacer. |
| [11:28](https://www.youtube.com/watch?v=7rs79MUDId0&t=688s) | **Utilidad bajo restricciones de capacidad** | Se presenta un dashboard con curva ROC y curva de utilidad acumulada para mostrar que un buen modelo no sirve si no hay capacidad para actuar. |
| [14:35](https://www.youtube.com/watch?v=7rs79MUDId0&t=875s) | **Equidad: calibración y decisiones de stakeholders** | Se explica que el modelo debe estar calibrado igual para todos los subgrupos y que también importa la alineación de valores de los actores que responden. |
| [16:40](https://www.youtube.com/watch?v=7rs79MUDId0&t=1000s) | **Confiabilidad: interpretabilidad, causalidad y confianza** | Se distinguen la interpretabilidad ingenieril, la causal y la confianza, con ejemplos de asociaciones espurias y el caso de explicaciones que generan confianza excesiva. |
| [21:52](https://www.youtube.com/watch?v=7rs79MUDId0&t=1312s) | **Frontera de trade-off entre equidad y utilidad** | Se muestra un gráfico tipo frontera donde se compara la utilidad de un modelo equitativo con uno que maximiza el beneficio total. |
| [23:25](https://www.youtube.com/watch?v=7rs79MUDId0&t=1405s) | **Proyecto de Advanced Care planning en Stanford** | Se describe el proyecto que identifica pacientes de alto riesgo para conversaciones de planificación anticipada, con equipos capacitados y resultados medidos. |
| [28:36](https://www.youtube.com/watch?v=7rs79MUDId0&t=1716s) | **Adopción de IA por médicos y analogía con el ajedrez** | Se discute cómo los médicos adoptan algoritmos según si reemplazan, aumentan o alertan, y el grado de autonomía que se les da. |
| [31:42](https://www.youtube.com/watch?v=7rs79MUDId0&t=1902s) | **Especialidades con mayor potencial para la IA** | Se comparan áreas como oftalmología, radiología y sepsis, y se señala que el mayor impacto estaría en salud poblacional y operaciones administrativas. |
| [34:22](https://www.youtube.com/watch?v=7rs79MUDId0&t=2062s) | **Manejo de datos faltantes en datos reales** | Se explica que la falta de un dato puede significar que no era necesario, por lo que la imputación estándar puede fallar en medicina. |
| [36:57](https://www.youtube.com/watch?v=7rs79MUDId0&t=2217s) | **Uso de ontologías médicas en pipelines de IA** | Se explica que las ontologías sirven para mapear códigos entre sistemas y para agrupar variables como clases de fármacos. |
| [38:29](https://www.youtube.com/watch?v=7rs79MUDId0&t=2309s) | **Generalización de modelos entre países y sistemas** | Se argumenta que un modelo de readmisión local no tiene por qué generalizar a otro país, a diferencia de modelos basados en fisiología. |
| [40:36](https://www.youtube.com/watch?v=7rs79MUDId0&t=2436s) | **Stakeholders mínimos y dominios no aplicables** | Se proponen como mínimo a quien recibe la predicción, quien recolecta datos y quien construye el modelo, y se sugiere evaluar casos de forma particular. |
| [42:42](https://www.youtube.com/watch?v=7rs79MUDId0&t=2562s) | **Transferibilidad: transferir el proceso, no el modelo** | Se propone compartir las recetas de aprendizaje en lugar del modelo final, para que cada sitio entrene el suyo. |
| [43:43](https://www.youtube.com/watch?v=7rs79MUDId0&t=2623s) | **Recolección de datos y prioridad al dato disponible** | Se sugiere empezar con datos baratos y consistentes para ver si alcanzan, en vez de buscar el universo ideal de datos. |
| [45:17](https://www.youtube.com/watch?v=7rs79MUDId0&t=2717s) | **Interpretabilidad frente a confianza y fairness** | Se argumenta que la interpretabilidad es una muleta y que la confianza, la equidad y la utilidad deben establecerse por otras vías. |
| [46:50](https://www.youtube.com/watch?v=7rs79MUDId0&t=2810s) | **Balance de la IA durante la pandemia de COVID-19** | Se califica el desempeño de la IA en la pandemia como decepcionante, según revisiones sistemáticas de modelos con fallas serias. |
| [48:55](https://www.youtube.com/watch?v=7rs79MUDId0&t=2935s) | **Interoperabilidad como limitante para la IA** | Se explica que la falta de interoperabilidad entre sistemas aumenta los datos faltantes y limita el potencial de la IA en salud. |
| [50:29](https://www.youtube.com/watch?v=7rs79MUDId0&t=3029s) | **Conclusión: el modelo es una parte pequeña del sistema** | Se remarca que la adquisición, limpieza, actualización y flujo de trabajo pesan más que el modelo, y que hay que construir el modelo correcto. |
| [53:06](https://www.youtube.com/watch?v=7rs79MUDId0&t=3186s) | **Cierre y anuncios de programas y cursos** | Se agradece a los participantes y se promocionan el programa de IA en salud y los cursos de machine learning de la institución. |
