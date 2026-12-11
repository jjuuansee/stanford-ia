# Lecture 9 - Policy Gradient II

**CS234 — Reinforcement Learning (Invierno 2019)** · Clase 9 de 15 · 1 h 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=E-_ecpD5PkE)

## Resumen

La clase continúa el tema de policy search en aprendizaje por refuerzo, con foco en el gradiente de política. Se revisan la varianza del estimador, el uso de baselines y el enfoque actor-crítico, y luego se pasa a la mejora monótona: por qué importa y cómo se garantiza con una cota inferior sobre el valor de la nueva política. También se incluyen anuncios de logística, como el midterm y el cambio de sesiones por office hours.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Policy gradient, Varianza del estimador de gradiente, Baseline dependiente solo del estado, Función de ventaja (advantage), Actor-crítico, Retornos n-step, Mejora monótona, Distribución de estados estacionaria, Vanilla policy gradient, Conservative policy iteration, Cota inferior del valor de la política

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=E-_ecpD5PkE) | **Logística del curso: midterm, encuesta y sesiones** | Se responden dudas sobre el midterm, se comentan los resultados de la encuesta de feedback y se decide pasar las sesiones de los jueves y viernes a office hours. |
| [05:17](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=317s) | **Repaso de policy search y gradientes de política** | Se recuerda que la política está parametrizada, que los métodos de gradiente convergen a óptimos locales y que el principal problema es la alta varianza de la evaluación. |
| [08:27](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=507s) | **Mejora monótona: motivación y garantías** | Se discute por qué conviene que el valor de la política mejore de forma monótona, tanto para garantizar convergencia como por la aversión al riesgo en escenarios de alto impacto. |
| [14:54](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=894s) | **Cambios grandes de política y distribución de estados** | Se explica por qué las mejoras grandes son más difíciles de garantizar: una política muy distinta cambia la distribución de estados visitados y deja pocos datos para estimarla. |
| [15:56](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=956s) | **Repaso de REINFORCE y estructura temporal** | Se repasa el estimador de Monte Carlo del gradiente y cómo la estructura temporal de la propiedad de Markov reduce la varianza al eliminar términos de acciones futuras. |
| [18:04](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=1084s) | **Baselines: prueba de que el estimador sigue siendo insesgado** | Se demuestra paso a paso que restar un baseline que depende solo del estado no sesga el gradiente, y se responde por qué un baseline que dependa de la acción no sirve. |
| [27:40](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=1660s) | **Vanilla policy gradient y ajuste del baseline** | Se describe el algoritmo vanilla policy gradient: recolectar trayectorias, calcular retornos y ventajas, ajustar el baseline por mínimos cuadrados y actualizar la política. |
| [38:21](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=2301s) | **Actor-crítico y estimadores de ventaja** | Se introducen los métodos actor-crítico, donde el critic estima V o Q, y se menciona A3C como una de las versiones más populares con redes neuronales. |
| [44:06](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=2646s) | **Retornos n-step: interpolación entre TD y Monte Carlo** | Se presentan los retornos n-step como un compromiso entre el sesgo de TD(0) y la varianza de Monte Carlo, y se discuten sus implicancias según si el dominio es Markov. |
| [48:48](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=2928s) | **Tamaño de paso y límites de la aproximación local** | Se explica que el gradiente es solo una aproximación local y que en RL el tamaño de paso es crítico, porque la política determina los datos que se recolectan después. |
| [54:10](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=3250s) | **Objetivo: garantizar mejora monótona al elegir el paso** | Se plantea el objetivo de elegir cuánto avanzar en el gradiente para que el valor de la nueva política sea mayor o igual que el de la anterior. |
| [56:49](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=3409s) | **Valor del nuevo policy expresado con la ventaja** | Se reescribe el valor de la nueva política como el valor de la anterior más la suma, ponderada por la distribución de estados de la nueva política, de las ventajas respecto de la vieja. |
| [1:01:15](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=3675s) | **Objetivo sustituto L_π y aclaraciones de notación** | Se define un objetivo L_π que usa la distribución de estados de la política vieja, computable con datos actuales, y se aclara la notación entre la política tilde y sus parámetros. |
| [1:08:24](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=4104s) | **Limitación off-policy al estimar la nueva distribución** | Se explica que no se tienen datos de la nueva política, por lo que su distribución de estados no se puede estimar, y que solo se cuenta con trayectorias de la política actual. |
| [1:11:36](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=4296s) | **Conservative policy iteration y cota inferior** | Se muestra que, con una mezcla de la política vieja con otra nueva, el valor de la nueva queda acotado inferiormente por el objetivo sustituto menos un término que depende de alpha y gamma. |
| [1:14:17](https://www.youtube.com/watch?v=E-_ecpD5PkE&t=4457s) | **Cierre y anuncios sobre homework y midterm** | El docente anticipa que la mejora monótona se verá en una próxima clase, que el homework de policy gradient se publica después del midterm y que se cerrará el tema con las conclusiones. |
