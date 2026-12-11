# Lecture 17: Alignment - RL 2

**CS336 — Language Modeling from Scratch (Primavera 2025)** · Clase 17 de 17 · 1 h 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=JdGFdViaOJk)

## Resumen

Segunda clase sobre RL para modelos de lenguaje: se profundiza en la mecánica de policy gradient y GRPO, con derivaciones (baselines, advantages) y código en una tarea toy de ordenar números. Se muestran las decisiones prácticas de implementación: rewards con crédito parcial, centrado y normalización, clipping, KL penalty y los loops de entrenamiento, además de los desafíos de escalar sistemas de RL.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** policy gradient, outcome rewards, sparse rewards, baseline, advantage function, GRPO, centrado y normalización de rewards, clipping del ratio, KL penalty, pi_old y pi_ref, reward hacking / crédito parcial, varianza del gradiente

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JdGFdViaOJk) | **Contexto y setup de RL para LMs** | Se repasa cómo mapear estado, acción, reward y policy en language models con outcome rewards verificables, y qué cambia respecto del RL clásico (transiciones conocidas, estados inventados). |
| [05:28](https://www.youtube.com/watch?v=JdGFdViaOJk&t=328s) | **Policy gradient ingenuo y su intuición** | Se deriva el gradiente del expected reward con el truco del log y se interpreta como SFT ponderado por el reward, con el problema de sparse rewards. |
| [10:42](https://www.youtube.com/watch?v=JdGFdViaOJk&t=642s) | **Preguntas: dataset cambiante y rewards** | Se discute por qué el dataset cambia en cada iteración, la diferencia con RLHF con reward model, process rewards y cómo se computa el reward verificable. |
| [15:28](https://www.youtube.com/watch?v=JdGFdViaOJk&t=928s) | **Varianza y baselines** | Con un ejemplo de dos estados se muestra el alto variance del gradiente y cómo restar un baseline B(S) preserva el objetivo y reduce la varianza. |
| [22:22](https://www.youtube.com/watch?v=JdGFdViaOJk&t=1342s) | **Baseline óptimo y congelar parámetros** | Se responde sobre usar una política vieja como baseline y se presenta la forma cerrada del baseline óptimo, con la heurística del expected reward dado S. |
| [26:15](https://www.youtube.com/watch?v=JdGFdViaOJk&t=1575s) | **Advantage function y forma general delta** | Se conecta el baseline con la advantage function y se unifica PPO, GRPO y otros como gradiente del log-policy por un delta basado en el reward. |
| [31:11](https://www.youtube.com/watch?v=JdGFdViaOJk&t=1871s) | **GRPO y la estructura de grupo** | Se explica por qué GRPO surge naturalmente en LMs: varias respuestas por prompt forman un grupo cuyo promedio sirve de baseline. |
| [33:50](https://www.youtube.com/watch?v=JdGFdViaOJk&t=2030s) | **Tarea toy: ordenar números y rewards** | Se define el entorno de sorting con distintas funciones de reward (coincidencia por posición, inclusión más pares ordenados) y sus loopholes. |
| [37:35](https://www.youtube.com/watch?v=JdGFdViaOJk&t=2255s) | **Modelo simple y sampling de respuestas** | Se recorre el código de un modelo mínimo con embeddings y matrices por posición, que decodifica cada posición de forma independiente y muestrea respuestas. |
| [43:21](https://www.youtube.com/watch?v=JdGFdViaOJk&t=2601s) | **Cálculo de deltas: centrar y normalizar** | Se implementan las variantes de delta: reward crudo, centrado, normalizado por desvío estándar (GRPO) y quedarse solo con el máximo. |
| [47:36](https://www.youtube.com/watch?v=JdGFdViaOJk&t=2856s) | **Log probs y loss de policy gradient** | Se calculan los log probs de las respuestas muestreadas y se arma el loss ingenuo, con el delta broadcasteado a todas las posiciones. |
| [50:15](https://www.youtube.com/watch?v=JdGFdViaOJk&t=3015s) | **Ratios, no_grad y discounting** | Se muestra por qué hay que congelar p_old con no_grad al calcular el ratio, y se discute por qué no se descuenta con outcome rewards. |
| [53:28](https://www.youtube.com/watch?v=JdGFdViaOJk&t=3208s) | **Loss de GRPO con clipping y KL penalty** | Se implementa el loss con ratio clippeado entre 1-ε y 1+ε y el KL penalty con un estimador insesgado de menor varianza. |
| [58:16](https://www.youtube.com/watch?v=JdGFdViaOJk&t=3496s) | **Algoritmo completo y loops de entrenamiento** | Se junta todo en el loop externo de sampling y el loop interno de pasos de gradiente, con modelo de referencia, old model y su costo de memoria. |
| [1:04:45](https://www.youtube.com/watch?v=JdGFdViaOJk&t=3885s) | **Preguntas sobre KL y pi_old** | Se discute por qué el KL penalty es contra el modelo de referencia y no contra el old, y qué pasa en la primera iteración del inner loop. |
| [1:08:02](https://www.youtube.com/watch?v=JdGFdViaOJk&t=4082s) | **Resultados experimentales del toy** | Se muestran las corridas con rewards crudos, centrados y normalizados, el efecto del crédito parcial y por qué la loss no es una buena métrica a monitorear. |
| [1:13:12](https://www.youtube.com/watch?v=JdGFdViaOJk&t=4392s) | **Cierre: reward design y sistemas de RL** | Se concluye que RL permite superar datos etiquetados, que diseñar rewards no hackeables es clave y que escalar sistemas de RL (inferencia, múltiples modelos) es más complejo que el pretraining. |
