# Lecture 18 - Continous State MDP & Model Simulation

**CS229 — Machine Learning (Andrew Ng) (Otoño 2018)** · Clase 19 de 21 · 1 h 20 min · [Ver en YouTube](https://www.youtube.com/watch?v=QFu5nuc-S0s)

## Resumen

La clase extiende el aprendizaje por refuerzo a MDPs con estados continuos. Compara la discretización con la aproximación de la función de valor mediante features y regresión lineal, y explica cómo construir un modelo o simulador del sistema, con o sin ruido. Cierra con el algoritmo fitted value iteration y cómo ejecutar la política en tiempo real.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** MDP con estados continuos, Discretización del espacio de estados, Maldición de la dimensionalidad, Aproximación lineal de la función de valor, Fitted value iteration, Modelo o simulador del MDP, Model-based RL vs model-free RL, Simulador determinista vs estocástico, Aprendizaje de la dinámica por regresión lineal, Features no lineales del estado, Selección de acciones con argmax en tiempo real, Model predictive control (MPC)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=QFu5nuc-S0s) | **Repaso de MDPs, V* y value iteration** | Se recuerda la notación de MDP, la función de valor y la ecuación de Bellman, y cómo value iteration converge a V*. |
| [02:40](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=160s) | **Estados continuos y ejemplos de robótica** | Se introduce el problema de estados continuos con ejemplos de auto, helicóptero y péndulo invertido, y cómo elegir las variables de estado. |
| [10:06](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=606s) | **Discretización simple del espacio de estados** | Se presenta la discretización como forma directa de convertir un problema continuo en uno discreto, con una analogía a ajustar una función escalonada. |
| [16:00](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=960s) | **Maldición de la dimensionalidad** | Se muestra que con k valores por dimensión el número de estados crece como k^n, lo que limita la discretización en espacios de alta dimensión. |
| [17:06](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=1026s) | **Pautas para cuándo usar discretización** | Se dan criterios prácticos según la dimensión del estado, sugiriendo discretización desigual para 4-6 dimensiones y evitarla desde 7-8. |
| [20:24](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=1224s) | **Aproximación lineal de V* y analogía con regresión** | Se plantea aproximar V* como una combinación lineal de features del estado, comparando con la regresión lineal sobre features de una casa. |
| [23:02](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=1382s) | **Qué es un modelo o simulador del MDP** | Se define el simulador como función que toma estado y acción y devuelve el siguiente estado muestreado de la distribución de transición. |
| [26:13](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=1573s) | **Modelos por física y por datos de vuelo** | Se describen dos formas de construir el modelo: usando un motor de física con las ecuaciones de Newton, o aprendiendo la dinámica con regresión lineal a partir de trayectorias de un piloto humano. |
| [38:36](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=2316s) | **Simuladores estocásticos y model-based RL** | Se explica por qué conviene agregar ruido al simulador para que la política sea robusta, y se contrasta model-based RL con model-free RL en robótica. |
| [46:02](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=2762s) | **Elección de features para la función de valor** | Se proponen features no lineales del estado, como productos de variables, pensando en qué estados producen buen o mal retorno. |
| [49:46](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=2986s) | **Algoritmo de fitted value iteration** | Se derivan los pasos del algoritmo: muestrear estados, estimar el lado derecho de Bellman con k muestras de S' y ajustar theta por regresión lineal. |
| [1:00:26](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=3626s) | **Muestras k, tamaño m y casos deterministas** | Se aclara que m es la cantidad de estados muestreados, distinto del número de vuelos del modelo, y que con simulador determinista alcanza con k igual a 1. |
| [1:07:27](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=4047s) | **Uso de theta previo y regresores alternativos** | Se aclara que los valores de la iteración anterior se usan para construir los nuevos targets, y se propone reemplazar la regresión lineal por redes neuronales. |
| [1:10:51](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=4251s) | **Política en tiempo real con simulador sin ruido** | Se describe cómo elegir la acción en tiempo real quitando el ruido, simulando cada acción posible y aplicando argmax sobre la función de valor aprendida. |
| [1:18:05](https://www.youtube.com/watch?v=QFu5nuc-S0s&t=4685s) | **Acciones continuas, MPC y observaciones** | Se responde que para acciones continuas pueden usarse métodos de optimización en tiempo real como MPC, y que el estado se corrige con sensores después de cada acción. |
