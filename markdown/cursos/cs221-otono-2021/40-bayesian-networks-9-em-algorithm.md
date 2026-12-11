# Bayesian Networks 9 - EM Algorithm

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 40 de 60 · 37 min · [Ver en YouTube](https://www.youtube.com/watch?v=CPVFJBd-Qcg)

## Resumen

La clase presenta el algoritmo EM (Expectation-Maximization) para estimar los parámetros de una red bayesiana cuando hay variables no observadas, comparándolo con K-means y mostrando un ejemplo numérico con calificaciones de películas. Luego aplica EM con un HMM al decifrado de un cifrado por sustitución, implementado en Python, y cierra con aplicaciones y la relación con variational inference.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Variables ocultas (hidden variables), Máxima verosimilitud marginal, Algoritmo EM, Paso E (inferencia probabilística), Paso M (conteos fraccionarios y normalización), Relación con K-means, Modelo oculto de Markov (HMM), Forward-backward (smoothing), Cifrado por sustitución, Decifrado con EM, Variational inference

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=CPVFJBd-Qcg) | **Aprender redes bayesianas con variables no observadas** | Se plantea el problema de aprender una red bayesiana cuando no se observa el género de las películas, usando el ejemplo de las calificaciones de Jim y Martha. |
| [01:42](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=102s) | **Principio de máxima verosimilitud marginal** | Se formula el objetivo de maximizar la probabilidad de los datos observados marginalizando las variables ocultas. |
| [03:19](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=199s) | **EM como generalización de K-means** | Se describe el algoritmo EM como un proceso iterativo entre pasos E y M, análogo a la asignación de clusters y los centroides de K-means. |
| [06:29](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=389s) | **Ejemplo numérico de una iteración de EM** | Se recorre a mano un paso E y un paso M sobre dos ejemplos de calificaciones, calculando pesos fraccionarios y nuevos parámetros. |
| [13:55](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=835s) | **Decifrado de cifrados por sustitución** | Se presenta el cifrado Copiale y el funcionamiento de un cifrado por sustitución, con la tabla de sustitución como incógnita. |
| [16:04](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=964s) | **Modelo HMM generativo para el decifrado** | Se define el modelo generativo con texto plano oculto, transiciones tipo bigram estimadas con inglés y emisiones que representan la sustitución. |
| [19:47](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=1187s) | **Pasos E y M aplicados al HMM** | Se explica que el paso E usa forward-backward para calcular los smoothing queries y el paso M reestima la tabla de emisiones con conteos fraccionarios. |
| [22:26](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=1346s) | **Código: inicialización y transiciones del HMM** | Se cargan los datos, se inicializan las probabilidades iniciales y de transición a partir de texto en inglés, y se preparan las emisiones uniformes. |
| [27:24](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=1644s) | **Código: bucle EM con forward-backward** | Se implementa el bucle de EM que en cada iteración ejecuta forward-backward, imprime la mejor estimación y actualiza las emisiones por conteo. |
| [33:41](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=2021s) | **Resultados del decifrado y comparación con el texto real** | Se observa cómo la salida evoluciona hacia palabras reconocibles y se la compara con un fragmento de El Principito. |
| [34:43](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=2083s) | **Resumen de EM y del objetivo de máxima verosimilitud** | Se resume que EM optimiza la verosimilitud marginal iterando entre inferencia de variables ocultas y estimación de parámetros, como un problema de huevo y gallina. |
| [35:47](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=2147s) | **Inferencia posterior y aplicaciones de EM** | Se muestra la flexibilidad de las redes bayesianas para responder consultas en test y se mencionan aplicaciones como filogenia y etiquetado con crowdsourcing. |
| [36:48](https://www.youtube.com/watch?v=CPVFJBd-Qcg&t=2208s) | **EM, variational inference y autoencoders variacionales** | Se explica que EM es el caso canónico de variational inference y que el VAE usa un encoder neuronal como distribución q. |
