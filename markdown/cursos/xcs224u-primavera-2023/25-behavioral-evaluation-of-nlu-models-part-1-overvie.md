# Behavioral Evaluation of NLU Models, Part 1: Overview

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 25 de 50 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=l_w05N0QGLk)

## Resumen

El video abre la unidad de evaluación conductual de modelos de NLU, que mide si el modelo produce la salida correcta para una entrada sin mirar cómo lo hace por dentro. Recorre los tipos de evaluación (IID, exploratoria, challenge y de seguridad), critica la evaluación estándar por su optimismo y termina con ejemplos históricos de tests adversariales como Turing, Winograd y Levesque.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** evaluación conductual (input/output), evaluación IID, evaluación exploratoria e hipotética, challenge data sets, evaluación de seguridad (inputs fuera de distribución), evaluación estructural: probing y atribución causal, test set y capacidad de generalización, evaluación adversarial con nuevo test set, test de Turing, Winograd schemas, Levesque: crocodile steeplechase y foiling cheap tricks

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=l_w05N0QGLk) | **Introducción a la evaluación conductual de NLU** | Se presenta la unidad y se distingue la evaluación conductual, basada solo en input/output, de la estructural que se verá en la próxima unidad. |
| [00:38](https://www.youtube.com/watch?v=l_w05N0QGLk&t=38s) | **Evaluación IID, exploratoria y challenge data sets** | Se describen las evaluaciones IID y cómo se sale de ese supuesto con sondas exploratorias, preguntas hipotéticas y challenge sets diseñados para hacer fallar al modelo. |
| [02:44](https://www.youtube.com/watch?v=l_w05N0QGLk&t=164s) | **Evaluaciones de seguridad y contraste con las estructurales** | Se llega a las evaluaciones orientadas a seguridad con inputs inusuales para detectar toxicidad y se contrasta con las evaluaciones estructurales (probing, atribución, intervenciones). |
| [04:18](https://www.youtube.com/watch?v=l_w05N0QGLk&t=258s) | **Pasos de la evaluación estándar y su optimismo** | Se explica el procedimiento estándar de un único proceso de datos, split train/test y accuracy, y por qué da una falsa sensación de generalización al desplegar. |
| [05:51](https://www.youtube.com/watch?v=l_w05N0QGLk&t=351s) | **Evaluación adversarial con un nuevo test set** | Se propone agregar un test set nuevo y difícil, creado después del desarrollo, para estimar mejor la capacidad de generalización y simular el uso real. |
| [07:54](https://www.youtube.com/watch?v=l_w05N0QGLk&t=474s) | **Límites del behavioral testing y equipos diversos** | Se aclara que la evaluación nunca da garantías completas, pero que con equipos diversos que pongan a prueba el modelo se puede acercar a ese ideal. |
| [08:24](https://www.youtube.com/watch?v=l_w05N0QGLk&t=504s) | **El test de Turing como primera prueba adversarial** | Se presenta el test de Turing como antecedente adversarial, donde una persona intenta distinguir a una máquina que busca engañarla mediante interacción lingüística. |
| [08:55](https://www.youtube.com/watch?v=l_w05N0QGLk&t=535s) | **Winograd schemas y comprensión del mundo** | Se introducen los Winograd schemas como pares mínimos que exigen razonamiento físico y social para resolver el referente correcto. |
| [10:29](https://www.youtube.com/watch?v=l_w05N0QGLk&t=629s) | **Winograd sociales y roles de las personas** | Se muestra un ejemplo de Winograd basado en roles y normas sociales, donde el modelo necesita entender los estereotipos y el contexto para responder bien. |
| [10:59](https://www.youtube.com/watch?v=l_w05N0QGLk&t=659s) | **Levesque y el problema de los cheap tricks** | Se analiza la propuesta de Levesque con preguntas como el cocodrilo en la steeplechase y la idea de diseñar preguntas donde los trucos baratos no alcancen. |
| [12:02](https://www.youtube.com/watch?v=l_w05N0QGLk&t=722s) | **Conclusión: construir datasets adversariales para revelar soluciones** | Se concluye que la tradición de Levesque invita a construir datasets adversariales que muestren qué soluciones encontraron realmente los modelos. |
