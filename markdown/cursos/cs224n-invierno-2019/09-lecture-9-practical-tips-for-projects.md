# Lecture 9 – Practical Tips for Projects

**CS224N — NLP with Deep Learning (Invierno 2019)** · Clase 9 de 22 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=fyqm8fRDgl0)

## Resumen

Clase de Stanford CS224N sobre consejos prácticos para el proyecto final: cómo elegir entre el proyecto default (question answering sobre SQuAD 2.0) y uno custom, cómo armar la propuesta y el milestone, y qué buscar en datos y métricas. También incluye un repaso de GRUs y LSTMs, el problema de los UNKs en traducción automática, BLEU, y pautas para validar modelos y hacer que las redes neuronales aprendan.

**Temas:** [Logística del curso](../../temas/logistica-del-curso.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** Proyecto final default vs. custom, SQuAD 2.0 (preguntas sin respuesta), Propuesta y milestone del proyecto, Baseline con modelo simple, Error analysis, Vanishing gradients en RNNs, GRU vs. LSTM, Conexiones residuales (ResNets), UNKs y vocabulario grande (softmax), BLEU y su brevity penalty, Split train / dev / test, Overfitting y regularización con dropout

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=fyqm8fRDgl0) | **Plan de la clase y participación** | Se presenta el plan de la clase, se explica la política de participación y se invita a completar la encuesta de mitad de cuatrimestre. |
| [04:19](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=259s) | **Opciones de proyecto final y equipos** | Se explican las dos opciones de proyecto final, cómo se arman los equipos y qué se espera según el tamaño del grupo. |
| [07:29](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=449s) | **Proyecto default: question answering con SQuAD 2.0** | Se describe la tarea de question answering sobre SQuAD 2.0, la novedad de las preguntas sin respuesta y el ejemplo de BERT fallando. |
| [11:14](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=674s) | **Cómo elegir entre proyecto default y custom** | Se comparan los perfiles para cada opción, con sus ventajas de guía y de libertad, y se aclara que la mitad de los alumnos suele elegir el default. |
| [14:24](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=864s) | **Assignments 1 a 5 como escalones de aprendizaje** | Se explica que los assignments van dando cada vez menos andamiaje para que aprendas a construir sistemas por tu cuenta. |
| [15:27](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=927s) | **Entregas: propuesta y milestone** | Se detallan la propuesta con lectura de papers y el milestone de mitad de proyecto, con sus fechas y expectativas de avance. |
| [18:35](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=1115s) | **Tipos de proyecto custom y ejemplos previos** | Se distinguen proyectos que parten de un problema o de una idea técnica, y se muestran ejemplos como la reimplementación de DNC, la generación de sonetos, el weight tying y la cuantización. |
| [27:42](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=1662s) | **Dónde buscar ideas y leaderboards** | Se sugieren fuentes para encontrar ideas de proyecto, como papers, Arxiv Sanity y Papers with Code, y se recomienda buscar problemas poco saturados. |
| [32:02](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=1922s) | **Datos y métricas automáticas para el proyecto** | Se explica que el proyecto necesita datos suficientes, una métrica automática que permita backpropagation sobre el objetivo y una parte clara de NLP. |
| [36:51](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=2211s) | **Repaso de GRUs: vanishing gradients y atajos** | Se revisa por qué los gradientes se desvanecen en RNNs simples, cómo la atención crea conexiones de atajo y cómo las compuertas update y reset permiten atajos adaptativos. |
| [44:53](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=2693s) | **LSTM, suma de estados y conexiones residuales** | Se compara el LSTM con el GRU, se explica por qué sumar estados evita el problema del gradiente y se relaciona esta idea con ResNets. |
| [50:45](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=3045s) | **UNKs y el costo del vocabulario grande** | Se explica que el softmax sobre un vocabulario enorme es el cuello de botella de la NMT, por qué aparecen los UNKs y qué técnicas como hierarchical softmax, NCE o copiar palabras ayudan a resolverlo. |
| [59:10](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=3550s) | **Evaluación de traducción automática y BLEU** | Se repasan la evaluación humana, la evaluación downstream y el funcionamiento de BLEU con precisión de n-gramas y brevity penalty, junto con su problema de sobreoptimización. |
| [1:08:03](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=4083s) | **Pasos de un proyecto: baseline, modelo y error analysis** | Se describen los pasos típicos de un proyecto, desde elegir tarea y dataset hasta armar un baseline simple, analizar errores y mejorar el modelo. |
| [1:11:53](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=4313s) | **Splits train, dev y test, y overfitting** | Se explica por qué hay que separar datos de validación y test, cómo el overfitting al dev set invalida los resultados y por qué el test debe usarse muy poco. |
| [1:17:46](https://www.youtube.com/watch?v=fyqm8fRDgl0&t=4666s) | **Cómo hacer que la red aprenda y cierre** | Se dan consejos prácticos como ajustar learning rate e inicialización, empezar con pocos datos y un modelo simple, buscar overfitting controlado y regularizar con dropout, y se cierra la clase anticipando el tema de la siguiente. |
