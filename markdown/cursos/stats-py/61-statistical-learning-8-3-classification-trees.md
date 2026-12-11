# Statistical Learning: 8.3 Classification Trees

**STATS-PY — Statistical Learning with Python** · Clase 61 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=gLcfKSMKOb0)

## Resumen

El video explica los árboles de clasificación, que se usan cuando la respuesta es categórica: cada nodo terminal predice la clase más frecuente. Muestra los criterios para decidir las divisiones (tasa de error, Gini y deviance), un ejemplo con datos de enfermedad cardíaca con poda por validación cruzada, y cierra con las ventajas y limitaciones de los árboles y la introducción a los métodos de ensamble.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** árbol de clasificación, clase mayoritaria en nodo terminal, tasa de error de clasificación, índice de Gini, deviance / entropía cruzada, pureza de nodo, poda por costo-complejidad (alpha), validación cruzada, fronteras de decisión lineales vs. particiones en cajas, interpretabilidad de árboles, variables cualitativas sin dummies, métodos de ensamble de árboles

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gLcfKSMKOb0) | **De árboles de regresión a clasificación** | Se explica que en un árbol de clasificación la predicción en cada nodo terminal es la clase más frecuente, y que cambia la función de pérdida pero no la lógica de crecimiento. |
| [00:32](https://www.youtube.com/watch?v=gLcfKSMKOb0&t=32s) | **Criterios de división: error, Gini y deviance** | Se define la tasa de error de clasificación, por qué resulta poco estable, y se presentan el índice de Gini como medida de pureza y la deviance basada en log-verosimilitud como alternativas. |
| [03:13](https://www.youtube.com/watch?v=gLcfKSMKOb0&t=193s) | **Datos de enfermedad cardíaca (Heart)** | Se presenta el dataset de 303 pacientes con dolor torácico, con la variable binaria HD y 13 predictores como edad, sexo y colesterol. |
| [04:16](https://www.youtube.com/watch?v=gLcfKSMKOb0&t=256s) | **Árbol completo y nodos terminales del ejemplo** | Se interpreta el árbol grande con primera división en thal y luego en calcio, y se explica por qué puede dividirse un nodo aunque ambos hijos predigan la misma clase. |
| [05:50](https://www.youtube.com/watch?v=gLcfKSMKOb0&t=350s) | **Poda del árbol con validación cruzada** | Se comparan error de entrenamiento, validación cruzada y test para elegir un tamaño cercano a seis nodos terminales, podado con el parámetro alpha, con error estimado de alrededor de 25%. |
| [07:23](https://www.youtube.com/watch?v=gLcfKSMKOb0&t=443s) | **Árboles frente a modelos lineales** | Con dos escenarios simulados se muestra que un árbol funciona mal si la frontera es lineal, pero resuelve bien las regiones rectangulares con pocas divisiones. |
| [08:57](https://www.youtube.com/watch?v=gLcfKSMKOb0&t=537s) | **Ventajas y desventajas de los árboles** | Se destacan la simplicidad y la interpretabilidad (como el razonamiento de un médico), el manejo de predictores cualitativos, y la peor precisión frente a otros métodos. |
| [10:31](https://www.youtube.com/watch?v=gLcfKSMKOb0&t=631s) | **Introducción a los métodos de ensamble** | Se anticipa que los métodos de ensamble construyen muchos árboles sobre los mismos datos y los combinan para mejorar sustancialmente el error de predicción. |
