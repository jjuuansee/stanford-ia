# Stanford Webinar - AI Safety

**Artificial Intelligence** · Clase 29 de 58 · 51 min · [Ver en YouTube](https://www.youtube.com/watch?v=x0aLBWTBOuQ)

## Resumen

Charla de Sydney Katz (Stanford, laboratorio de Michael Kokanderfer) sobre validación de sistemas de decisión complejos y críticos para la seguridad, incluidos los sistemas de IA. Recorre cuatro familias de técnicas (análisis de fallas, garantías formales, explicabilidad y monitoreo en tiempo de ejecución), la idea de Swiss cheese model y la necesidad de construir un safety case. Cierra con preguntas del público sobre especificaciones, eventos raros, participación humana y validación de modelos.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** Validación de sistemas críticos, Safety case, Swiss cheese model, Análisis de fallas, Importance sampling, Probabilidad de fallo de eventos raros, Garantías formales, Verificación de redes neuronales, Explicabilidad, Mechanistic interpretability, Monitoreo en tiempo de ejecución, Especificación del sistema, Simulación Monte Carlo, Sensitivity analysis

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=x0aLBWTBOuQ) | **Presentación de la expositora y su trabajo** | Se presenta a Sydney Katz, postdoc en el laboratorio de Stanford, y se anticipan los temas de validación de sistemas críticos. |
| [01:11](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=71s) | **Qué son los sistemas complejos de decisión** | Se define un sistema complejo de decisión como cualquiera que procesa mucha información para decidir, y se incluye a la IA dentro de esa categoría. |
| [02:45](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=165s) | **Por qué la validación es crítica y los libros del curso** | Se explica que las fallas en sistemas de salud, aviación o conducción pueden ser catastróficas y se presentan los libros de algoritmos del grupo. |
| [04:48](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=288s) | **Sistema, especificación y algoritmos de validación** | Se definen las entradas de un algoritmo de validación (sistema y especificación) y sus salidas: fallas, garantías, explicaciones y monitoreo. |
| [07:23](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=443s) | **Swiss cheese model: no hay bala de plata** | Se argumenta que cada técnica tiene límites y que hay que apilar varias para construir un safety case. |
| [08:30](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=510s) | **Análisis de fallas y probabilidad de colisión** | Con el ejemplo de evitación de colisiones aéreas se muestra por qué la simulación simple no alcanza para estimar probabilidades de fallo muy bajas. |
| [15:45](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=945s) | **Importance sampling para eventos raros** | Se explica cómo ponderar simulaciones de un entorno sintético para estimar la probabilidad de fallo en el mundo real con el mismo presupuesto. |
| [16:46](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=1006s) | **Garantías formales y sus supuestos** | Se contrastan los métodos black-box de análisis de fallas con las garantías formales, que requieren supuestos y conocimiento interno del sistema. |
| [19:52](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=1192s) | **Ejemplo intuitivo de alcanzabilidad y verificación de redes** | Se ilustra la propagación de conjuntos de estados con un ejemplo simple en el plano y se menciona la verificación de redes neuronales. |
| [23:28](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=1408s) | **Explicabilidad: visualización y mecanismos internos** | Se presentan técnicas de explicación (sensitivity analysis, caracterización de modos de falla) y el ejemplo del taxi de aviones con sombras, junto con mechanistic interpretability. |
| [29:39](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=1779s) | **Monitoreo en tiempo de ejecución como última capa** | Se argumenta que siempre habrá casos no modelados, como ejemplos de vehículos autónomos, y que conviene detectar situaciones inciertas en runtime. |
| [34:20](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=2060s) | **Preguntas: completitud de la especificación** | Se discute cómo saber si una especificación es suficientemente completa y el valor de la análisis de sensibilidad y del conocimiento de dominio. |
| [37:55](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=2275s) | **Aplicabilidad a LLMs y participación de stakeholders** | Se aclara que los métodos de caja negra aplican a cualquier sistema y se describe cómo involucrar a reguladores y usuarios finales en el safety case. |
| [42:06](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=2526s) | **Cuándo un sistema está suficientemente validado** | Se plantea que la decisión final es más de política y de expertos del dominio que de ingeniería, y se discute la validación del propio modelo de simulación. |
| [46:16](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=2776s) | **Eventos raros y optimización para encontrar fallas** | Se explica cómo usar optimización para acercarse progresivamente a escenarios de falla raros y cómo priorizar la cobertura de pruebas. |
| [48:20](https://www.youtube.com/watch?v=x0aLBWTBOuQ&t=2900s) | **Aplicación temprana: entrenamiento con datos sensibles y cierre** | Se responde que la validación es cíclica y debe aplicarse desde el diseño y el entrenamiento, y se cierra con recursos y anuncio de la grabación. |
