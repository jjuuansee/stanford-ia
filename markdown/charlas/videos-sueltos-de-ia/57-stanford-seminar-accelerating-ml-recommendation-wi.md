# Stanford Seminar - Accelerating ML Recommendation with over a Thousand RISC-V/Tensor Processors...

**Videos sueltos de IA** · Clase 57 de 98 · 1 h 09 min · [Ver en YouTube](https://www.youtube.com/watch?v=LS1fbs7s6MQ)

## Resumen

Dave Ditzel, de Esperanto Technologies, presenta el diseño de un chip de 7 nm con más de mil núcleos RISC-V de bajo consumo, pensado para acelerar la inferencia de sistemas de recomendación en data centers. Explica las restricciones de potencia y memoria que impone ese mercado, cómo logran operar a bajo voltaje y en qué benchmarks (MLPerf DLRM, ResNet50) comparan frente a Intel y NVIDIA. Cierra con el estado del silicio, los planes de chiplets y una ronda de preguntas sobre entrenamiento.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** RISC-V, Inferencia, Sistemas de recomendación (DLRM), Eficiencia energética, Operación a bajo voltaje, Unidades tensor y vector, Caché SRAM y scratch pad, Paralelismo masivo, Cooperative loads, MLPerf, Chiplets, PCIe y data centers

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=LS1fbs7s6MQ) | **Bienvenida y presentación del speaker** | Se presenta a Dave Ditzel y su trayectoria en Bell Labs, Berkeley, Sun y otras empresas, y se anuncia el tema de la charla. |
| [01:44](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=104s) | **Objetivos: acelerar ML con miles de núcleos RISC-V** | Se plantea que el foco será el hardware de propósito general con más de mil núcleos RISC-V en lugar de un chip especializado en ML. |
| [02:47](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=167s) | **Recomendación en data centers como mercado objetivo** | Se explica por qué la recomendación de publicidad es un problema central para los hyperscalers y por qué conviene vender a pocos clientes grandes. |
| [05:50](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=350s) | **Requisitos de potencia, memoria y tipos de datos** | Se detallan los límites de unos 120 W por tarjeta, la necesidad de enfriamiento por aire, los formatos FP16/FP32/INT8 y unos 100 MB de memoria on-die junto a unos 100 GB de memoria externa. |
| [13:05](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=785s) | **Varios chips moderados frente a un chip gigante** | Se compara el enfoque de un chip grande con muchos multiplicadores matriciales frente a varios chips medianos que escalan pines, memoria y ancho de banda. |
| [15:41](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=941s) | **Bajo voltaje para lograr eficiencia energética** | Se explica que operar los transistores a voltajes bajos mejora la eficiencia, con el ejemplo del auto que consume menos a menor velocidad, y se cuantifica la mejora posible. |
| [24:31](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=1471s) | **Núcleo ET-Minion y unidades vector/tensor** | Se describe el núcleo RISC-V in-order de 64 bits con unidad vectorial y tensorial propia, con sus anchos de datos y el área ocupada por cada bloque. |
| [30:11](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=1811s) | **Neighborhoods, caché compartida y cooperative loads** | Se muestra cómo agrupar ocho núcleos para compartir caché de instrucciones y realizar cargas cooperativas que ahorran energía. |
| [34:19](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=2059s) | **Shires, SRAM configurable y mesh interconnect** | Se presenta la agrupación de 32 núcleos con 4 MB de SRAM configurable como caché o scratch pad, conectada por una malla on-chip con varios miles de cables. |
| [39:33](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=2373s) | **Sistema en chip, DRAM, seguridad y redundancia** | Se describe la jerarquía de caché L1/L2/L3 y memoria principal, los controladores LPDDR4x, la interfaz PCIe, el arranque seguro y la redundancia de núcleos. |
| [43:43](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=2623s) | **Tarjetas, racks y despliegue en data centers** | Se calcula cuántos chips caben en una tarjeta de 120 W, en un sled, en un cubby y en un rack, y cómo encaja con el modelo de negocio. |
| [45:15](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=2715s) | **Software: Glow, ONNX y extensiones de la ISA** | Se describe la pila de software basada en Glow, la importación desde ONNX y TVM, y las instrucciones vectoriales y tensoriales agregadas a RISC-V. |
| [49:23](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=2963s) | **Instrucciones tensor y coordinación de datos** | Se muestra una secuencia de carga en scratch pad, carga en caché de datos y operación tensor FMA que mantiene la utilización cercana al 100 %. |
| [51:27](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=3087s) | **Benchmarks MLPerf DLRM frente a Intel y NVIDIA** | Se comparan las cifras de muestras por segundo y por watt de DLRM con CPUs Xeon, GPUs T4 y A10, y se estima una mejora de unas 100 veces sobre ocho CPUs Intel. |
| [54:31](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=3271s) | **Resultados en ResNet50 y procesador Maxion** | Se reconoce que la ventaja en ResNet50 es menor, unas 25 veces frente a Intel, y se presenta brevemente el núcleo out-of-order Maxion. |
| [56:36](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=3396s) | **Bumps, control de voltaje por zona y estado del silicio** | Se explica el control de voltaje independiente por grupo de 32 núcleos para compensar variaciones de umbral, y se informa que el silicio ya corre cargas de inferencia. |
| [1:01:46](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=3706s) | **Anuncios: Intel, RISC-V y chiplets UCIe** | Se mencionan la alianza con Intel por nodos de fabricación, la adhesión al consorcio RISC-V y la visión de chiplets conectados por UCIe. |
| [1:04:22](https://www.youtube.com/watch?v=LS1fbs7s6MQ&t=3862s) | **Agradecimientos y preguntas sobre entrenamiento** | Se reconoce a colaboradores y se responde que el chip apunta a inferencia, porque el entrenamiento exige otro tipo de memoria y tiempos de respuesta. |
