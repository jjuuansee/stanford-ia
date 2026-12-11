# Bayesian Networks 2 - Definition

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 33 de 60 · 28 min · [Ver en YouTube](https://www.youtube.com/watch?v=xvC6XmZmR_U)

## Resumen

La clase introduce las redes bayesianas como una forma de representar la distribución conjunta de variables aleatorias mediante un grafo dirigido acíclico y distribuciones condicionales locales. A partir de repasos de probabilidad marginal y condicional, se resuelven ejemplos de alarma con terremoto y robo y de diagnóstico médico. El fenómeno central es el explaining away, que se define formalmente junto con la inferencia probabilística.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Distribución conjunta, Distribución marginal, Distribución condicional, Red bayesiana, Distribución condicional local, Grafo dirigido acíclico, Explaining away, Estructura en V, Inferencia probabilística, Variables de consulta, evidencia y marginalizadas, Independencia condicional

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xvC6XmZmR_U) | **Repaso de distribución conjunta y marginal** | Se define la distribución conjunta de S y R como una tabla de probabilidades y se calcula la marginal sumando filas. |
| [03:18](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=198s) | **Distribución condicional por selección y normalización** | Se condiciona en R=1 descartando filas incompatibles y normalizando, y se relaciona la constante de normalización con la marginal. |
| [04:20](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=260s) | **Consultas combinadas con evidencia y marginalización** | Se extiende el ejemplo a sunshine, rain, traffic y autumn, y se separan variables de consulta, de condicionamiento y marginalizadas. |
| [06:02](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=362s) | **Planteo del problema de la alarma** | Se presenta el puzzle de terremoto, robo y alarma, y se pregunta si saber del terremoto cambia la probabilidad de robo. |
| [08:08](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=488s) | **Construcción de la red bayesiana en cuatro pasos** | Se definen variables B, E y A, las flechas dirigidas de causalidad cualitativa y las distribuciones condicionales locales para cada variable. |
| [11:22](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=682s) | **Distribución conjunta como producto de CPDs locales** | Se explica que la conjunta es el producto de las distribuciones locales, con la notación p minúscula frente a P mayúscula. |
| [12:27](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=747s) | **Cálculo de consultas en la red de la alarma** | Se calculan la marginal de B y la probabilidad de robo dado que sonó la alarma, obteniendo 1/(2-epsilon), y luego condicionando también en terremoto. |
| [15:34](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=934s) | **Demo interactiva del ejemplo de la alarma** | Se usa una herramienta de factor graphs para verificar los valores 0,05, 0,51 y nuevamente 0,05, y se aclara que decrease no implica causalidad. |
| [18:10](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=1090s) | **Explaining away y la estructura en V** | Se define explaining away como la reducción de la probabilidad de una causa al condicionar en el efecto y en la otra causa, incluso siendo independientes. |
| [19:46](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=1186s) | **Modelado del diagnóstico médico: cold y allergies** | Se definen las variables C, A, H e I y las flechas a partir de conocimiento previo sobre tos, resfrío, alergias y picazón de ojos. |
| [21:51](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=1311s) | **Consultas en diagnóstico y explaining away disfrazado** | Se calcula la probabilidad de cold con tos y con picazón de ojos, y se explica cómo la picazón refuerza alergias y reduce la necesidad del resfrío. |
| [24:27](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=1467s) | **Definición formal de red bayesiana e inferencia** | Se formalizan la red como DAG con CPDs locales, la conjunta como producto y la inferencia probabilística P(Q \| E=e), que es computacionalmente intratable. |
| [27:38](https://www.youtube.com/watch?v=xvC6XmZmR_U&t=1658s) | **Resumen del módulo y cierre** | Se repasan los componentes de la red bayesiana, la inferencia y los patrones de razonamiento como explaining away, basados en leyes de probabilidad. |
