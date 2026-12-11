# Logic 9 - First Order Resolution

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 49 de 60 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=iG_tz7ZjZAI)

## Resumen

La clase explica cómo aplicar resolución en lógica de primer orden cuando las fórmulas no son cláusulas de Horn. Para eso, primero se convierte la fórmula a forma CNF usando funciones de Skolem y luego se aplica la regla de resolución con unificación y sustitución.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Resolución en lógica de primer orden, Cláusulas de Horn y no Horn, Forma normal conjuntiva (CNF), Funciones de Skolem, Cuantificador existencial como disyunción, Estandarización de variables, Unificación, Sustitución (theta), Regla de resolución con unificación

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iG_tz7ZjZAI) | **Introducción a resolución en primer orden** | Se presenta el módulo opcional y la idea de extender la resolución a fórmulas que no son cláusulas de Horn. |
| [00:35](https://www.youtube.com/watch?v=iG_tz7ZjZAI&t=35s) | **Cláusulas no Horn y estrategia general** | Se muestra por qué el cuantificador existencial genera una disyunción que vuelve no Horn a una fórmula, y se describe el plan: convertir a CNF y aplicar resolución repetidamente. |
| [02:44](https://www.youtube.com/watch?v=iG_tz7ZjZAI&t=164s) | **Forma CNF en primer orden y funciones de Skolem** | Se explica qué forma tiene una fórmula en CNF de primer orden, qué son las funciones de Skolem y por qué las variables quedan implícitamente universales. |
| [04:19](https://www.youtube.com/watch?v=iG_tz7ZjZAI&t=259s) | **Ejemplo de conversión: implicaciones y negaciones** | Sobre la fórmula 'quien ama a todos los animales es amado por alguien' se eliminan implicaciones, se mueven las negaciones hacia adentro y se estandarizan las variables. |
| [06:57](https://www.youtube.com/watch?v=iG_tz7ZjZAI&t=417s) | **Reemplazo por Skolem y distribución de or** | Los cuantificadores existenciales se reemplazan por funciones de Skolem de x, se descarta el para todo x y se distribuye el or para obtener cláusulas CNF. |
| [08:01](https://www.youtube.com/watch?v=iG_tz7ZjZAI&t=481s) | **Regla de resolución con unificación y sustitución** | Se define la regla de resolución para átomos que deben unificarse, obteniendo una sustitución theta que se aplica a las cláusulas resultantes. |
| [09:37](https://www.youtube.com/watch?v=iG_tz7ZjZAI&t=577s) | **Ejemplo de resolución y cierre** | Se resuelve un par de cláusulas con loves y feeds usando la sustitución theta y se resume el procedimiento de inferencia en primer orden. |
