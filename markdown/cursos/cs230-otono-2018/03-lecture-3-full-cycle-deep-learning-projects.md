# Lecture 3 - Full-Cycle Deep Learning Projects

**CS230 — Deep Learning (Otoño 2018)** · Clase 3 de 10 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=JUJNGv_sb4Y)

## Resumen

Andrew Ng explica el ciclo completo de un proyecto de machine learning, desde elegir el problema y conseguir datos hasta entrenar, desplegar y mantener el modelo, usando como ejemplo un detector de wake word para dispositivos de voz. Se detiene en criterios para elegir proyectos, la estrategia de recolección de datos, el despliegue en edge o cloud y el problema del cambio de datos con el tiempo.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** ciclo completo de un proyecto de ML, wake word / trigger word detection, iteración del entrenamiento de modelos, split train / dev / test, criterios para elegir un proyecto, recolección de datos rápida y prototipo, registro de experimentos, deployment en edge vs. cloud, voice activity detection (VAD), data shift tras el despliegue, baseline simple con pocos parámetros, QA estadístico para sistemas de ML

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JUJNGv_sb4Y) | **Logística y encuadre de la clase** | Se pide ingresar el SUNetID, se anuncia que las propuestas de proyecto vencen el domingo y se introduce la idea de ver el proyecto como un producto completo. |
| [01:10](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=70s) | **Ciclo completo de un proyecto de ML más allá del modelo** | Se compara construir un modelo con construir un producto de software exitoso y se plantea que hay que pensar en todas las etapas, no solo en la arquitectura de la red. |
| [03:16](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=196s) | **Pasos del proyecto con el ejemplo del wake word** | Se enumeran los pasos típicos (elegir problema, datos etiquetados, diseñar y entrenar, testear, desplegar y mantener) usando un dispositivo de voz activado por palabra clave como ejemplo. |
| [08:36](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=516s) | **Proceso iterativo y división train/dev/test** | Se explica que entrenar modelos es un ciclo de prueba y error donde casi nunca funciona a la primera, y se adelanta la separación de datos en train, dev y test. |
| [09:11](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=551s) | **Elegir proyecto: dispositivo de lámpara con voz** | Se propone como idea un micrófono embebido en lámparas de escritorio para controlarlas por voz sin configurar Wi-Fi, y se analiza su viabilidad de negocio y de diseño. |
| [14:56](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=896s) | **Criterios para elegir un proyecto de deep learning** | Se comparan las ideas de los alumnos con criterios como interés personal, disponibilidad de datos, conocimiento de dominio, utilidad e factibilidad. |
| [26:07](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=1567s) | **Cuántos días invertir en recolectar datos** | Se plantea la pregunta de cuántos días dedicar a juntar datos y cómo hacerlo, y los grupos estiman el tiempo usando una escala tipo Fibonacci. |
| [32:47](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=1967s) | **Recolección de datos rápida y prototipo iterativo** | Se argumenta que conviene recolectar datos en pocos días para entrenar un primer modelo y descubrir qué es difícil (acentos, ruido, reverberación), y recién después usar crowdsourcing. |
| [43:09](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=2589s) | **Literatura y registro de experimentos** | Se recomienda revisar la literatura, aunque todavía no hay un estándar para la detección de wake words, y llevar notas o planillas con los experimentos realizados. |
| [45:52](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=2752s) | **Deployment en edge: cómputo, latencia y privacidad** | Se explica que los modelos grandes no caben en dispositivos de bajo consumo, por lo que se usa un detector de voz simple (VAD) que activa la red grande solo cuando detecta habla. |
| [51:58](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=3118s) | **Discusión: regla simple vs. red pequeña para VAD** | La clase vota entre detectar volumen con un umbral o entrenar una red chica, y se discuten pros y contras de cada opción, como costo, simplicidad y ruido de fondo. |
| [59:15](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=3555s) | **Data shift: el mundo cambia tras el despliegue** | Se explica que los datos de producción difieren de los de entrenamiento (acentos, micrófonos más baratos, ruido) y que por eso el modelo necesita mantenimiento y reentrenamiento. |
| [1:02:22](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=3742s) | **Ejemplos de cambio de datos en producción** | Se dan casos de búsqueda web con palabras nuevas, semáforos distintos entre California y Texas, y la inspección visual de piezas en fábricas que cambian de modelo. |
| [1:05:00](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=3900s) | **Votación VAD y el principio de pocos parámetros** | Se vuelve a votar entre regla y red para el caso de acentos británicos, y se argumenta que los modelos con menos parámetros tienden a generalizar mejor ante cambios de datos. |
| [1:10:53](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=4253s) | **Mantenimiento: cloud vs. edge y feedback de datos** | Se discute qué despliegue facilita el mantenimiento y se concluye que cloud permite enviar actualizaciones y detectar problemas, siempre respetando la privacidad de los usuarios. |
| [1:17:06](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=4626s) | **QA estadístico para sistemas de machine learning** | Se explica que el software de ML se testea con métricas estadísticas (por ejemplo, funciona el 95 % de las veces) y que las empresas están adaptando sus procesos de QA a eso. |
| [1:18:10](https://www.youtube.com/watch?v=JUJNGv_sb4Y&t=4690s) | **Cierre y próximas clases del curso** | Se resume el arco completo de un proyecto de ML y se anuncia que más adelante del trimestre se va a profundizar en estrategia de ML y toma de decisiones. |
