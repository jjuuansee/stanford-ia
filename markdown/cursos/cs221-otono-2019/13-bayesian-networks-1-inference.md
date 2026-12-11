# Bayesian Networks 1 - Inference

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2019)** · Clase 13 de 19 · 1 h 21 min · [Ver en YouTube](https://www.youtube.com/watch?v=U23yuPEACG0)

## Resumen

La clase introduce las redes bayesianas como factor graphs con interpretación probabilística, donde cada variable tiene una distribución condicional local y la distribución conjunta es el producto de esas distribuciones. Se explican conceptos de probabilidad (marginal, condicional, normalización), el efecto de explaining away y las propiedades que permiten simplificar la inferencia. Cierra con la visión de las redes como probabilistic programs, ejemplos de modelos clásicos y un procedimiento manual de inferencia por eliminación de variables.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Bayesian networks, Factor graph, Distribución conjunta, Distribución marginal, Probabilidad condicional y normalización, Inferencia probabilística, Distribución condicional local (CPD), Explaining away, Moralización de padres, Marginalización de nodos hoja, Probabilistic programs, Eliminación de variables

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=U23yuPEACG0) | **Anuncios: entregas, examen y competencia Pac-Man** | Se repasan las fechas de homework, car assignment, progress report y examen, y se premian los ganadores de la competencia de Pac-Man. |
| [04:48](https://www.youtube.com/watch?v=U23yuPEACG0&t=288s) | **Repaso de factor graphs y motivación de las Bayesian networks** | Se recuerda que los factores de un factor graph son arbitrarios y se plantea la necesidad de darles significado probabilístico con redes bayesianas. |
| [09:06](https://www.youtube.com/watch?v=U23yuPEACG0&t=546s) | **Repaso de probabilidad: conjunta, marginal y condicional** | Se define la distribución conjunta sobre variables aleatorias y se calculan marginales y condicionales con normalización, usando el ejemplo de sol y lluvia. |
| [13:14](https://www.youtube.com/watch?v=U23yuPEACG0&t=794s) | **Inferencia probabilística y el problema de la explosión exponencial** | Se define la consulta general P(query \| evidencia) y se muestra que una tabla conjunta crece como 2^N, lo que motiva representaciones compactas y algoritmos eficientes. |
| [17:25](https://www.youtube.com/watch?v=U23yuPEACG0&t=1045s) | **Planteo del ejemplo del alarma: terremoto y robo** | Se presenta la pregunta de si escuchar un terremoto en la radio aumenta, reduce o no cambia la probabilidad de un robo cuando suena la alarma. |
| [19:00](https://www.youtube.com/watch?v=U23yuPEACG0&t=1140s) | **Cuatro pasos para construir la red de alarma** | Se definen variables, se dibujan aristas dirigidas por causalidad, se especifican las CPD locales (con epsilon y la tabla de la alarma) y luego la conjunta. |
| [24:54](https://www.youtube.com/watch?v=U23yuPEACG0&t=1494s) | **Distribución conjunta y factor graph equivalente** | Se aclara la diferencia entre p chica (CPD) y P grande (conjunta), y se muestra cómo convertir la red en factor graph con un factor por variable y moralización de padres. |
| [28:12](https://www.youtube.com/watch?v=U23yuPEACG0&t=1692s) | **Consultas sobre la alarma y explaining away** | Se calcula P(B), P(B\|A=1) y P(B\|A=1,E=1), mostrando que conocer el terremoto baja la probabilidad de robo: es el efecto explaining away. |
| [32:28](https://www.youtube.com/watch?v=U23yuPEACG0&t=1948s) | **Propiedades de las CPD: marginalización de hojas y consistencia** | Se demuestra que marginalizar un nodo hoja equivale a borrarlo del grafo, y que las CPD son consistentes con las probabilidades derivadas de la conjunta. |
| [40:27](https://www.youtube.com/watch?v=U23yuPEACG0&t=2427s) | **Ejemplo de diagnóstico: resfrío versus alergias** | Se modela una red con resfrío, alergias, tos y ojos picazones, y se muestra cómo la evidencia de síntomas propaga información y explica la probabilidad de resfrío. |
| [47:24](https://www.youtube.com/watch?v=U23yuPEACG0&t=2844s) | **Redes bayesianas como probabilistic programs** | Se escribe la red de alarma como un programa con muestreo aleatorio y se muestra cómo genera una distribución sobre asignaciones, con ejemplos de trayectorias de tracking. |
| [55:24](https://www.youtube.com/watch?v=U23yuPEACG0&t=3324s) | **Modelos clásicos: Markov, HMM, naive Bayes y LDA** | Se describen como programas probabilísticos la cadena de Markov, el hidden Markov model, multiple object tracking, naive Bayes, LDA y modelos de diagnóstico y redes sociales. |
| [1:05:31](https://www.youtube.com/watch?v=U23yuPEACG0&t=3931s) | **Inferencia: notación y ejemplo con cadena de Markov** | Se formaliza la consulta P(X3 \| X2=5) en una cadena de Markov, usando la proporcionalidad y la marginalización de variables no relevantes. |
| [1:10:22](https://www.youtube.com/watch?v=U23yuPEACG0&t=4222s) | **Procedimiento de cinco pasos sobre factor graph** | Se presenta la estrategia: eliminar no ancestros, convertir a factor graph, condicionar sobre la evidencia, eliminar componentes desconectadas y finalmente calcular. |
| [1:17:13](https://www.youtube.com/watch?v=U23yuPEACG0&t=4633s) | **Ejemplo de P(B | A=1) con eliminación de E** | Se aplica el procedimiento a la red de alarma: se condiciona A=1 y se marginaliza E creando un nuevo factor con suma, obteniendo 1/(2-epsilon). |
| [1:20:55](https://www.youtube.com/watch?v=U23yuPEACG0&t=4855s) | **Cierre y adelanto de la próxima clase** | Se resume que las redes bayesianas permiten especificar localmente y optimizar globalmente, y se anuncia que la próxima clase automatizará la inferencia. |
