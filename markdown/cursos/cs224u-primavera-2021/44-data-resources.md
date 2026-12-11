# Data Resources

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 44 de 63 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=g4KCti_rZA4)

## Resumen

Bill MacCartney presenta los dos recursos de datos necesarios para la extracción de relaciones con distant supervision: un corpus de oraciones con menciones de entidades anotadas y una base de conocimiento (KB) derivada de Freebase. Luego explora ambos recursos en Python, con estadísticas, ejemplos y limitaciones. Cierra mostrando que la KB está incompleta, lo que justifica extraer nuevas relaciones desde texto.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Distant supervision, Corpus de relation extraction, Entity mention, Entity ID / entity resolution, Wikilinks corpus, Knowledge base (KB), Triples relacionales, Freebase, Clase Example (namedtuple), Inversos de relaciones simétricas y asimétricas, Incompletitud de la KB, Reglas de inferencia sobre relaciones

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=g4KCti_rZA4) | **Dos recursos de datos: corpus y KB** | Se introduce la necesidad de un corpus de oraciones con dos o más entidades y de una KB para hacer extracción de relaciones con distant supervision. |
| [00:35](https://www.youtube.com/watch?v=g4KCti_rZA4&t=35s) | **Entity mentions y entity resolution** | Se explica que el corpus debe anotar las menciones con IDs únicos, como Wikipedia, que coinciden con los de la KB. |
| [01:37](https://www.youtube.com/watch?v=g4KCti_rZA4&t=97s) | **Corpus Wikilinks adaptado y su subconjunto** | Se describe el origen del corpus Wikilinks (Google y UMass, 2013), con 40 millones de menciones, y el subconjunto usado en el curso. |
| [02:08](https://www.youtube.com/watch?v=g4KCti_rZA4&t=128s) | **Carga del corpus y clase Example** | Se cargan más de 330.000 ejemplos y se muestra la estructura de la namedtuple Example con sus 12 campos, incluidos los fragmentos de texto y los POS tags. |
| [04:15](https://www.youtube.com/watch?v=g4KCti_rZA4&t=255s) | **Estadísticas de entidades en el corpus** | Se cuentan más de 95.000 entidades únicas y se observa que las más frecuentes son ubicaciones geográficas. |
| [04:47](https://www.youtube.com/watch?v=g4KCti_rZA4&t=287s) | **Búsqueda de ejemplos por par de entidades** | Se recuperan ejemplos con Elon Musk y Tesla Motors, y se aclara que hay que revisar ambos órdenes de las menciones. |
| [05:49](https://www.youtube.com/watch?v=g4KCti_rZA4&t=349s) | **Limitaciones del corpus: casi duplicados y sin relaciones** | Se señalan ejemplos casi duplicados por el muestreo de documentos y que el corpus no tiene anotación de relaciones, por lo que no sirve para aprendizaje totalmente supervisado. |
| [06:50](https://www.youtube.com/watch?v=g4KCti_rZA4&t=410s) | **Freebase como fuente de la KB** | Se cuenta la historia de Freebase, creada por Metaweb, adquirida por Google en 2010 y cerrada en 2016, y se presenta la KB derivada de ella. |
| [07:53](https://www.youtube.com/watch?v=g4KCti_rZA4&t=473s) | **Formato de triples relacionales en la KB** | Se define la KB como triples (relación, sujeto, objeto) con ejemplos como place_of_birth, has_spouse y author. |
| [08:23](https://www.youtube.com/watch?v=g4KCti_rZA4&t=503s) | **Clase KB y conteo de triples** | Se presenta la clase KB con sus índices y se cuenta unos 45.000 triples, bastante menos que el corpus. |
| [09:25](https://www.youtube.com/watch?v=g4KCti_rZA4&t=565s) | **Relaciones de la KB y sus tamaños** | Se listan las 16 relaciones de la KB con su cantidad de triples, con contains como la más grande y varias con menos de 1.000. |
| [10:29](https://www.youtube.com/watch?v=g4KCti_rZA4&t=629s) | **Ejemplos por relación y consulta por entidades** | Se muestra un ejemplo de cada relación y se usa get_triples_for_entities para ver los triples de France y Germany. |
| [11:02](https://www.youtube.com/watch?v=g4KCti_rZA4&t=662s) | **Relaciones simétricas y asimétricas en la KB** | Se compara adjoins, que es simétrica, con founders y worked_at, que son asimétricas, y se advierte que los inversos pueden faltar. |
| [12:05](https://www.youtube.com/watch?v=g4KCti_rZA4&t=725s) | **Varias relaciones entre el mismo par de entidades** | Se muestra que Cleopatra y Ptolemy XIII tienen a la vez las relaciones has_sibling y has_spouse. |
| [12:40](https://www.youtube.com/watch?v=g4KCti_rZA4&t=760s) | **Distribución de entidades en la KB** | Se cuentan unas 40.000 entidades en la KB, menos de la mitad que en el corpus, y las más comunes son también geográficas. |
| [13:44](https://www.youtube.com/watch?v=g4KCti_rZA4&t=824s) | **Incompletitud de la KB y motivación de la extracción** | Se muestra que falta el triple worked_at Elon Musk SpaceX, lo que motiva extraer nuevas relaciones desde texto. |
| [14:51](https://www.youtube.com/watch?v=g4KCti_rZA4&t=891s) | **Reglas de inferencia y sus límites** | Se discute que una regla como founders implica worked_at podría completar algunos triples, pero no cubre la mayoría de los faltantes. |
