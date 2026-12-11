# Stanford Seminar - Crowdsourcing for Machine Learning

**Videos sueltos de IA** · Clase 91 de 98 · 56 min · [Ver en YouTube](https://www.youtube.com/watch?v=Luza51nFG0E)

## Resumen

Charla de Stanford sobre cómo usar crowdsourcing para generar datos de machine learning, separando los requisitos de los datos de entrenamiento de los de evaluación. Presenta métodos basados en teoría de la decisión (POMDP), argumentación entre trabajadores, aprendizaje adaptativo de los anotadores y mejora automática de instrucciones, y cierra con reactive learning e impact sampling para decidir qué datos etiquetar.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Crowdsourcing, Datos de entrenamiento vs. de test, POMDP, Gold questions, Expectation-maximization, Argumentación entre trabajadores, Gated instructions, Distant supervision, VC dimension, Uncertainty sampling, Impact sampling, Reactive learning

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Luza51nFG0E) | **Datos de entrenamiento vs. de test en crowdsourcing** | Se plantea que el dato de test necesita alta precisión, mientras que para entrenamiento importa más el rendimiento final del clasificador. |
| [02:20](https://www.youtube.com/watch?v=Luza51nFG0E&t=140s) | **Workflow iterativo de mejora de captions** | Se describe el workflow de Greg Little, donde los trabajadores mejoran un caption y votan cuál es mejor, y las preguntas abiertas sobre cuántos votos y vueltas hacer. |
| [04:28](https://www.youtube.com/watch?v=Luza51nFG0E&t=268s) | **MDP y POMDP aplicados a crowdsourcing** | Se explican los procesos de decisión de Markov y su versión parcialmente observable, y cómo mapear acciones de workers, observaciones y recompensas a ese modelo. |
| [09:09](https://www.youtube.com/watch?v=Luza51nFG0E&t=549s) | **Resultados del POMDP frente al método de Greg** | El enfoque basado en POMDP logra captions de mayor calidad con alrededor de 30% menos costo laboral, asignando votos de forma más inteligente. |
| [11:12](https://www.youtube.com/watch?v=Luza51nFG0E&t=672s) | **Aprendizaje offline vs. online de los modelos** | Se aclara que los primeros experimentos aprendieron los modelos de probabilidad offline con supervisión, y que el trabajo posterior usa reinforcement learning con expectation maximization en línea. |
| [12:14](https://www.youtube.com/watch?v=Luza51nFG0E&t=734s) | **Gold questions y su calibración** | Se critica el uso de porcentajes fijos de preguntas con respuesta conocida y la dificultad de definir parámetros de filtrado correctos. |
| [14:46](https://www.youtube.com/watch?v=Luza51nFG0E&t=886s) | **Gold questions adaptativas con POMDP** | Se propone decidir dinámicamente si conviene hacer una pregunta de control, una pregunta real o reemplazar al trabajador, modelando su habilidad y diligencia. |
| [17:22](https://www.youtube.com/watch?v=Luza51nFG0E&t=1042s) | **Enseñanza adaptativa de trabajadores** | La política aprendida resulta simple: seguir enseñando y corrigiendo hasta acertar K preguntas seguidas, similar a lo que hace Khan Academy. |
| [19:31](https://www.youtube.com/watch?v=Luza51nFG0E&t=1171s) | **Anotación de relaciones entre oraciones** | Se presenta la tarea de determinar si una oración implica un hecho, como vivir en un lugar, con reglas complejas que hacen difícil obtener etiquetas de calidad. |
| [22:05](https://www.youtube.com/watch?v=Luza51nFG0E&t=1325s) | **Votación vs. argumentación entre trabajadores** | Los resultados con voto mayoritario y EM rondan 59% y 65% de acierto, lo que motiva probar que los trabajadores se discutan entre sí. |
| [22:37](https://www.youtube.com/watch?v=Luza51nFG0E&t=1357s) | **Tareas assess, justify y reconsider** | Se diseñan microtareas donde un trabajador evalúa, justifica su respuesta y luego reconsidera tras ver un contraargumento de otro trabajador. |
| [24:09](https://www.youtube.com/watch?v=Luza51nFG0E&t=1449s) | **Filtrado de trabajadores discerning y resultados** | El primer intento falla, así que solo se habilita la reconsideración a quienes escriben justificaciones complejas (medido con Flesch-Kincaid), lo que sube el acierto de 65% a 84%. |
| [26:15](https://www.youtube.com/watch?v=Luza51nFG0E&t=1575s) | **Justificaciones persuasivas y debate sincrónico** | Se usa RL para encontrar justificaciones más convincentes y se prueba un chat en tiempo real donde los trabajadores debaten argumentos específicos, aunque es más caro. |
| [28:54](https://www.youtube.com/watch?v=Luza51nFG0E&t=1734s) | **Distant supervision combinada con crowdsourcing** | Se propone mezclar datos de distant supervision de baja calidad con una pequeña cantidad de etiquetas humanas, y se analizan trabajos previos que concluyeron que no mejoraba. |
| [31:29](https://www.youtube.com/watch?v=Luza51nFG0E&t=1889s) | **Gated instructions y mejora automática de instrucciones** | Se obliga a los trabajadores a leer y pasar pruebas antes de avanzar, y se describe un meta-workflow donde el solicitante corrige instrucciones según las confusiones detectadas, con el ejemplo de clasificar pájaros. |
| [35:38](https://www.youtube.com/watch?v=Luza51nFG0E&t=2138s) | **Más etiquetas o más datos con presupuesto fijo** | Se simula cuál conviene más: una etiqueta por ejemplo o varias, encontrando que depende del dominio y que con más presupuesto suele convenir más datos. |
| [38:11](https://www.youtube.com/watch?v=Luza51nFG0E&t=2291s) | **Factores que determinan la estrategia de etiquetado** | Se identifican tres factores: la VC dimension del clasificador, la precisión de los trabajadores (más útil relabel si son intermedios) y el presupuesto disponible. |
| [41:21](https://www.youtube.com/watch?v=Luza51nFG0E&t=2481s) | **Reactive learning e impact sampling** | Se propone decidir qué ejemplo volver a etiquetar según el impacto esperado en el clasificador, lo que supera a uncertainty sampling, que cae en bucles infinitos. |
| [43:58](https://www.youtube.com/watch?v=Luza51nFG0E&t=2638s) | **Conclusiones y funciones de utilidad** | Se resume el enfoque de teoría de la decisión con POMDP para cualquier decisión de crowdsourcing y se distinguen dos utilidades: calidad de los datos o calidad del clasificador. |
| [46:06](https://www.youtube.com/watch?v=Luza51nFG0E&t=2766s) | **Preguntas sobre la intuición de impact sampling** | Se responde con la analogía de las campañas electorales: se busca ejemplos cuya etiqueta cambie más el clasificador, ponderados por la probabilidad de que cambien. |
| [48:10](https://www.youtube.com/watch?v=Luza51nFG0E&t=2890s) | **Humanos, nudging e instrucciones como interfaz** | Se discute cómo guiar a expertos sin imponer tareas, y se compara el diseño de tareas de crowdsourcing con el diseño de interfaces, incluyendo casos ambiguos como imágenes dudosas. |
| [52:18](https://www.youtube.com/watch?v=Luza51nFG0E&t=3138s) | **Dependencia de la arquitectura del clasificador** | Se aclara que el beneficio depende de la arquitectura usada y que puede extenderse probando distintos clasificadores durante el proceso. |
| [54:22](https://www.youtube.com/watch?v=Luza51nFG0E&t=3262s) | **Incentivos de trabajadores y etiquetas cambiantes** | Se menciona que los incentivos son una dimensión poco explorada y se cierra la charla con preguntas sobre tareas donde las etiquetas evolucionan con el tiempo. |
