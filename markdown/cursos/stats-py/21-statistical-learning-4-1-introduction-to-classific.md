# Statistical Learning: 4.1 Introduction to Classification Problems

**STATS-PY — Statistical Learning with Python** · Clase 21 de 108 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=ju3J7iRy6xI)

## Resumen

La clase introduce la clasificación, donde la variable respuesta toma dos o más valores discretos, con ejemplos como detectar spam o predecir la supervivencia de un paciente. Se usa el dataset de default de tarjetas de crédito para mostrar por qué la regresión lineal tiene problemas para estimar probabilidades y se motiva la regresión logística, con un anticipo de los casos multiclase.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** clasificación, variables categóricas, clasificador, estimación de probabilidades, spam vs ham, dataset de default de tarjetas, box plot, regresión lineal para clasificación binaria, codificación 0/1, probabilidad condicional, regresión logística, clasificación multiclase

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ju3J7iRy6xI) | **Por qué importa la clasificación** | Se presenta la clasificación como problema muy frecuente, con ejemplos como detectar spam o predecir si un paciente sobrevive. |
| [00:31](https://www.youtube.com/watch?v=ju3J7iRy6xI&t=31s) | **Variables categóricas y ejemplos de spam** | Se muestran variables categóricas como el color de ojos y la clasificación de emails en spam o ham. |
| [01:36](https://www.youtube.com/watch?v=ju3J7iRy6xI&t=96s) | **Definición formal de un clasificador** | Se describe matemáticamente el clasificador como una función que toma x y devuelve un elemento del conjunto discreto C. |
| [02:08](https://www.youtube.com/watch?v=ju3J7iRy6xI&t=128s) | **Estimar probabilidades en lugar de solo clases** | Se explica por qué en muchos casos es más útil estimar la probabilidad de pertenencia a cada categoría, como en fraudes de seguros. |
| [03:12](https://www.youtube.com/watch?v=ju3J7iRy6xI&t=192s) | **Dataset de default: balance e income** | Se presenta el dataset de default de tarjetas de crédito con un scatter plot de balance contra income coloreado por clase. |
| [04:48](https://www.youtube.com/watch?v=ju3J7iRy6xI&t=288s) | **Interpretación de box plots** | Se explica cómo leer un box plot con mediana, cuartiles, hinges y outliers, y se compara la distribución de balance e income por default. |
| [06:25](https://www.youtube.com/watch?v=ju3J7iRy6xI&t=385s) | **Regresión lineal sobre variable 0/1** | Se propone usar regresión lineal con respuesta codificada 0 y 1, y se justifica que la media condicional equivale a la probabilidad de la clase 1. |
| [08:00](https://www.youtube.com/watch?v=ju3J7iRy6xI&t=480s) | **Límites de la regresión lineal para probabilidades** | Se muestra que la regresión lineal puede predecir valores menores a 0 o mayores a 1, lo que motiva la regresión logística. |
| [09:03](https://www.youtube.com/watch?v=ju3J7iRy6xI&t=543s) | **Tres categorías y codificación numérica arbitraria** | Se analiza el caso de tres categorías de emergencias médicas, se advierte que codificarlas como 1, 2 y 3 implica un orden falso y se anticipa la regresión logística multiclase y el análisis discriminante. |
