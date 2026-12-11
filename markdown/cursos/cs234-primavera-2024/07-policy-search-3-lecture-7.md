# Policy Search 3 · Lecture 7

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 7 de 16 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=4ngb0IZTg8I)

## Resumen

Clase de Stanford CS234 (2024, lecture 7) sobre métodos de policy gradient: se repasan PPO, la estimación de ventaja con GAE y la teoría de mejora monótona con cotas inferiores. Después se introduce el imitation learning, con behavior cloning, DAgger y la idea de recuperar la función de recompensa a partir de demostraciones.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md)

**Conceptos:** PPO (clipped objective y KL penalty), Generalized Advantage Estimation (GAE), Estimadores n-step y trade-off bias-varianza, Telescoping sum, Mejora monótona y cota inferior (minorize-maximize), Actor-critic, Behavior cloning, Compounding errors y distribution shift, DAgger, Inverse reinforcement learning, Identificabilidad de la reward, Feature matching con reward lineal

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=4ngb0IZTg8I) | **Repaso: baselines y políticas deterministas** | Se revisan preguntas de comprensión sobre si el baseline reduce la varianza, por qué una política determinista es problemática y si un paso de policy gradient puede empeorar la política. |
| [04:22](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=262s) | **Motivación de PPO: sample efficiency y KL** | Se presentan los problemas de sample efficiency de REINFORCE y la idea de que distancia en parámetros no equivale a distancia en acciones, lo que lleva a penalizar la divergencia KL. |
| [06:57](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=417s) | **Estimadores de ventaja n-step y telescoping** | Se define delta_t como el backup TD y se muestra con una suma telescópica que las ventajas de k pasos se expresan como sumas de deltas, con sus sesgos y varianzas. |
| [13:47](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=827s) | **Generalized Advantage Estimation: definición con lambda** | GAE se construye como un promedio ponderado exponencial de los estimadores k-step usando lambda y gamma, y se simplifica con una serie geométrica para no guardar cada estimador por separado. |
| [19:09](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=1149s) | **Efecto de lambda en bias y varianza de GAE** | Se analiza con preguntas de la clase qué pasa con lambda igual a 0 y lambda igual a 1, y por qué un lambda intermedio balancea sesgo y varianza en la estimación del advantage. |
| [26:19](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=1579s) | **GAE truncado en PPO** | PPO usa una versión truncada de GAE que se calcula cada T pasos, lo que permite actualizar sin esperar al final de episodios largos. |
| [28:29](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=1709s) | **Mejora monótona por maximización de cota inferior** | Se demuestra con el argumento del argmax y la ventaja de una política respecto de sí misma que maximizar la cota inferior garantiza que la nueva política sea al menos tan buena como la anterior. |
| [38:46](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=2326s) | **Limitaciones de la cota y takeaways de PPO** | Se explica por qué la constante C con gamma cerca de 1 vuelve los pasos demasiado chicos en la práctica, se resumen los takeaways de PPO y se menciona el uso de actor-critic con redes profundas. |
| [45:37](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=2737s) | **Imitation learning: motivación y learning from demonstrations** | Se justifica aprender de demostraciones de expertos cuando es difícil especificar una reward y cuando el feedback humano en línea es costoso, con trayectorias de estados y acciones sin recompensas. |
| [50:21](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=3021s) | **Behavior cloning como aprendizaje supervisado** | Se reduce la imitación a supervised learning sobre pares estado-acción, con ejemplos históricos como ALVINN y la posibilidad de usar modelos con historia como RNNs. |
| [54:32](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=3272s) | **Compounding errors y DAgger** | Se muestra cómo los errores de behavior cloning se acumulan por distribution shift, hasta cuadráticamente en T, y cómo DAgger corrige agregando datos etiquetados por el experto sobre los estados que visita la política. |
| [1:03:33](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=3813s) | **Inverse RL y ambigüedad de la función de recompensa** | Se plantea por qué aprender la reward (para entender preferencias humanas o para luego optimizar una política) y se muestra con una pregunta de la clase que muchas recompensas son compatibles con la misma política óptima. |
| [1:10:01](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=4201s) | **Reward lineal sobre features y feature matching** | Se escribe el valor de una política como producto interno de los pesos con la distribución de features descontada, y se reduce el problema a igualar los features del experto, aunque sigue sin resolverse la unicidad. |
| [1:16:25](https://www.youtube.com/watch?v=4ngb0IZTg8I&t=4585s) | **Cierre: próximos temas de inverse RL** | Se aclara que feature matching no resuelve la ambigüedad de las recompensas y se anuncia que la próxima clase verá maximum entropy inverse RL y GAIL. |
