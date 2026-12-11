# Artificial Intelligence and Machine Learning 5 - Group DRO

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 8 de 60 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZFK2XtWqUbw)

## Resumen

El video explica cómo minimizar el error promedio en el entrenamiento puede generar diferencias de rendimiento entre grupos, usando como ejemplo el caso Gender Shades y una regresión lineal con dos grupos. Después presenta group DRO, que minimiza la pérdida del grupo peor tratado, y menciona limitaciones como la interseccionalidad, los grupos desconocidos y el overfitting.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** disparidades entre grupos, caso Gender Shades, pérdida promedio (average loss), pérdida por grupo (per-group loss), pérdida máxima por grupo (maximum group loss), Group DRO, tradeoff entre promedio y equidad, gradiente del máximo y grupo peor (g estrella), descenso de gradiente vs. SGD, interseccionalidad, grupos desconocidos, overfitting

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZFK2XtWqUbw) | **Introducción y caso Gender Shades** | Se presenta el problema de las disparidades entre grupos y el estudio Gender Shades, que mostró peor precisión de clasificadores de género para mujeres de piel oscura. |
| [01:08](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=68s) | **Consecuencias reales y dilema ético** | Se explica por qué minimizar la pérdida promedio genera desigualdades, con el caso de un arresto injusto por reconocimiento facial, y se plantea el debate ético sobre el uso de esta tecnología. |
| [02:44](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=164s) | **Regresión lineal con grupos A y B** | Se define el setup de regresión lineal con ejemplos anotados por grupo, con hipótesis de rectas que pasan por el origen y un único peso w. |
| [04:50](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=290s) | **Pérdida de entrenamiento promedio** | Se repasa la función de pérdida cuadrática y la pérdida de entrenamiento promedio, y se evalúa un ejemplo con w igual a 1. |
| [06:25](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=385s) | **Pérdida por grupo y comparación entre grupos** | Se define la pérdida por grupo, promediando solo los ejemplos de cada grupo, y se muestra que con el mismo w el grupo A tiene pérdida 22.5 y el grupo B tiene 0. |
| [08:31](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=511s) | **Máxima pérdida por grupo** | Se define la pérdida máxima por grupo como el máximo punto a punto de las pérdidas de los grupos, que resume cuánto sufre el grupo peor tratado. |
| [10:10](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=610s) | **Promedio vs. máxima pérdida por grupo** | Se compara la pérdida promedio con la máxima pérdida por grupo, mostrando que la máxima siempre es mayor o igual y que ambas funciones son distintas. |
| [11:16](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=676s) | **Tradeoff entre minimizar promedio o máximo** | Se comparan los resultados de minimizar la pérdida promedio (w ≈ 1.09, con un grupo por encima de 20) y minimizar la máxima pérdida (w ≈ 1.58), y se muestra el compromiso entre ambos. |
| [12:49](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=769s) | **Cómo calcular el gradiente del máximo** | Se explica que el gradiente del máximo es el gradiente del grupo peor (g estrella), por lo que en cada paso se actualiza solo con los ejemplos de ese grupo. |
| [14:59](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=899s) | **Por qué usar descenso de gradiente completo** | Se aclara que SGD no funciona directamente con el máximo de sumas, por lo que hay que usar gradiente descendente completo, y que los métodos para hacerlo funcionar quedan fuera del alcance. |
| [15:30](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=930s) | **Resumen de la idea central de group DRO** | Se resume que lo que es bueno en promedio no necesariamente es bueno para todos los grupos, y que group DRO minimiza la pérdida del grupo peor para equilibrar el rendimiento. |
| [16:04](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=964s) | **Limitaciones: interseccionalidad, grupos desconocidos y overfitting** | Se mencionan las simplificaciones del módulo: la interseccionalidad de atributos, los casos con grupos no conocidos y el overfitting al evaluar solo el error de entrenamiento. |
| [17:06](https://www.youtube.com/watch?v=ZFK2XtWqUbw&t=1026s) | **Cierre y referencias** | Se remarca que las inequidades deben considerarse un eje central en los métodos de machine learning, y se remite a las notas del curso para ampliar. |
