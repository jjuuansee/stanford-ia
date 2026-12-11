# Stanford Seminar - Training Classifiers with Natural Language Explanations

**Videos sueltos de IA** · Clase 71 de 98 · 25 min · [Ver en YouTube](https://www.youtube.com/watch?v=4cgvIh9DUrg)

## Resumen

Brendan Hancock, estudiante de doctorado de Stanford, presenta Babble Labels, un framework que genera grandes conjuntos de entrenamiento a partir de explicaciones en lenguaje natural que dan las personas expertas, en lugar de etiquetas individuales. El sistema convierte esas explicaciones en labeling functions, las filtra, agrega sus votos sobre datos sin etiquetar y entrena un clasificador final. Según los experimentos, logra la misma calidad con entre 5 y 100 veces menos aportes humanos.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Weak supervision, Labeling functions, Explicaciones en lenguaje natural como supervisión, Semantic parser basado en gramática libre de contexto, Filter bank (filtros semánticos y pragmáticos), Label matrix y agregación de votos, Data programming, Distant supervision, Relation extraction (tarea spouse), Entrenamiento de un clasificador sobre etiquetas probabilísticas, Feature engineering vs. representation learning, Highlighting como alternativa a las explicaciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4cgvIh9DUrg) | **Presentación y cuello de botella en los datos de entrenamiento** | Se presenta el orador y se plantea que, en la práctica, el límite de calidad es conseguir datos de entrenamiento específicos, no encontrar el modelo adecuado. |
| [01:45](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=105s) | **Ejemplo de relation extraction: pareja casada o no** | Se usa como ejemplo corriente una tarea de clasificar si dos personas mencionadas en noticias están casadas, y se muestra que el humano descarta casi todo su razonamiento al dar una sola etiqueta. |
| [02:47](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=167s) | **Explicaciones como heurísticas reutilizables** | Cada explicación que da un usuario funciona como una regla general que puede aplicarse a otros ejemplos, lo que permite obtener etiquetas sin nuevo esfuerzo humano. |
| [03:49](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=229s) | **Idea central y visión general de Babble Labels** | Se define el framework: se recogen heurísticas en lenguaje natural en lugar de etiquetas, y todos sus componentes funcionan sin datos etiquetados. |
| [04:51](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=291s) | **Semantic parser: de explicaciones a labeling functions** | Se describe cómo una gramática simple de reglas y primitivas de Python transforma cada explicación en todas las funciones candidatas que sean válidas, sin buscar la interpretación correcta. |
| [07:27](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=447s) | **Filter bank: filtros semánticos y pragmáticos** | Se explica cómo se descartan funciones que no coinciden con la explicación o que no aportan valor al etiquetar los datos, como las que etiquetan todo igual o son redundantes. |
| [10:35](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=635s) | **Agregación de votos con label matrix y data programming** | Se muestran las funciones sobrevivientes aplicadas a los datos, se compara el voto mayoritario con modelar precisiones y correlaciones mediante data programming. |
| [13:13](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=793s) | **Por qué entrenar un segundo clasificador** | Se justifica, por analogía con distant supervision, que entrenar otro modelo sobre las etiquetas probabilísticas permite capturar señales que las funciones no cubren por su baja cobertura. |
| [15:17](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=917s) | **Datasets y configuración experimental** | Se presentan las tres tareas evaluadas: spouse, disease (químicos y enfermedades) y la identificación de pares de proteína quinasa vinculada al Parkinson. |
| [16:19](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=979s) | **Resultado principal: 5 a 100 veces menos aportes humanos** | Con 30 explicaciones por dominio se iguala la calidad que requeriría entre 5 y 100 veces más etiquetas individuales, y la calidad escala con la cantidad de datos sin etiquetar. |
| [18:24](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=1104s) | **Ablaciones: filter bank y parser perfecto** | El filter bank elimina cerca del 97% de los parses incorrectos sin costo alto, y un parser perfecto no mejora los resultados, lo que indica robustez al ruido. |
| [19:56](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=1196s) | **Parser basado en primitivas reutilizable entre dominios** | Se explica que el parser usa primitivas genéricas que funcionan en cualquier dominio sin reentrenamiento, a diferencia de los parsers semánticos tradicionales. |
| [20:28](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=1228s) | **Limitaciones y costo de recoger explicaciones** | Se reconoce que se pierden conceptos de alto nivel que el parser no conoce, pero explicar lleva solo unas dos veces más que etiquetar, porque la mayor parte del tiempo es comprender el ejemplo. |
| [21:30](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=1290s) | **Trabajo futuro: conceptos de alto nivel con modelos de QA** | Se propone usar modelos de question answering o extracción de información abierta para que el usuario exprese conceptos más abstractos, como que vivir juntos implica estar casados. |
| [22:32](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=1352s) | **Trabajo relacionado: entrenamiento conjunto y highlighting** | Se comparan con un enfoque que entrena parser y clasificador juntos, y con los métodos de highlighting que marcan partes relevantes del input. |
| [24:05](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=1445s) | **Ventajas del lenguaje natural frente al highlighting** | Se argumenta que el lenguaje natural expresa ausencias y condiciones que el highlighting no puede, asigna mejor el crédito y las etiquetas sirven para cualquier modelo futuro. |
| [24:37](https://www.youtube.com/watch?v=4cgvIh9DUrg&t=1477s) | **Conclusiones, código abierto y demo** | Se resume que recoger heurísticas en lugar de etiquetas genera datasets más eficientes, con calidad que depende de los datos sin etiquetar, y se comparte el repositorio y una demo. |
