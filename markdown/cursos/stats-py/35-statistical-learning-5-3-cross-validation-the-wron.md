# Statistical Learning: 5.3 Cross Validation the wrong and right way

**STATS-PY — Statistical Learning with Python** · Clase 35 de 108 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=jgoa28FR__Y)

## Resumen

Charla sobre cross-validation mal aplicada en problemas con muchos predictores. El profesor muestra que filtrar predictores antes de validar (sin incluir ese paso dentro del CV) produce errores de test falsamente bajos, y explica la forma correcta: definir los folds antes de cualquier filtrado o ajuste. Cierra con un caso real de una tesis de ingeniería en Stanford y anticipa el tema del bootstrap.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** cross-validation, error de test, sesgo por selección de predictores, filtrado por correlación, data leakage, alta dimensionalidad (p >> n), folds, clasificación binaria, logit, genómica y SNPs, bootstrap

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jgoa28FR__Y) | **Introducción al error común con cross-validation** | Se recuerda la utilidad de cross-validation para estimar el error de test y elegir la complejidad del modelo, y se anuncia que se verá una forma incorrecta de usarla. |
| [00:31](https://www.youtube.com/watch?v=jgoa28FR__Y&t=31s) | **Experimento mental con 5000 predictores** | Se plantea un clasificador que filtra los 100 predictores con mayor correlación con la clase antes de ajustar un logit con 50 muestras. |
| [02:06](https://www.youtube.com/watch?v=jgoa28FR__Y&t=126s) | **Por qué ignorar el filtrado en el CV es un error** | El filtrado ya usó las etiquetas de todas las muestras, así que tratarlo como si no existiera sesga la validación y da un error casi nulo aun con predictores sin relación. |
| [03:40](https://www.youtube.com/watch?v=jgoa28FR__Y&t=220s) | **Efecto de elegir los mejores entre millones** | Con 5 millones de predictores sin correlación real, la selección de los mejores produce predictores que parecen muy útiles y engañan al cross-validation. |
| [04:42](https://www.youtube.com/watch?v=jgoa28FR__Y&t=282s) | **Casos reales en genómica y su sesgo** | Se menciona que el filtrado previo es común en estudios genómicos y publicaciones, y se propone simularlo en R para verificar el sesgo. |
| [05:44](https://www.youtube.com/watch?v=jgoa28FR__Y&t=344s) | **Forma incorrecta vs. forma correcta de validar** | Se describe el error de filtrar con toda la muestra y luego aplicar CV, y la alternativa de definir los folds antes de cualquier filtrado o ajuste. |
| [07:19](https://www.youtube.com/watch?v=jgoa28FR__Y&t=439s) | **Anécdota de una tesis doctoral en Stanford** | Un estudiante con 100.000 predictores de SNPs reportó 35% de error por aplicar CV mal; tras rehacerlo el error real fue de 50%. |
| [09:25](https://www.youtube.com/watch?v=jgoa28FR__Y&t=565s) | **Advertencia final y cierre de la sección** | Se enfatiza que este error sigue apareciendo en papers y se cierra el tema anunciando el bootstrap como próxima idea. |
