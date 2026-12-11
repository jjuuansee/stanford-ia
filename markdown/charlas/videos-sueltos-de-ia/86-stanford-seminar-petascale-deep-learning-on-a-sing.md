# Stanford Seminar - Petascale Deep Learning on a Single Chip

**Videos sueltos de IA** · Clase 86 de 98 · 56 min · [Ver en YouTube](https://www.youtube.com/watch?v=4nSn0JhZX18)

## Resumen

Charla de Stanford sobre el diseño de un procesador de deep learning de escala petaflop en un solo chip, con 8 y 16 bits y un TDP cercano a 300 W. El expositor explica que el cuello de botella no es el cómputo sino el movimiento de datos, y presenta soluciones como arquitectura dataflow, memoria embebida, apilado 3D inalámbrico, lógica asíncrona y gestión térmica. Cierra con comparaciones contra GPUs, TPU y aceleradores con HBM, y con preguntas del público.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** petaflop en 8 y 16 bits, movimiento de datos vs. cómputo, Dennard scaling, ley de Moore, arquitectura dataflow, memoria tensor-nativa, red de flyover entre unidades, lógica asíncrona (QDI), apilado 3D con enlace inalámbrico, gestión térmica de hotspots, HBM y memoria off-die, compilador de grafos computacionales (ONNX)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4nSn0JhZX18) | **Presentación del chip y cargas de deep learning** | Se aclara que el petaflop es de 8 y 16 bits y no de doble precisión, y se describe el tipo de carga (mucho movimiento de datos para CNN y LSTM) que se quiere acelerar. |
| [02:16](https://www.youtube.com/watch?v=4nSn0JhZX18&t=136s) | **Objetivo de un petaflop en 300 W** | Se plantea la meta de llevar un petaflop real, medible en redes reales y no solo en el pico teórico, dentro de un TDP similar al de una Volta. |
| [03:18](https://www.youtube.com/watch?v=4nSn0JhZX18&t=198s) | **Ley de Moore y fin del Dennard scaling** | Se discute si Moore sigue vigente y cómo el Dennard scaling dejó de cumplirse desde el nodo de 28 nm, lo que limita la potencia disponible por transistor. |
| [05:22](https://www.youtube.com/watch?v=4nSn0JhZX18&t=322s) | **Costo energético del acceso a memoria** | Se comparan los costos de energía del cómputo, del acceso a memoria de alto ancho de banda y del movimiento de datos dentro del chip, señalando que mover datos cuesta más que operar sobre ellos. |
| [09:34](https://www.youtube.com/watch?v=4nSn0JhZX18&t=574s) | **Arquitectura dataflow y memoria tensor-nativa** | Se explica por qué el modelo de computational graph encaja con arquitecturas dataflow, cómo se reutilizan datos en convoluciones y por qué el acceso por tensores reduce ancho de banda y potencia. |
| [12:40](https://www.youtube.com/watch?v=4nSn0JhZX18&t=760s) | **Unidad DLE, mapeo de capas y redes flyover** | Se describe la unidad DLE con su memoria local, el mapeo de una capa por unidad, la grilla de interconexión con redes flyover para skip connections y la programación estática tipo CGRA. |
| [17:53](https://www.youtube.com/watch?v=4nSn0JhZX18&t=1073s) | **Lógica asíncrona frente al reloj global** | Se presenta la lógica asíncrona como alternativa a un clock global, con su overhead histórico de 2x y el diseño QDI usado, con un costo estimado de 10% en la ALU de 4 bits. |
| [22:35](https://www.youtube.com/watch?v=4nSn0JhZX18&t=1355s) | **Memoria embebida de nueva tecnología sin cambios de proceso** | Se explica la celda de memoria que reemplaza al SRAM, con densidad de 5x a 10x y menos fuga, y las restricciones de no usar materiales nuevos ni modificar el proceso de fabricación. |
| [25:09](https://www.youtube.com/watch?v=4nSn0JhZX18&t=1509s) | **Apilado 3D con enlace inalámbrico frente a TSV** | Se compara el enlace inalámbrico inductivo con los TSV en ancho de banda por área, consumo por bit y necesidad de protección ESD, y se discuten el crosstalk y las limitaciones. |
| [30:31](https://www.youtube.com/watch?v=4nSn0JhZX18&t=1831s) | **Gestión térmica del apilado 3D** | Se analiza el problema de hotspots en las regiones de cómputo y se propone apilar solo memoria sobre memoria y activar regiones por multiplexado térmico, programado por el compilador. |
| [35:44](https://www.youtube.com/watch?v=4nSn0JhZX18&t=2144s) | **Comparación con aceleradores con HBM fuera del chip** | Se critica el uso de memoria off-die con HBM por costo energético, la interconexión all-to-all y el límite de unos 300 a 600 MB en chip, comparado con los 0,5 GB a 8 GB propuestos. |
| [39:57](https://www.youtube.com/watch?v=4nSn0JhZX18&t=2397s) | **Comparación con TPU v1 y v2** | Se analiza la memoria unificada de la TPU v1, su ancho de banda agregado y los arreglos sistólicos fijos, que tienen poca programabilidad frente al enfoque propuesto. |
| [42:30](https://www.youtube.com/watch?v=4nSn0JhZX18&t=2550s) | **Enfoques analógicos y sus problemas** | Se explican los límites de la computación analógica: sensibilidad a baja precisión, problemas de endurance y escalado en flash, y la necesidad de volver a digital para mover datos. |
| [45:38](https://www.youtube.com/watch?v=4nSn0JhZX18&t=2738s) | **Compilador y grafos computacionales (ONNX)** | Se describe la integración con frameworks mediante ONNX y un compilador de grafos, con la idea de que el usuario no note cambios en su código TensorFlow o PyTorch. |
| [49:16](https://www.youtube.com/watch?v=4nSn0JhZX18&t=2956s) | **Control flow y operaciones personalizadas** | Se explica que el control flow complejo y las capas personalizadas o llamadas a librerías dificultan la compilación y reducen el rendimiento, mientras que CNN, RNN y transformers encajan bien. |
| [50:18](https://www.youtube.com/watch?v=4nSn0JhZX18&t=3018s) | **Rendimiento según tamaño de capa y matrices** | Se responde sobre la caída de rendimiento al usar matrix-vector frente a matrix-matrix y cómo el rendimiento depende más de los sistemas de memoria que del cómputo en sí. |
| [55:00](https://www.youtube.com/watch?v=4nSn0JhZX18&t=3300s) | **Debate sobre el término tensor y cierre con cronograma** | Se discute con el público si los tensores son realmente tensores y se cierra con el plan de fabricación: MPW, muestras de ingeniería y los nodos de 28 nm y FinFET. |
