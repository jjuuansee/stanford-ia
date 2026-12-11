# Lecture 14: Exploration

**CS224R — Deep Reinforcement Learning** · Clase 14 de 19 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=4tlSKdi8teU)

## Resumen

Clase sobre el problema de exploración en reinforcement learning: se parte de bandits (regret, UCB, posterior sampling) y se discute por qué en MDPs grandes la exploración desde cero es intratable y se usan demostraciones y modelos base. Luego se retoma meta-RL y se presenta DREAM, un método que desacopla exploración y ejecución, con garantías de eficiencia y una aplicación para detectar bugs en programas de estudiantes.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** exploración vs explotación, recompensas dispersas, multi-armed bandits, regret, upper confidence bound (UCB), posterior sampling, epsilon-greedy, meta-RL, variational information bottleneck, DREAM, task identifier, information gain por paso

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4tlSKdi8teU) | **El problema de exploración y Montezuma's Revenge** | Se muestra por qué RL funciona en Breakout pero falla en juegos de recompensa dispersa como Montezuma's Revenge, con la analogía del juego Mao. |
| [04:21](https://www.youtube.com/watch?v=4tlSKdi8teU&t=261s) | **Exploración vs explotación y espectro de problemas** | Se define el trade-off con ejemplos (restaurantes, ads, petróleo) y se recorre el rango desde bandits hasta MDPs grandes sin estructura. |
| [08:29](https://www.youtube.com/watch?v=4tlSKdi8teU&t=509s) | **Bandits y definición de regret** | Se formula el bandit como RL de un paso con recompensa estocástica y se define el regret como brecha respecto a la acción óptima. |
| [12:14](https://www.youtube.com/watch?v=4tlSKdi8teU&t=734s) | **Curvas de regret y preguntas** | Se comparan curvas de regret óptimo, lineal (sin aprendizaje) y sublineal, y se aclara su carácter de herramienta de análisis. |
| [20:03](https://www.youtube.com/watch?v=4tlSKdi8teU&t=1203s) | **Estrategias: UCB y posterior sampling** | Se explican el optimismo ante la incertidumbre (UCB) y el muestreo de modelos plausibles del bandit (posterior sampling), usados en recomendadores y ads. |
| [25:20](https://www.youtube.com/watch?v=4tlSKdi8teU&t=1520s) | **Simulación interactiva: ensayo de drogas** | La clase juega un bandit de drogas contra una plaga y se comparan greedy, epsilon-greedy, UCB y posterior sampling en regret. |
| [32:12](https://www.youtube.com/watch?v=4tlSKdi8teU&t=1932s) | **Exploración en MDPs grandes, robótica y LLMs** | Se argumenta que explorar desde cero es intratable y que se depende de demostraciones, modelos base preentrenados y reward shaping. |
| [35:54](https://www.youtube.com/watch?v=4tlSKdi8teU&t=2154s) | **Exploración en test time y meta-RL** | Se retoma la necesidad de explorar al desplegar una política y el problema de acoplamiento al optimizar exploración y explotación end-to-end. |
| [38:30](https://www.youtube.com/watch?v=4tlSKdi8teU&t=2310s) | **Exploración desacoplada con task identifier** | Se propone una política de exploración recompensada por identificar la tarea y una política de ejecución condicionada al identificador. |
| [44:55](https://www.youtube.com/watch?v=4tlSKdi8teU&t=2695s) | **Representaciones compactas e information bottleneck** | Se explica cómo comprimir el identificador de tarea agregando ruido y una penalización KL/L2 para que generalice a tareas nuevas. |
| [52:22](https://www.youtube.com/watch?v=4tlSKdi8teU&t=3142s) | **Entrenamiento de la política de ejecución** | Se detalla el objetivo: maximizar reward con un encoder estocástico de z más un término de KL contra una gaussiana unitaria. |
| [1:00:04](https://www.youtube.com/watch?v=4tlSKdi8teU&t=3604s) | **Recompensa de exploración e information gain** | La política de exploración recibe como reward la reducción del error de predicción de z en cada paso, lo que da una señal densa (algoritmo DREAM). |
| [1:04:50](https://www.youtube.com/watch?v=4tlSKdi8teU&t=3890s) | **Garantías, eficiencia y resultados de DREAM** | DREAM recupera exploración óptima y requiere A log A muestras frente a A² log A end-to-end, con experimentos donde el agente lee un cartel y elige el objeto correcto. |
| [1:09:07](https://www.youtube.com/watch?v=4tlSKdi8teU&t=4147s) | **Resumen y aplicación a bugs en programas** | Se resumen los enfoques y se muestra DREAM aplicado a detectar bugs en juegos de estudiantes, logrando corrección 44% más rápida y 6% más precisa. |
