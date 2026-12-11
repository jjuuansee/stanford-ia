# Bayesian Networks 6 - Particle Filtering

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 37 de 60 · 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=8sOtXbQIOuE)

## Resumen

La clase presenta el algoritmo de particle filtering para hacer inferencia aproximada de filtrado en Hidden Markov Models cuando el dominio de las variables es muy grande. Lo compara con beam search, explica sus tres pasos (propose, weight y resample) con ejemplos numéricos y una demo de tracking de objetos.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Hidden Markov Model (HMM), Filtering query, Forward-backward, Particle filtering, Partículas (particles), Beam search, Propose, weight, resample, Función de transición, Función de emisión, Remuestreo (resampling), Diversidad de partículas, Sequential Monte Carlo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8sOtXbQIOuE) | **Introducción al modelo HMM de tracking de objetos** | Se presenta el objetivo del algoritmo y se describe la historia probabilística del tracking: posición oculta inicial, transiciones y emisiones ruidosas. |
| [01:38](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=98s) | **Filtering y limitaciones de forward-backward** | Se define la consulta de filtrado condicionada a la evidencia pasada y se explica que forward-backward escala mal cuando el dominio tiene muchos valores. |
| [03:18](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=198s) | **Repaso de beam search como base analógica** | Se recuerda beam search manteniendo K asignaciones parciales y se muestra su ejecución paso a paso sobre el ejemplo del HMM. |
| [06:31](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=391s) | **Problemas de beam search para filtrado** | Se señalan dos fallas: el paso de extensión es costoso al enumerar todo el dominio, y tomar greedy los K mejores reduce la diversidad. |
| [07:35](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=455s) | **Los tres pasos de particle filtering** | Se introduce particle filtering como reemplazo del extend-prune de beam search mediante propose, weight y resample. |
| [08:08](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=488s) | **Propose y weight con ejemplo numérico** | Se muestrean valores de H3 desde la transición y se pesa cada partícula con la probabilidad de la nueva evidencia, con cálculos concretos. |
| [11:17](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=677s) | **Resampling y por qué muestrear en vez de top K** | Se normalizan los pesos, se remuestrea para reasignar recursos a regiones probables y se compara con beam search en distribuciones casi uniformes. |
| [14:31](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=871s) | **Algoritmo final de particle filtering** | Se resume el algoritmo completo: por cada paso de tiempo se proponen, pesan y remuestrean partículas, a diferencia de considerar todas las extensiones. |
| [16:09](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=969s) | **Demo con 100 partículas en el HMM simple** | Se ejecuta el algoritmo con 100 partículas sobre el ejemplo de tres posiciones y se muestra cómo se redistribuyen los conteos en cada paso. |
| [18:19](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=1099s) | **Optimizaciones: guardar solo el último estado** | Para consultas de filtrado basta guardar el valor de la última variable y los conteos de partículas repetidas en lugar de asignaciones completas. |
| [18:53](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=1133s) | **Demo interactiva de tracking en grilla** | Se muestra el tracking de un objeto en una grilla con 10.000 partículas, con transiciones uniformes y emisiones de ruido en caja. |
| [21:29](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=1289s) | **Variantes de ruido de emisión en la demo** | Se comentan emisiones gaussianas y un ruido con distribución uniforme sobre posiciones de cierta paridad, que se pueden probar en la demo. |
| [22:01](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=1321s) | **Resumen de los tres pasos del algoritmo** | Se repasan propose, weight y resample como forma de avanzar el conjunto de partículas y de mantener la diversidad frente a beam search y forward-backward. |
| [23:44](https://www.youtube.com/watch?v=8sOtXbQIOuE&t=1424s) | **Extensiones: sequential Monte Carlo y factor graphs** | Se menciona que particle filtering también se llama sequential Monte Carlo, que funciona en factor graphs generales y que existen extensiones más sofisticadas. |
