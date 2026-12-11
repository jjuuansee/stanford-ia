# Stanford Seminar -  Dataflow for convergence of AI and HPC - GroqChip!

**Videos sueltos de IA** · Clase 56 de 98 · 1 h 45 min · [Ver en YouTube](https://www.youtube.com/watch?v=kPUxl00xys4)

## Resumen

Charla de Dennis Abts, arquitecto jefe de Groq, sobre el procesador Tensor Streaming (TSP) y su arquitectura de chip y sistema, pensada para unir IA y HPC. Explica el enfoque determinístico, software-defined, con compilador omnisciente, memoria SRAM explícita, redes direccionadas por software y una topología Dragonfly, junto con una sesión de preguntas sobre virtualización, precio, seguridad, consumo y compilación.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Tensor Streaming Processor (TSP), Dataflow, Determinismo, Stream registers, SRAM explícita, Compilador de scheduling, Super lane, MXM y SXM, Topología Dragonfly, Red software-scheduled, Forward error correction, Energy proportionality

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=kPUxl00xys4) | **Presentación del orador y de la charla** | Introducción del evento, del orador Dennis Abts (arquitecto jefe de Groq) y del objetivo de repasar los papers de ISCA 2020 y el próximo sobre arquitectura de sistema. |
| [03:49](https://www.youtube.com/watch?v=kPUxl00xys4&t=229s) | **Qué es Groq y su enfoque de producto** | Descripción de la empresa, su tamaño, sus oficinas y su cultura remota, junto con el planteo de que la arquitectura de computadoras vive un renacimiento. |
| [05:24](https://www.youtube.com/watch?v=kPUxl00xys4&t=324s) | **Dataflow histórico y ideas de arquitecturas antiguas** | Repaso de las máquinas dataflow de los 80 (como la J-Machine), de la ejecución por disparo de operadores y del paralelismo a nivel de instrucción en grafos de cómputo. |
| [10:37](https://www.youtube.com/watch?v=kPUxl00xys4&t=637s) | **Software-defined hardware y control del ISA** | Se explica por qué el ISA expone el hardware en lugar de abstraerlo, con ejecución estática y determinística, sin caches, sin out-of-order y sin arbitraje. |
| [16:27](https://www.youtube.com/watch?v=kPUxl00xys4&t=987s) | **Stream registers y pipeline bidimensional** | Se describe el modelo productor-consumidor con registros de stream que fluyen este-oeste, y la ejecución de instrucciones de sur a norte en un pipeline 2D. |
| [19:13](https://www.youtube.com/watch?v=kPUxl00xys4&t=1153s) | **Jerarquía de memoria SRAM y unidades funcionales** | Memoria SRAM plana de 220 MB gestionada explícitamente, con bancos de concurrencia, y desagregación de las unidades MXM, VXM, SXM y de memoria con sus instrucciones. |
| [29:38](https://www.youtube.com/watch?v=kPUxl00xys4&t=1778s) | **Tipos de datos, energía y SIMD de 320 elementos** | Se analiza el costo energético de operar con int8, FP16 y FP32, y cómo el modelo SIMD de 320 elementos amortiza el control. |
| [38:34](https://www.youtube.com/watch?v=kPUxl00xys4&t=2314s) | **Sincronización on-chip e instrucciones de control** | Instrucciones sync y notify para alinear las 144 unidades de instrucciones, y el uso de dead reckoning para conocer la ubicación de cada dato. |
| [40:05](https://www.youtube.com/watch?v=kPUxl00xys4&t=2405s) | **Arquitectura de superlane y vector processors** | Descripción de la superlane de 320 carriles, de los 16 procesadores vectoriales por carril y del mapeo de operaciones a las unidades ALU mediante streams. |
| [43:16](https://www.youtube.com/watch?v=kPUxl00xys4&t=2596s) | **Memoria concurrente y pipeline de datos** | Organización de la memoria en hemisferios y bancos, relación con los streams y consecuencias de cargar datos que se mueven por el chip. |
| [45:52](https://www.youtube.com/watch?v=kPUxl00xys4&t=2752s) | **Packaging, topología Dragonfly y red direccionada por software** | Se explica el empaquetado de chips en cartas, nodos y racks, la topología Dragonfly con rutas no mínimas y el control de los enlaces por software en lugar de ruteo de paquetes. |
| [55:43](https://www.youtube.com/watch?v=kPUxl00xys4&t=3343s) | **Comunicación sin requests y determinismo de red** | Comparación con RDMA: el compilador programa cuándo llegan los datos, eliminando tráfico de requests y locks, y se usa tiempo global para sincronizar. |
| [58:19](https://www.youtube.com/watch?v=kPUxl00xys4&t=3499s) | **Compilador y programación bare metal** | Compilador autoscaling y paralelizante, interfaz bare metal, capas de abstracción (assembly, tensor API, librería de redes neuronales) y manejo de excepciones con aritmética saturante. |
| [1:01:30](https://www.youtube.com/watch?v=kPUxl00xys4&t=3690s) | **Benchmarks: Cholesky, BERT y GEMM** | Resultados de factorización Cholesky distribuida, latencia determinística en BERT y sensibilidad del GEMM a tamaños de matriz frente al A100. |
| [1:06:41](https://www.youtube.com/watch?v=kPUxl00xys4&t=4001s) | **Preguntas: virtualización, precio, seguridad y consumo** | Sesión de preguntas sobre virtualización a nivel sistema, precio comparable a GPUs de punta, consumo de 180-200 W típicos y resistencia a ataques de canal lateral. |
| [1:17:04](https://www.youtube.com/watch?v=kPUxl00xys4&t=4624s) | **Frecuencia de reloj, tecnología y desarrollo con el compilador** | Frecuencia de 900 MHz por limitaciones térmicas, nodo de 14 nm, tiempos de compilación de minutos y ciclo de iteración sin hardware real. |
| [1:25:15](https://www.youtube.com/watch?v=kPUxl00xys4&t=5115s) | **Forward error correction, lenguajes del compilador y próximos chips** | Latencia añadida por FEC, compilador escrito en Haskell y C++, y el objetivo de energy proportionality para futuras generaciones. |
