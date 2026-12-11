# Logic 2 - First-order Logic

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2019)** · Clase 17 de 19 · 1 h 19 min · [Ver en YouTube](https://www.youtube.com/watch?v=_Iz83hfkFds)

## Resumen

Clase de CS221 sobre lógica de primer orden. Empieza con anuncios del curso y una demo de CodaLab worksheets, después repasa la lógica proposicional, la regla de resolución y la conversión a CNF. Luego introduce variables, cuantificadores, sustitución y unificación, y muestra qué tan expresiva y computable es la lógica de primer orden.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Sintaxis, semántica e inferencia, Entailment, soundness y completitud, Horn clauses y modus ponens, Regla de resolución, Forma normal conjuntiva (CNF), Resolución por contradicción, Cuantificadores universales y existenciales, Funciones de Skolem, Sustitución y unificación, Unique names assumption y propositionalization, Semidecidibilidad de la lógica de primer orden

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=_Iz83hfkFds) | **Anuncios del curso y demo de CodaLab worksheets** | Se anuncian el examen, la sesión de posters y la tarea de lógica, y se muestra cómo usar CodaLab para correr experimentos y registrar resultados. |
| [09:05](https://www.youtube.com/watch?v=_Iz83hfkFds&t=545s) | **Repaso de lógica proposicional y trade-off Horn vs resolución** | Se recuerdan sintaxis, semántica e inferencia, y se compara modus ponens sobre Horn clauses (completo pero menos expresivo) con resolución (completa para toda la lógica proposicional). |
| [16:01](https://www.youtube.com/watch?v=_Iz83hfkFds&t=961s) | **Cláusulas, literales y regla de resolución** | Se definen literales, cláusulas y Horn clauses, se muestran identidades para reescribir implicaciones y negaciones, y se introduce la regla de resolución. |
| [22:22](https://www.youtube.com/watch?v=_Iz83hfkFds&t=1342s) | **Soundness y completitud de la resolución** | Se verifica la soundness de la regla de resolución con tablas de modelos y se explica que la resolución es completa para la lógica proposicional. |
| [26:06](https://www.youtube.com/watch?v=_Iz83hfkFds&t=1566s) | **Conversión a CNF y resolución por contradicción** | Se describe el procedimiento de seis pasos para llevar una fórmula a CNF y se muestra cómo probar entailment negando la consulta y derivando falso. |
| [34:13](https://www.youtube.com/watch?v=_Iz83hfkFds&t=2053s) | **Complejidad de modus ponens vs resolución** | Se compara el número de aplicaciones de modus ponens (lineal) con la explosión exponencial de la resolución, relacionada con 3-SAT, y se resume la elección entre ambas rutas. |
| [37:53](https://www.youtube.com/watch?v=_Iz83hfkFds&t=2273s) | **Limitaciones de la lógica proposicional y motivación de FOL** | Se muestra por qué la lógica proposicional no alcanza para expresar objetos, predicados y cuantificadores, con ejemplos como estudiantes y la conjetura de Goldbach. |
| [40:32](https://www.youtube.com/watch?v=_Iz83hfkFds&t=2432s) | **Sintaxis de FOL: términos, átomos y cuantificadores** | Se definen términos (constantes, variables, funciones), fórmulas atómicas con predicados, conectivos y cuantificadores, y se muestra cómo se formalizan frases simples. |
| [45:27](https://www.youtube.com/watch?v=_Iz83hfkFds&t=2727s) | **Cuantificadores y formalización del lenguaje natural** | Se explica por qué el universal va con implicación y el existencial con conjunción, se ven errores comunes y ejemplos como 'existe un curso que todos los estudiantes tomaron'. |
| [50:46](https://www.youtube.com/watch?v=_Iz83hfkFds&t=3046s) | **Semántica de FOL: modelos, unique names y propositionalization** | Se describen los modelos como grafos de objetos y predicados, se introducen las suposiciones de unique names y domain closure, y se muestra cómo reducir FOL a lógica proposicional. |
| [56:34](https://www.youtube.com/watch?v=_Iz83hfkFds&t=3394s) | **Cláusulas definidas y modus ponens generalizado** | Se presentan las cláusulas definidas de primer orden con variables universales y se muestra por qué el modus ponens ingenuo falla sin sustitución. |
| [1:03:25](https://www.youtube.com/watch?v=_Iz83hfkFds&t=3805s) | **Unificación y modus ponens con sustitución** | Se define la sustitución y el unificador más general, se ven ejemplos con funciones como F(x), y se revisa el modus ponens usando unificación. |
| [1:07:13](https://www.youtube.com/watch?v=_Iz83hfkFds&t=4033s) | **Completitud y semidecidibilidad de FOL** | Se explica que modus ponens es completo para Horn clauses de primer orden, pero el problema es semidecidible, por lo que no siempre se puede saber cuándo parar. |
| [1:09:21](https://www.youtube.com/watch?v=_Iz83hfkFds&t=4161s) | **Resolución en primer orden: CNF con Skolem y unificación** | Se muestran los pasos para convertir fórmulas de primer orden a CNF con funciones de Skolem, y cómo aplicar la regla de resolución con unificación. |
| [1:17:31](https://www.youtube.com/watch?v=_Iz83hfkFds&t=4651s) | **Resumen de inferencia en FOL y rol de las variables** | Se resumen las opciones de inferencia (model checking, propositionalization, modus ponens, resolución) y se destaca que las variables dan representaciones compactas. |
| [1:19:40](https://www.youtube.com/watch?v=_Iz83hfkFds&t=4780s) | **Cierre y anuncios finales** | Se anuncian la clase de deep learning del miércoles, la sesión de posters después de Thanksgiving y la clase final, y se despide hasta el examen. |
