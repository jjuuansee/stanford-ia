# Lecture 5: Off-Policy Actor Critic

**CS224R — Deep Reinforcement Learning** · Clase 5 de 19 · 1 h 09 min · [Ver en YouTube](https://www.youtube.com/watch?v=cRGKc-nAWho)

## Resumen

Clase de Stanford CS224R que repasa policy gradients y actor-critic, y desarrolla cómo volverlos off-policy. Primero se ve PPO (importance weights, KL penalty, clipping y GAE) para dar múltiples gradient steps por batch, y luego un actor-critic con replay buffer que ajusta una Q function, lo que lleva a SAC. Se cierra comparando PPO, SAC e imitation learning con ejemplos en robots reales.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** policy gradient, value function y Q function, advantage function, importance weights, surrogate objective, KL divergence penalty, PPO clipping, GAE, replay buffer, off-policy actor-critic, Soft Actor-Critic (SAC), bootstrapping

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=cRGKc-nAWho) | **Repaso: policy gradients y value functions** | Se recapitula el policy gradient con baseline, importance weights, y las definiciones de value, Q y advantage function con el ejemplo de AlphaGo. |
| [04:21](https://www.youtube.com/watch?v=cRGKc-nAWho&t=261s) | **Repaso de actor-critic y plan de la clase** | Se recuerda el actor-critic on-policy con policy evaluation y se presentan PPO y SAC como objetivos de la clase. |
| [06:31](https://www.youtube.com/watch?v=cRGKc-nAWho&t=391s) | **Importance weights y surrogate objective** | Se deriva el gradiente con importance ratio para tomar varios gradient steps y se construye el surrogate objective para usar autodiff. |
| [12:28](https://www.youtube.com/watch?v=cRGKc-nAWho&t=748s) | **Por qué falla dar demasiados gradient steps** | Se explica que los advantages quedan desactualizados y la política puede overfittear, volviendo el aprendizaje inestable, con preguntas de los estudiantes. |
| [21:06](https://www.youtube.com/watch?v=cRGKc-nAWho&t=1266s) | **Mantener la política cerca: penalización KL** | Se agrega un término de KL divergence al surrogate objective con un hiperparámetro beta para que los advantages sigan siendo válidos. |
| [28:37](https://www.youtube.com/watch?v=cRGKc-nAWho&t=1717s) | **Clipping de importance weights en PPO** | Se recortan los ratios entre 1-epsilon y 1+epsilon para quitar el incentivo a alejarse de la política vieja. |
| [32:23](https://www.youtube.com/watch?v=cRGKc-nAWho&t=1943s) | **El mínimo con el objetivo original** | Se toma el mínimo entre el objetivo clipeado y el original para obtener una cota inferior, con ejemplos de advantages extremos. |
| [37:51](https://www.youtube.com/watch?v=cRGKc-nAWho&t=2271s) | **Generalized Advantage Estimation (GAE)** | Se estima el advantage con una mezcla ponderada de n-step returns para balancear bias y varianza, con la duda sobre su necesidad. |
| [42:10](https://www.youtube.com/watch?v=cRGKc-nAWho&t=2530s) | **Algoritmo PPO completo e hiperparámetros** | Se resume el loop de PPO, hiperparámetros típicos y una comparación con vanilla policy gradient en HalfCheetah, más preguntas sobre tuning. |
| [47:01](https://www.youtube.com/watch?v=cRGKc-nAWho&t=2821s) | **Hacia off-policy total: replay buffer** | Se introduce el replay buffer para reutilizar toda la experiencia pasada y se plantea el algoritmo actor-critic online con minibatches. |
| [49:39](https://www.youtube.com/watch?v=cRGKc-nAWho&t=2979s) | **Por qué el algoritmo está roto** | Se discute que una value function ajustada con datos del buffer corresponde a una mezcla de políticas pasadas y no a la actual. |
| [53:21](https://www.youtube.com/watch?v=cRGKc-nAWho&t=3201s) | **Ajustar la Q function con datos off-policy** | Se define Q recursivamente y se usa un target r + gamma Q(s', a') con a' muestreada de la política actual, discutiendo cobertura de acciones. |
| [1:05:05](https://www.youtube.com/watch?v=cRGKc-nAWho&t=3905s) | **Actualización del actor y soft actor-critic** | Se actualiza la política con log pi por Q sin baseline usando acciones de la política actual, lo que da SAC. |
| [1:07:08](https://www.youtube.com/watch?v=cRGKc-nAWho&t=4028s) | **SAC vs PPO y ejemplos en robots** | Se compara la eficiencia de datos de SAC con la estabilidad de PPO, y se muestran ejemplos en robots reales, imitation learning y sim-to-real. |
