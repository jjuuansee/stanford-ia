# Lecture 6: AI Project Strategy

**CS230 — Deep Learning (Otoño 2025)** · Clase 6 de 9 · 1 h 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=s6JVGzABKho)

## Resumen

Andrew Ng explica cómo conducir un proyecto de deep learning de forma eficiente, usando como ejemplo un detector de wake word ("Robert, turn on") para una lámpara y, luego, un pipeline de deep researcher. Se muestra cómo iterar rápido, conseguir y aumentar datos, depurar problemas de desbalance y overfitting, y decidir en qué componente enfocarse con error analysis.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** wake word detection, iteración rápida, literatura y expertos, datos desbalanceados, synthetic data, overfitting, distribución train/dev/test, ciclo de debugging, pipeline, error analysis, evals

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=s6JVGzABKho) | **Intro: estrategia y velocidad de desarrollo** | Lo que marca la diferencia de productividad (hasta 10X) es el proceso de desarrollo y las decisiones de qué hacer cuando algo no funciona. |
| [02:46](https://www.youtube.com/watch?v=s6JVGzABKho&t=166s) | **Caso: lámpara activada por voz** | Se plantea una startup que vende un circuito para volver controlables por voz lámparas y otros dispositivos sin Wi-Fi ni cloud. |
| [07:23](https://www.youtube.com/watch?v=s6JVGzABKho&t=443s) | **Cómo encararías el proyecto como CTO** | Los estudiantes proponen ideas (speech-to-text, varios modelos, Siamese network) y Ng subraya que la velocidad pesa más que la arquitectura exacta. |
| [12:45](https://www.youtube.com/watch?v=s6JVGzABKho&t=765s) | **Literatura, open source y expertos** | Conviene hacer una búsqueda amplia hojeando muchos papers, usar código abierto y escribirle a expertos tras hacer el trabajo propio. |
| [17:29](https://www.youtube.com/watch?v=s6JVGzABKho&t=1049s) | **Recolectar datos de wake word** | No existe un dataset de "Robert, turn on", así que se discuten grabar voluntarios con consentimiento y los riesgos del synthetic data frente a datos reales. |
| [25:26](https://www.youtube.com/watch?v=s6JVGzABKho&t=1526s) | **Armar el training set con ventanas de audio** | Se convierten 100 clips en miles de ejemplos binarios con ventanas de 3 segundos, usando solo train y dev set. |
| [30:20](https://www.youtube.com/watch?v=s6JVGzABKho&t=1820s) | **97% de accuracy y datos desbalanceados** | El modelo solo predice 0; se arreglan con duplicar o ponderar positivos, ajustar la loss y extender la ventana positiva. |
| [37:54](https://www.youtube.com/watch?v=s6JVGzABKho&t=2274s) | **Overfitting y distribución train vs dev** | Con 95% en train y 50% en dev se discuten regularización, más datos y por qué train y test pueden tener distintas distribuciones. |
| [41:06](https://www.youtube.com/watch?v=s6JVGzABKho&t=2466s) | **Synthetic data con ruido de fondo** | Se suman waveforms de ruido de fondo con clips limpios de la frase y de otras palabras para evitar un mero detector de actividad de voz. |
| [45:23](https://www.youtube.com/watch?v=s6JVGzABKho&t=2723s) | **Diversidad de datos y capacidad del modelo** | Responde cómo cubrir casos como música de fondo: más datos diversos suelen ayudar si la red tiene capacidad suficiente. |
| [48:02](https://www.youtube.com/watch?v=s6JVGzABKho&t=2882s) | **Desarrollo de ML como debugging iterativo** | Se describe el ciclo diario de entrenar de noche, analizar errores a la mañana y corregir a la tarde, y cómo el tiempo de entrenamiento marca el ritmo. |
| [55:32](https://www.youtube.com/watch?v=s6JVGzABKho&t=3332s) | **Por qué la velocidad es ventaja competitiva** | Un equipo dos veces más lento queda sistemáticamente detrás en performance frente a los competidores en el mercado. |
| [57:41](https://www.youtube.com/watch?v=s6JVGzABKho&t=3461s) | **Pipelines: el deep researcher** | Se presenta un pipeline que genera search terms, consulta un buscador, elige URLs y escribe un reporte con un LLM. |
| [1:02:28](https://www.youtube.com/watch?v=s6JVGzABKho&t=3748s) | **Elegir en qué componente enfocarse** | Hay muchos puntos de falla posibles (términos, buscador, selección de páginas, escritura) y decidir cuál atacar multiplica la productividad. |
| [1:06:08](https://www.youtube.com/watch?v=s6JVGzABKho&t=3968s) | **Error analysis con planilla** | Se revisan manualmente los outputs intermedios de 10 a 100 queries fallidas y se cuantifica en qué etapa están los hot spots. |
| [1:13:06](https://www.youtube.com/watch?v=s6JVGzABKho&t=4386s) | **Beneficio de evals sistemáticas** | Unas horas de error analysis pueden ahorrar semanas o meses de esfuerzo en la dirección equivocada. |
