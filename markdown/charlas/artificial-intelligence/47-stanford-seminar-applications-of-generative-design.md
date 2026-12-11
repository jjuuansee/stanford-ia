# Stanford Seminar - Applications of Generative Design for Fabrication in Healthcare Settings

**Artificial Intelligence** · Clase 47 de 58 · 41 min · [Ver en YouTube](https://www.youtube.com/watch?v=-oSkiUHlgo0)

## Resumen

La charla presenta el trabajo de Stanford sobre medical making, es decir, la fabricación digital de dispositivos médicos y de asistencia en contextos de salud, con foco en 'expertos ortogonales' (clínicos, terapeutas, personas con discapacidad) que tienen conocimiento de dominio pero no experiencia con herramientas complejas. Explica cómo traducir ese conocimiento en mapas heurísticos y optimizadores generativos, y cómo conectar esos enfoques con corpus de diseños ya compartidos. Cierra con una sesión de preguntas sobre interpretabilidad, motivación de los expertos y la brecha entre conocimiento tácito y formalización.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** Medical making, Expertos ortogonales, Diseño generativo, Mapas heurísticos, Función objetivo, Modificadores de diseño, Metaheurísticas (simulated annealing, ant colony), Selectores de diseño y de modificación, Geometría funcional (aserciones e integradores), Corpus de diseños (Thingiverse, NIH 3D Print Exchange), Interpretabilidad del proceso de diseño, Optimización de hill climbing y óptimos locales

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=-oSkiUHlgo0) | **Presentación y marco del medical making** | El expositor presenta su laboratorio y el objetivo de optimizar la fabricación digital de dispositivos médicos en salud. |
| [00:42](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=42s) | **Usuarios novatos, expertos y expertos ortogonales** | Se propone sumar una tercera dimensión, la experiencia de dominio, para alinear el conocimiento clínico con herramientas de diseño complejas. |
| [02:45](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=165s) | **Estudios exploratorios de medical making** | Se describen comunidades que usan impresión 3D en educación especial, prótesis, clínicas del VA y crisis humanitarias. |
| [03:45](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=225s) | **NIH 3D Print Exchange y revisión de diseños** | Se explica el repositorio de diseños biomédicos y cómo el NIH pasó a revisar los modelos según seguridad y eficacia. |
| [04:47](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=287s) | **Make for COVID y control de calidad de PPE** | Se relata la experiencia de fabricar caretas durante la pandemia y los problemas de seguridad de las piezas impresas. |
| [06:50](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=410s) | **Equipos con clínicos producen mejores diseños** | El análisis de los diseños revisados muestra que los equipos que incluían clínicos obtuvieron mejores calificaciones de seguridad. |
| [07:53](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=473s) | **Dos principios: amplificar expertos y generar por dominio** | Se plantean como ideas centrales amplificar el expertise de los equipos exitosos y generar diseños a partir del conocimiento de dominio. |
| [08:25](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=505s) | **Convergencia y remixing de diseños de caretas** | Los makers convergieron en pocos diseños y luego hicieron modificaciones pequeñas según materiales y tamaños disponibles. |
| [09:58](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=598s) | **Programación de usuarios finales y tinkers** | Se usa el marco de la programación de usuarios finales para pensar en compartir diseños parametrizables con quienes no pueden modificarlos. |
| [11:29](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=689s) | **Machine knitting y lenguajes de patrones** | Se muestra que las instrucciones de tejido, tanto de máquina como manuales, son en realidad código, y se propone un toolkit para manipularlas. |
| [13:03](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=783s) | **Técnicas de programación para la fabricación** | Se introducen encapsulamiento, separación de responsabilidades y pruebas como formas de hacer modificables los diseños físicos. |
| [13:33](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=813s) | **Geometría funcional: aserciones e integradores** | Se presentan modelos 3D con pruebas automáticas (aserciones) y reglas de modificación (integradores), con ejemplos como un portavasos y una lámpara. |
| [16:06](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=966s) | **Aplicación a caretas y ajustes de materiales** | Se muestra cómo codificar ventilación, ajuste a la cabeza y compliance de materiales elásticos en diseños reutilizables. |
| [16:40](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1000s) | **Terapeutas ocupacionales y generación de férulas** | Se describe cómo los terapeutas ajustan parámetros de férulas por objetivos como movilidad, ventilación y ajuste, y cómo eso se convierte en diseño generativo. |
| [18:14](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1094s) | **Ciclo de optimización y toolkit de optimizadores** | Se describe el ciclo de evaluar, elegir, modificar y aceptar diseños, separado en una librería genérica y otra específica de dominio. |
| [19:46](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1186s) | **Heurísticas: objetivos, modificadores y pesos** | Se define la heurística como un par de objetivos (funciones de 0 a 1) y modificadores, cuyos pesos los define el experto de dominio. |
| [20:48](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1248s) | **Mapas heurísticos en knitting y lentes de catarata** | Se muestran ejemplos de control de propiedades del tejido y de selección de lentes intraoculares con objetivos definidos por oftalmólogos. |
| [22:50](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1370s) | **Gráficos táctiles y personas con discapacidad visual** | Se explica cómo personas ciegas o con baja visión definen objetivos y modificadores según sus necesidades y habilidades táctiles. |
| [23:53](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1433s) | **Pesos automáticos frente a pesos del experto** | Se comparan resultados: cuando el experto define los pesos se obtienen diseños de mayor puntaje que con pesos uniformes. |
| [24:55](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1495s) | **Metaheurísticas con selectores de diseño y modificación** | Se propone separar la estrategia de selección en selectores de diseño y de modificación, controlados con entropía, para reproducir métodos clásicos. |
| [26:58](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1618s) | **Optimización guiada por expertos y próximos pasos** | Se plantea que las herramientas reutilizables amplían el acceso y que el siguiente paso es generar heurísticas directamente desde corpus de diseños. |
| [28:00](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1680s) | **Corpus de diseños y técnicas de deep learning** | Se analizan repositorios más grandes y se advierte que las modificaciones con deep learning pueden romper mecanismos funcionales. |
| [29:01](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1741s) | **Generación consciente de la funcionalidad** | Se describe usar corpus de Thingiverse para aprender qué partes de un modelo son funcionales y aplicar IA generativa solo a las estéticas. |
| [30:04](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1804s) | **Líneas futuras de investigación** | Se proponen filtrar repositorios con conocimiento de dominio, construir generadores sin programadores y aprender generadores directamente de los corpus. |
| [30:34](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1834s) | **Agradecimientos y apertura de preguntas** | El expositor agradece a financiadores e instituciones y abre la discusión con el público. |
| [31:05](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1865s) | **Pregunta sobre pesos automáticos y expertos** | Se consulta por qué los pesos automáticos y los de expertos dan puntajes similares, y se explica que se usaron muestras del mismo grupo. |
| [32:12](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=1932s) | **Interpretabilidad de los diseños generados** | Se discute cómo comunicar a los expertos por qué un diseño es como es y por qué el proceso de heurísticas facilita esa explicación. |
| [35:26](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=2126s) | **Motivación de los expertos ortogonales** | Se pregunta cómo convencer a expertos de codificar heurísticas para la comunidad, y se responde que funciona para problemas específicos y recurrentes. |
| [38:01](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=2281s) | **Brecha entre conocimiento tácito y formalización** | Se discute lo difícil que fue traducir el conocimiento clínico a objetivos y modificadores, y por qué hubo que simplificar el lenguaje. |
| [39:33](https://www.youtube.com/watch?v=-oSkiUHlgo0&t=2373s) | **Conocimiento implícito de expertos y necesidades** | Se pregunta si los expertos omiten restricciones obvias para ellos, y se explica el cambio de enfoque hacia necesidades y habilidades. |
