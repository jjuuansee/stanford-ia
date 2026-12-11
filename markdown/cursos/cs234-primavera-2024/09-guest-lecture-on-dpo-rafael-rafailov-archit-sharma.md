# Guest Lecture on DPO: Rafael Rafailov, Archit Sharma, Eric Mitchell · Lecture 9

**CS234 — Reinforcement Learning (Primavera 2024)** · Clase 9 de 16 · 1 h 18 min · [Ver en YouTube](https://www.youtube.com/watch?v=Q7rl8ovBWwQ)

## Resumen

Clase de CS234 con la charla de Rafael Rafailov, Archit Sharma y Eric Mitchell sobre Direct Preference Optimization (DPO). Repasa el pipeline de RLHF, deriva DPO como alternativa directa a PPO y analiza sus límites, sobre todo el reward hacking y la sobreoptimización.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** DPO (Direct Preference Optimization), RLHF, Modelo Bradley-Terry, Función de partición, Penalización KL y modelo de referencia, Reward hacking, PPO, Frontera de Pareto (reward vs KL), Win rate, Nash learning from human feedback, Weight averaging (WARM), Reward implícito

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Q7rl8ovBWwQ) | **Logística del midterm y recordatorios** | Se anuncian las reglas del midterm del miércoles, el material evaluable y la entrega de soluciones de la Homework 2. |
| [02:32](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=152s) | **Quiz sobre Bradley-Terry y recompensas** | Se discuten las respuestas de un quiz sobre el modelo Bradley-Terry y cómo transformar la recompensa sin cambiar las preferencias. |
| [05:17](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=317s) | **Repaso de RLHF y presentación de los invitados** | Se repasan preferencias por pares, reward models y best-of-n como alternativa a PPO, y luego se presentan los invitados. |
| [14:44](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=884s) | **Pipeline de RLHF en tres etapas** | Se describe el flujo de preentrenamiento, SFT como política de referencia, recolección de preferencias y optimización de la política con RL. |
| [17:21](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=1041s) | **Preferencias por pares y modelo Bradley-Terry** | Se explica por qué se piden comparaciones en vez de puntajes absolutos y cómo el modelo Bradley-Terry lleva el entrenamiento del reward model a una clasificación binaria. |
| [21:35](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=1295s) | **Regularización KL y modelo de referencia** | Se justifica la penalización KL contra el modelo SFT porque el reward model solo es confiable cerca de su distribución de entrenamiento, y se responde sobre cobertura de datos y generalización. |
| [25:53](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=1553s) | **Derivación de DPO desde la política óptima** | Se parte del objetivo de RLHF con KL, se usa la solución cerrada tipo Boltzmann y se expresa la recompensa en términos de la política óptima. |
| [33:43](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=2023s) | **Experimento IMDb y frontera de Pareto** | Se presenta el experimento controlado con un clasificador de sentimiento como recompensa de oro y cómo leer la curva reward vs KL para comparar optimizadores. |
| [40:33](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=2433s) | **Adopción de DPO en la comunidad** | Se muestran ejemplos de modelos entrenados con DPO en leaderboards abiertos, Mistral y LLaMA 3, y se mencionan extensiones como DPO como Q-learning. |
| [42:42](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=2562s) | **Debate DPO vs PPO y reward implícito** | Se analiza si el reward implícito de DPO es tan bueno como el explícito, con resultados de RewardBench, y se plantea que un optimizador más débil como PPO podría regularizar. |
| [45:19](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=2719s) | **Reward hacking y verbosidad en DPO** | Se muestra que DPO sobreoptimizado produce respuestas cada vez más largas y fuera de distribución, y se conecta con el reward hacking documentado en RLHF clásico. |
| [52:35](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=3155s) | **Preguntas sobre reward hacking y cobertura de datos** | Se discute si el problema viene de la función Bradley-Terry, de la falta de cobertura de datos y de la exploración en la recolección de preferencias. |
| [56:14](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=3374s) | **Recompensas multi-paso y datos sintéticos** | Se responde si DPO sirve con recompensas al final de una secuencia (credit assignment por token) y se aclara la diferencia entre datos reales y sintéticos en el experimento. |
| [59:58](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=3598s) | **Preferencias no transitivas y Nash learning** | Se plantea qué pasa si las preferencias no son transitivas (tipo piedra, papel o tijera) y se presentan los enfoques de Nash learning como juego entre políticas. |
| [1:02:34](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=3754s) | **Beta, ensembles y weight averaging** | Se explica el rol del parámetro beta en la saturación de la sigmoide y se proponen ensembles y promediar pesos (WARM) como defensa contra el reward hacking. |
| [1:07:55](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=4075s) | **Paralelos con DQN y overfitting** | Se comparan los trucos de estabilidad de DQN con los de LLMs, como el promedio de pesos tipo Polyak, y se discute el overfitting con datasets chicos y varias epochs. |
| [1:11:04](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=4264s) | **Combinar SFT con preferencias y exploración iterativa** | Se analiza por qué se hace instruction tuning antes de RLHF, si conviene unir ambas etapas y por qué muestrear y pedir nuevas preferencias sigue siendo útil. |
| [1:13:39](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=4419s) | **Win rate y objetivos tipo Nash** | Se contrasta optimizar reward con evaluar win rate, se presentan objetivos de Nash que optimizan la preferencia directamente y se compara con PPO. |
| [1:16:20](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=4580s) | **Normalización de recompensa como baseline** | Se explica que restar una línea base de humanos no cambia la política óptima pero reduce mucho la varianza del gradiente de PPO. |
| [1:17:22](https://www.youtube.com/watch?v=Q7rl8ovBWwQ&t=4642s) | **DPO multiobjetivo y cierre de la charla** | Se presenta MODPO para condicionar la política a una combinación de objetivos sin reentrenar, y se cierran la charla y la clase. |
