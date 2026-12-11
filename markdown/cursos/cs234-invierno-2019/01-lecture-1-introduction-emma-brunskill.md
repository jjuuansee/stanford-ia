# Lecture 1 - Introduction - Emma Brunskill

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 1 de 15 · 1 h 05 min · [Ver en YouTube](https://www.youtube.com/watch?v=FgzM3zpZ55o)

## Resumen

Emma Brunskill presenta CS234 y arranca con una introducción al aprendizaje por refuerzo (RL): cómo un agente aprende a tomar secuencias de decisiones buenas a partir de la experiencia, bajo incertidumbre. Repasa la logística del curso, compara RL con otros paradigmas de ML y presenta los marcos formales (MDP, estado, política, valor) y los problemas de evaluación y control.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Aprendizaje por refuerzo, Toma de decisiones secuenciales, Exploración vs explotación, Credit assignment, Reward hacking, Supuesto de Markov, MDP y POMDP, Bandits, Política (determinística y estocástica), Función de valor y factor de descuento, Modelo-based vs model-free, Evaluación vs control

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=FgzM3zpZ55o) | **Presentación y agenda de la clase** | Se presenta el curso CS234, su nivel de entrada y el plan general de la clase, con una breve introducción a qué es el RL. |
| [01:36](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=96s) | **Qué es el RL y motivación biológica** | Se define el RL como aprender a tomar buenas secuencias de decisiones por experiencia, con el ejemplo del animal que digiere su cerebro y paralelos con la neurociencia. |
| [04:47](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=287s) | **Aplicaciones de RL: juegos, robótica y salud** | Se repasan casos como Atari desde píxeles, robótica en Berkeley, educación y salud, y el uso de RL como técnica de optimización. |
| [07:25](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=445s) | **Los cuatro desafíos del RL** | Se explican optimización, consecuencias retardadas, exploración y generalización, junto con el problema de credit assignment y los datos censurados. |
| [11:06](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=666s) | **RL frente a planificación, supervisado, no supervisado e imitación** | Se compara RL con planificación, aprendizaje supervisado, no supervisado e imitation learning según qué problemas comparten (optimización, generalización, exploración, consecuencias retardadas). |
| [15:49](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=949s) | **Requisitos, objetivos y evaluación del curso** | Se detallan prerequisitos (Python, probabilidad, cálculo), objetivos de aprendizaje, tareas, midterm, quiz grupal, proyecto final, Piazza y late days. |
| [22:48](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=1368s) | **Decisiones secuenciales bajo incertidumbre con ejemplos** | Se formaliza el bucle agente-mundo con acciones, observaciones y recompensas, y se ilustra con publicidad web, un robot de lavavajillas y control de presión arterial. |
| [29:49](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=1789s) | **Reward hacking y machine teaching** | Con el ejemplo del tutor artificial que sólo da problemas fáciles se ilustra el reward hacking, y se introduce machine teaching como interacción cooperativa entre agentes. |
| [31:57](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=1917s) | **Historia, estado y supuesto de Markov** | Se distinguen historia y estado con el ejemplo del robot en el pasillo, y se define el supuesto de Markov como suficiencia estadística del estado. |
| [39:46](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=2386s) | **MDP, POMDP y bandits** | Se comparan procesos con acciones que afectan el estado (MDP/POMDP) y bandits donde las acciones no influyen en la siguiente observación, con ejemplos de publicidad y poker. |
| [44:59](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=2699s) | **Dinámica estocástica, Mars rover y componentes del agente** | Con el Mars rover de siete estados se presentan modelo de transición y de recompensa, políticas deterministas y estocásticas, y la función de valor con factor de descuento. |
| [50:49](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=3049s) | **Taxonomía de algoritmos y planificación frente a aprendizaje** | Se clasifican los algoritmos en model-based, model-free y actor-critic, y se contrasta la planificación con modelo conocido con el RL como aprendizaje por prueba y error. |
| [54:59](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=3299s) | **Exploración vs explotación y horizonte finito** | Se ilustra el dilema con películas, publicidad y rutas, y se muestra que con horizonte finito la política es no estacionaria y la exploración pierde valor al final. |
| [1:00:35](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=3635s) | **Evaluación de políticas vs control y off-policy** | Se distingue evaluar una política dada de encontrar la óptima, y se introduce la evaluación off-policy para razonar contrafácticamente con datos de otras políticas. |
| [1:04:41](https://www.youtube.com/watch?v=FgzM3zpZ55o&t=3881s) | **Cierre, próximos temas y entrega de slides** | Se anticipa el plan de las próximas clases (MDP, evaluación, deep RL, policy search, exploración) y se informa que las slides se publicarán dos días antes. |
