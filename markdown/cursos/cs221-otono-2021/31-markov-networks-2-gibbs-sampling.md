# Markov Networks 2 - Gibbs Sampling

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 31 de 60 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=k6aZZF2pk7k)

## Resumen

El video explica Gibbs sampling, un algoritmo aleatorizado para estimar probabilidades marginales en redes de Markov a partir de su factor graph. Muestra cómo se muestrea cada variable condicionada al resto, con ejemplos de object tracking y de denoising de imágenes. Luego compara el método con ICM y analiza cuándo converge y sus limitaciones.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md)

**Conceptos:** Markov network, factor graph, función de partición, probabilidad marginal, Gibbs sampling, muestreo condicional, Iterated Conditional Modes (ICM), estimación de marginales por conteo, denoising de imágenes, convergencia de marginales, Markov Chain Monte Carlo (MCMC)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=k6aZZF2pk7k) | **Introducción a Markov networks y Gibbs sampling** | Se presenta el objetivo de aproximar marginales y cómo un factor graph asigna pesos a cada asignación de variables. |
| [00:39](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=39s) | **Normalización y función de partición** | Se explica cómo convertir pesos en probabilidades dividiendo por la suma de todos los pesos, con el ejemplo de object tracking. |
| [01:11](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=71s) | **Definición de probabilidad marginal** | Se define la marginal de una variable sumando las probabilidades conjuntas de las asignaciones donde esa variable toma un valor dado. |
| [02:13](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=133s) | **Gibbs sampling como búsqueda local aleatorizada** | Se contrasta el recorrido variable por variable con ICM y se explica que Gibbs sampling está pensado para calcular marginales y no para maximizar pesos. |
| [02:49](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=169s) | **Algoritmo: inicialización y ciclo de muestreo** | Se describe la inicialización aleatoria y el recorrido cíclico de las variables, muestreando cada Xi dado el resto de las variables. |
| [04:26](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=266s) | **Muestreo de un valor según la distribución** | Se normalizan los pesos de cada valor posible y se muestrea uno de ellos, visualizado como un dardo sobre el intervalo [0,1]. |
| [05:32](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=332s) | **Agregación de conteos para estimar marginales** | Se incrementan contadores por cada valor observado y la estimación final se obtiene normalizando esos conteos. |
| [06:37](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=397s) | **Demo de object tracking y convergencia práctica** | Se muestra en vivo cómo cambian las asignaciones y cómo las estimaciones de P(x2) se acercan a la marginal verdadera (≈0.61). |
| [09:11](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=551s) | **Planteo del problema de denoising de imágenes** | Se define el problema con píxeles observados y no observados, y un factor que favorece que los vecinos tengan el mismo valor. |
| [10:16](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=616s) | **Cálculo de pesos para un píxel en denoising** | Se calculan los pesos de los valores 0 y 1 para un píxel usando solo los factores que dependen de él y se normalizan para muestrear. |
| [11:51](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=711s) | **Demo interactiva de denoising en el navegador** | Se muestra la herramienta con píxeles observados y no observados, y cómo evoluciona la reconstrucción en cada pasada completa. |
| [12:53](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=773s) | **Marginales, fracción de píxeles faltantes y coherencia** | Se analiza cómo cambian los resultados al visualizar marginales, variar la fracción de píxeles faltantes y ajustar el parámetro de coherencia. |
| [14:29](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=869s) | **Comparación entre ICM y Gibbs sampling** | Se comparan ambos algoritmos: ICM maximiza el peso y puede quedar en óptimos locales, mientras Gibbs muestrea de una distribución. |
| [15:31](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=931s) | **Convergencia de marginales, no de las muestras** | Se explica que las muestras no convergen, pero las estimaciones de marginales sí lo hacen bajo ciertas condiciones, como pesos positivos o conectividad del espacio. |
| [16:33](https://www.youtube.com/watch?v=k6aZZF2pk7k&t=993s) | **Limitaciones, cierre y MCMC** | Se aclara que el caso peor sigue siendo exponencial y que Gibbs sampling es el primer ejemplo de la familia de métodos Markov Chain Monte Carlo. |
