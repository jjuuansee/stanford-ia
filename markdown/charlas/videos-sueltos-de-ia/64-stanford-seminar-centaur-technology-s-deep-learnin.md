# Stanford Seminar - Centaur Technology's Deep learning Coprocessor

**Videos sueltos de IA** · Clase 64 de 98 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=5Z7cmyYakAw)

## Resumen

Glenn Henry, de Centaur Technology, presenta un coprocesador de deep learning para servidores edge, diseñado para inferencia sin reentrenamiento y optimizado por performance por dólar. Explica las decisiones de arquitectura (SIMD de 4000 bytes, slices, DMA y memoria sin coherencia), el stack de software y los resultados en MLPerf frente a otros chips. Cierra con una sesión de preguntas sobre AVX-512, diseño físico, testing y robustez.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** coprocesador de deep learning, inferencia en edge, SIMD y slices, MACs y eficiencia de utilización, cuantización int8 y bfloat16, convolución y broadcast, DMA y acceso a memoria, AVX-512, pipeline y control de instrucciones, MLPerf (close division), performance por dólar, latencia por imagen

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=5Z7cmyYakAw) | **Presentación de Centaur y del chip** | Glenn Henry presenta la empresa, la demo del chip en una feria y el enfoque en hardware más que en software. |
| [01:45](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=105s) | **Motivación y objetivos de diseño** | Explica por qué construyeron el chip y los tres objetivos clave: flexibilidad, eficiencia y performance por dólar. |
| [04:53](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=293s) | **Coprocesador: ventajas y desafíos** | Describe por qué un coprocesador es casi gratis en costo y pines, y los problemas de power, clock y comunicación que implica. |
| [08:02](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=482s) | **Casos de uso en edge sin reentrenamiento** | Muestra el ejemplo de cien cámaras de seguridad procesadas en un servidor edge y por qué se apunta a modelos que no requieren retraining. |
| [10:39](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=639s) | **Performance por dólar, latencia y tradeoffs** | Justifica priorizar performance por dólar y latencia sobre performance por watt y sobre el rendimiento bruto máximo. |
| [12:19](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=739s) | **Eficiencia de MACs y manipulación de datos** | Explica que el cuello de botella no son los MACs sino el reshaping y empaquetado de arrays, y por eso se diseñó hardware específico para eso. |
| [16:26](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=986s) | **Arquitectura: cores x86, AVX-512 y anillo** | Detalla los ocho cores x86 con AVX-512, los controladores de memoria, la frecuencia de 2,5 GHz y la conexión por anillo. |
| [20:38](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=1238s) | **Conectividad: PCI, DMA y acceso a RAM** | Muestra cómo el coprocesador se expone como dispositivo PCI, cómo se comunica con x86 y cómo los DMA mueven datos en paralelo con el cómputo. |
| [24:25](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=1465s) | **SIMD escalable en slices y pipeline** | Presenta el diseño SIMD de 4000 neuronas dividido en 16 slices con una espina central y el pipeline controlado por una sola instrucción. |
| [33:31](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=2011s) | **Neural data unit y unidad de salida** | Describe la NDU con rotate, broadcast y merge, la MPU con soporte para int8, int16 y bfloat16, y la unidad de salida con activaciones y cuantización. |
| [40:18](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=2418s) | **Implementación física, tamaño y código de convolución** | Habla de los desafíos de layout, el tamaño de unos 11 mm² en 16 nm y muestra un ejemplo de código de un paso de convolución en su lenguaje interno. |
| [48:46](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=2926s) | **Stack de software: TensorFlow, NKL y driver** | Recorre la cadena de software desde TensorFlow y su compilador hasta la biblioteca NKL, el runtime x86 y el driver de Linux. |
| [52:01](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=3121s) | **MLPerf: categorías, modelos y resultados** | Explica el benchmark MLPerf en categoría close, los modelos usados (ResNet, GNMT) y los resultados que Centaur envió. |
| [1:02:07](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=3727s) | **Comparación normalizada y conclusiones** | Compara el rendimiento con procesadores Intel, Nvidia y Qualcomm, normaliza por cores y concluye que el enfoque de coprocesador funciona. |
| [1:06:11](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=3971s) | **Preguntas: AVX-512, clientes y tecnología** | Responde sobre por qué no ampliar AVX-512, qué clientes hay, qué mejoras son posibles y el impacto de pasar a 5 nm. |
| [1:13:13](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=4393s) | **Preguntas: diseño custom, instruction set y exportación** | Aclara qué partes son custom, por qué el instruction set no se expone y qué implicancias tienen las licencias de exportación. |
| [1:17:35](https://www.youtube.com/watch?v=5Z7cmyYakAw&t=4655s) | **Preguntas: entrenamiento, testing y robustez** | Discute si el chip sirve para training, cómo se testeó el hardware y la falta de garantías científicas sobre imágenes adversarias. |
