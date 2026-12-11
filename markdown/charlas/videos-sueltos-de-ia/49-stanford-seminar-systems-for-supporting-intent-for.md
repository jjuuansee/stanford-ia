# Stanford Seminar - Systems for Supporting Intent Formation and Human-AI Communication

**Videos sueltos de IA** · Clase 49 de 98 · 57 min · [Ver en YouTube](https://www.youtube.com/watch?v=Gvf8oQDcLsQ)

## Resumen

La charla de Stanford presenta sistemas que ayudan a las personas a formar y expresar sus intenciones cuando se comunican con una IA, tratando esa comunicación como una conversación con common ground. Usa como caso principal PATAT, una herramienta de codificación temática con reglas basadas en patrones y explicables, y su evaluación con codificadores cualitativos experimentados. También compara resultados con estudios sobre explicaciones, copilotos y evaluación con intenciones fijas.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Formación de intenciones (intent formation), Common ground (Herbert Clark), Análisis temático (thematic analysis), Síntesis de programas (program synthesis), Expresiones regulares sobre partes del habla, Soft match con LLM (neurosimbólico), Transparencia vs. precisión, Teoría de la variación y aprendizaje analógico, Explicaciones inductivas vs. deductivas, Sobreconfianza y dependencia de la IA, Tareas proxy vs. tareas reales, Evaluación con intención fija

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Gvf8oQDcLsQ) | **Origen: asistentes para formar intenciones** | El expositor cuenta su experiencia como TF en una clase masiva de arquitectura de computadoras y por qué quiso que la computadora ayudara a entender las decisiones de diseño de los estudiantes. |
| [02:44](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=164s) | **Ejemplos en salud y estudios con usuarios** | Se mencionan la conversación con pacientes con dolor crónico y un caso de estudio donde el usuario tenía la respuesta pero la interfaz no le permitía escribirla. |
| [04:48](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=288s) | **Comunicación humano-IA como conversación** | Se plantea la IA asistida para formular tareas y completarlas, y se usa el trabajo de Herbert Clark sobre conversación humana para pensar qué cambia al reemplazar al humano por una computadora. |
| [06:22](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=382s) | **Detalles de la interacción: refinamiento y integración** | Se enumeran observaciones de diseño como el refinamiento de la intención al expresarla, las múltiples modalidades, mostrar comandos inferidos, el costo de integración y la evaluación de resultados. |
| [11:30](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=690s) | **PATAT: contexto y herramienta de codificación** | Se presenta PATAT, una herramienta de análisis temático que sintetiza reglas sobre partes del habla y que surge de un trabajo previo con program synthesis y Flash Fill. |
| [13:35](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=815s) | **Análisis temático y estudio formativo inicial** | Se explica que el análisis temático es iterativo y que los temas cambian con cada paso, a partir de un estudio contextual con cinco codificadores experimentados. |
| [16:11](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=971s) | **Transparencia y reglas basadas en patrones** | Se argumenta que, a costa de algo de precisión, los patrones explicables permiten al usuario aprender sobre los datos mejor que una red neuronal opaca. |
| [19:15](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=1155s) | **Interfaz iterativa y clasificador lineal de patrones** | Se muestra la interfaz para renombrar, unir o dividir códigos y el modelo lineal sobre hasta cinco expresiones regulares con explicaciones por ejemplo. |
| [20:50](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=1250s) | **Preguntas sobre el flujo y los ejemplos necesarios** | Se responde a preguntas sobre quién toma la iniciativa, cuántos ejemplos hacen falta (few-shot) y cómo se usan los patrones para agrupar o rankear datos. |
| [25:56](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=1556s) | **Control del soft match y legibilidad** | Se describe cómo el usuario ve y corrige los sinónimos detectados por un LLM, para que la parte neuronal siga siendo entendible. |
| [29:34](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=1774s) | **Evaluación con ocho codificadores** | Se describe el diseño del estudio: ocho codificadores, tres condiciones, dos conjuntos de datos (reseñas y discurso de odio) y una condición base con BERT. |
| [31:08](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=1868s) | **Resultados: utilidad para aprender de los datos** | PATAT fue el preferido para facilitar el aprendizaje humano, y los patrones ayudaron a detectar errores, a ganar confianza y a encontrar casos atípicos, aunque conceptos como atmósfera fueron más difíciles. |
| [34:47](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=2087s) | **Impacto en los temas y divergencia de códigos** | Se discute que es difícil medir si la asistencia mejora o empeora los temas encontrados, ya que sólo muestra que los códigos divergen entre condiciones. |
| [36:51](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=2211s) | **Preguntas sobre exploración y variabilidad** | Se debate si la herramienta amplía la exploración de códigos, cómo se evoluciona un codebook y qué tanto varían los resultados según el analista. |
| [42:34](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=2554s) | **Paralib: ejemplos anotados para comparar librerías** | Se presenta un tech probe que anota ejemplos de código de varias librerías para que los programadores comparen funcionalidades, sintaxis y facilidad de uso. |
| [44:36](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=2676s) | **Teorías de aprendizaje de conceptos** | Se explican la teoría de la variación y el aprendizaje analógico como principios de diseño para mostrar ejemplos paralelos que resalten dimensiones relevantes. |
| [49:10](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=2950s) | **Explicaciones inductivas vs. deductivas** | Un estudio mostró que las preferencias de los usuarios en tareas proxy se invierten en tareas reales con asistencia de IA, lo que advierte sobre basarse en proxies. |
| [51:16](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=3076s) | **Copilot: sobreconfianza y evaluación con intención fija** | Los usuarios de un copiloto de código sobreconfiaban en la IA con tareas fijas, pero validaban más con sus propios proyectos, lo que cuestiona las evaluaciones controladas. |
| [53:21](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=3201s) | **Disponibilidad del sistema y publicación** | Se responde si PATAT estará disponible públicamente y se menciona la posibilidad de integrar sus funciones en frameworks abiertos. |
| [54:25](https://www.youtube.com/watch?v=Gvf8oQDcLsQ&t=3265s) | **Stakes y compromiso del usuario** | Se discute cómo elevar lo que está en juego en los experimentos y cómo la relación social, como compartir algo con un amigo, puede hacer que la dependencia sea más apropiada. |
