# Stanford Lecture: TeX For Beginners - Session 1 (Donald Ervin Knuth on February 23, 1981)

**AI Luminaries** · Clase 8 de 11 · 1 h 01 min · [Ver en YouTube](https://www.youtube.com/watch?v=jbrMBOF61e0)

## Resumen

Es la primera sesión de un curso introductorio a TeX (TEX) dictado por Donald Knuth en Stanford en 1981, con la organización práctica del curso, la diferencia entre tipear y obtener una tipografía de calidad, y los primeros comandos para escribir texto corrido. No es una clase de machine learning, así que las etiquetas de IA de la lista se usan solo como aproximación.

**Temas:** [Logística del curso](../../temas/logistica-del-curso.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** TeX (sistema de composición tipográfica), Compilación indirecta del manuscrito, Control sequences (secuencias de control con backslash), Comillas de apertura y cierre, Guiones cortos, medios y largos, Espacio controlado tras abreviaturas, Saltos de línea psicológicamente malos, hbox para unidades indivisibles, Ligaduras y separación silábica manual, Archivos de salida y errores (errors.temp), input basic, vskip, vfill y end, Fuentes y negritas con llaves

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jbrMBOF61e0) | **Bienvenida, objetivo del curso y niveles** | Se presenta el curso de TeX para principiantes, se pide trabajar en grupos por falta de cuentas y se aclara que habrá otra clase más avanzada la semana siguiente. |
| [04:09](https://www.youtube.com/watch?v=jbrMBOF61e0&t=249s) | **Asistente, ayuda presencial y libro de texto** | Se presenta a Jim Boyce como asistente, se explica cómo se va a ayudar a los alumnos y cómo está organizado el libro de TeX en tres partes con índice en el medio. |
| [06:18](https://www.youtube.com/watch?v=jbrMBOF61e0&t=378s) | **Tipear en TeX no es ver el resultado directo** | Se explica que lo que se tipea es un archivo con instrucciones que el programa convierte después en la página impresa, a diferencia de una máquina de escribir. |
| [08:22](https://www.youtube.com/watch?v=jbrMBOF61e0&t=502s) | **Historia de la composición por computadora** | Se repasa cómo las computadoras pasaron de números a mayúsculas, minúsculas y espaciado variable, hasta permitir una calidad tipográfica casi profesional. |
| [09:55](https://www.youtube.com/watch?v=jbrMBOF61e0&t=595s) | **Por qué importa la tipografía fina** | Se comenta que muchos usuarios descubren un interés por el detalle tipográfico al tener el poder de controlarlo, aunque eso también aumenta su insatisfacción con lo impreso. |
| [12:29](https://www.youtube.com/watch?v=jbrMBOF61e0&t=749s) | **TeX frente a Scribe y objetivo de calidad** | Se compara TeX con Scribe, que es más fácil para reportes simples, y se explica que TeX apunta a una calidad superior con algo más de esfuerzo en los detalles. |
| [13:31](https://www.youtube.com/watch?v=jbrMBOF61e0&t=811s) | **Logo, pronunciación y nombre del sistema** | Se explica por qué el logo tiene la E bajada, cómo se pronuncia TeX y se aclara que no se trata de otros sistemas homónimos. |
| [14:32](https://www.youtube.com/watch?v=jbrMBOF61e0&t=872s) | **Handout, impresora XGP y archivos generados** | Se explican los cambios temporales para imprimir con la XGP en lugar de la impresora DO, el comando para correr TeX y los archivos paper.teex, errors.temp y paper.xgp. |
| [19:45](https://www.youtube.com/watch?v=jbrMBOF61e0&t=1185s) | **Primer ejercicio y expectativas de la semana** | Se explica que los principiantes primero aprenderán a escribir archivos, que el primer ejercicio será un documento de cuatro o cinco páginas y que habrá ayuda por las noches. |
| [21:50](https://www.youtube.com/watch?v=jbrMBOF61e0&t=1310s) | **Preguntas sobre alcance, cajas y diagramas** | Se responde que se verán muchas cosas útiles durante la semana, pero no todas las posibilidades de la tipografía, y que los casos complejos se verán en privado. |
| [23:23](https://www.youtube.com/watch?v=jbrMBOF61e0&t=1403s) | **Micrófono, salas y acceso a terminales** | Se dan indicaciones para usar el micrófono, ubicar la impresora XGP en el cuarto piso y conseguir cuentas antes de las 5 p.m. |
| [27:01](https://www.youtube.com/watch?v=jbrMBOF61e0&t=1621s) | **Escritura básica, comandos y espacios** | Se explica que las secuencias de control empiezan con backslash y terminan en el primer carácter que no es letra, y cómo forzar espacios con backslash espacio. |
| [33:17](https://www.youtube.com/watch?v=jbrMBOF61e0&t=1997s) | **Comillas, guiones y espacios tras puntos** | Se muestra cómo escribir comillas de apertura y cierre, cómo diferenciar guion, guion medio y guion largo, y cómo controlar el espacio después de abreviaturas. |
| [47:57](https://www.youtube.com/watch?v=jbrMBOF61e0&t=2877s) | **Evitar cortes de línea psicológicamente malos** | Se muestra cómo usar hbox y espacios que no permiten salto para que no se separen números de figura, nombres o unidades de medida. |
| [54:12](https://www.youtube.com/watch?v=jbrMBOF61e0&t=3252s) | **Centrado, negrita, tamaño de página y fuentes** | Se analiza el handout línea por línea: centrado con CenterLine, negritas dentro de llaves, vsize, vskip y el uso de una fuente tipo máquina de escribir. |
| [58:21](https://www.youtube.com/watch?v=jbrMBOF61e0&t=3501s) | **Ligaduras y separación silábica manual** | Se explica por qué la ligadura fi confunde al algoritmo de separación silábica y se justifica la separación manual de la palabra modification. |
| [1:00:26](https://www.youtube.com/watch?v=jbrMBOF61e0&t=3626s) | **Párrafos, cierre del archivo y preguntas finales** | Se aclara que las líneas en blanco separan párrafos y que el archivo debe cerrar con vfill y end para que TeX no siga esperando más texto. |
