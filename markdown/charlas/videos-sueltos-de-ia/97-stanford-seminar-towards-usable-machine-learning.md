# Stanford Seminar - Towards Usable Machine Learning

**Videos sueltos de IA** · Clase 97 de 98 · 1 h 00 min · [Ver en YouTube](https://www.youtube.com/watch?v=-5ipNPUwMZQ)

## Resumen

Selma Mursh (Microsoft Research, grupo CHI) presenta trabajos para que el etiquetado de datos y la depuración de modelos de machine learning sean más usables para las personas. Explica la técnica de structured labeling, que ayuda a organizar y revisar decisiones de etiquetado, y la herramienta Model Tracker, que muestra errores y su severidad en una sola visualización dentro del sistema ICE.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Structured labeling, Evolución del concepto durante el etiquetado, Consistencia de etiquetas, Grupos y tags, Model Tracker, Visualización threshold independent, Matriz de confusión, Precision y recall, Feature engineering, Sistema ICE, Overfitting, Hiperparámetros

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:12](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=12s) | **Presentación y motivación del usable ML** | La oradora se presenta, ubica al grupo CHI en MSR y plantea el objetivo de hacer el machine learning más usable para las personas. |
| [00:43](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=43s) | **Por qué importa el machine learning hoy** | Se explica cómo los modelos transforman datos crudos en información usable y cómo funciona el flujo de aprendizaje supervisado con datos etiquetados. |
| [04:49](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=289s) | **Mejorar algoritmos o mejorar al usuario** | Se contrasta tratar las limitaciones humanas dentro de los algoritmos con diseñar herramientas e interfaces que reduzcan el input humano ruidoso. |
| [05:50](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=350s) | **Structured labeling: el problema del etiquetado** | Se presenta el proyecto de structured labeling y se explica que etiquetar datos no es trivial porque las personas aplican un concepto objetivo que va cambiando. |
| [06:51](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=411s) | **Concepto que evoluciona y consistencia de expertos** | Con el ejemplo de páginas sobre cocina se muestra cómo el criterio cambia al observar datos, y un estudio con nueve expertos revela solo cerca del 80% de consistencia consigo mismos. |
| [10:59](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=659s) | **Grupos y tags para revisar decisiones de etiquetado** | Se explica que crear subgrupos con tags permite recordar, revisar y mover ejemplos en bloque, y así postergar decisiones difíciles. |
| [13:04](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=784s) | **Versión asistida con resúmenes y recomendaciones** | Se describe cómo el sistema genera resúmenes automáticos de los grupos, sugiere dónde ubicar ejemplos similares y muestra vecinos para decidir qué merece esfuerzo de etiquetado. |
| [15:08](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=908s) | **Evaluación de structured labeling con participantes** | Se resume el diseño within-subjects con 100 páginas y varios conceptos, mostrando que la gente crea más grupos y revisa más sus etiquetas, con mayor consistencia. |
| [17:41](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=1061s) | **Costo de tiempo, preferencias y resumen de la técnica** | Se aclara que la técnica tarda más al inicio pero la diferencia baja con el tiempo, que los usuarios la prefieren en general y que la estructura también puede servir como fuente de features. |
| [20:15](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=1215s) | **Model Tracker: métricas resumen insuficientes para depurar** | Se critica que las métricas agregadas indican que hay un problema pero no dónde está, lo que lleva a un enfoque de prueba y error al construir modelos. |
| [23:23](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=1403s) | **Demo de ICE y de la visualización Model Tracker** | Se hace una demo del sistema ICE y se explica cómo cada ejemplo etiquetado aparece como caja ubicada según su score, permitiendo ver errores y su severidad. |
| [29:34](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=1774s) | **Model Tracker frente a matriz de confusión y PR** | Se muestra que la visualización reúne la información de matrices de confusión y curvas precision-recall en todos los thresholds a la vez. |
| [33:12](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=1992s) | **Anotaciones, outliers y correlación de features** | Se describen funciones como anotar ejemplos, marcar outliers y ver la correlación de cada feature con la clase para depurar a nivel de feature. |
| [35:15](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=2115s) | **Extracción de entidades y problemas multiclase** | Se explica que la extracción de entidades se modela como multiclase binarizado, y que Model Tracker se usa cambiando entre visualizaciones por clase. |
| [36:48](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=2208s) | **Despliegue real y discusión sobre frecuencia de uso** | Se reportan seis meses con siete usuarios reales que usaron la herramienta en 35 de 40 sesiones, y se debate si más o menos interacción indica mejor desempeño. |
| [41:32](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=2492s) | **Qué clickean los usuarios y errores según threshold** | Se observa que los usuarios revisan sobre todo los extremos del gráfico, pero también ejemplos correctos o cercanos al umbral, porque los errores dependen del threshold. |
| [43:04](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=2584s) | **Experimento controlado contra sorting y filtrado** | Con 14 participantes arreglando un modelo roto, Model Tracker fue preferido sin perder capacidad de depuración frente a las herramientas tradicionales. |
| [45:10](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=2710s) | **Oportunidades abiertas y rol de HCI** | Se mencionan desafíos como ayudar a crear features, explorar datasets grandes, elegir parámetros y visualizar múltiples clases, y el aporte que puede hacer HCI. |
| [47:44](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=2864s) | **Cierre del grupo CHI y plataforma ICE web** | Se presentan los proyectos del grupo, la futura versión web de ICE y la búsqueda de interns interesados en el área. |
| [48:21](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=2901s) | **Preguntas sobre confianza y layout continuo** | Se discute si las pequeñas diferencias de score en la visualización son interpretables y por qué se eligió un layout continuo. |
| [49:56](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=2996s) | **Uso por no expertos y usuarios finales** | Se responde que ICE está pensado para no expertos, que la herramienta puede enseñar cómo afectan features y labels, y que el enfoque aplica también a recomendadores. |
| [51:28](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=3088s) | **Hiperparámetros y reentrenamiento automático** | Se explica que ICE ajusta parámetros y puede cambiar de algoritmo en segundo plano, con el dilema entre control para expertos y simplicidad para novatos. |
| [53:00](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=3180s) | **Escala de datos, test y overfitting** | Se aclara que ICE maneja cientos o miles de ejemplos, que el split de test puede generar riesgos de overfitting al mirarlo y que se piensa usar cross-validation. |
| [57:10](https://www.youtube.com/watch?v=-5ipNPUwMZQ&t=3430s) | **Recolección de etiquetas para extracción de entidades** | Se describe cómo los usuarios etiquetan tokens de direcciones, cada uno convertido en una caja de Model Tracker, y se usa un CRF detrás de escena. |
