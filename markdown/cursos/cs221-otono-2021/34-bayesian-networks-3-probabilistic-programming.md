# Bayesian Networks 3 - Probabilistic Programming

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 34 de 60 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=ZVk8y1zVoD4)

## Resumen

El video introduce la programación probabilística como una forma de definir redes bayesianas escribiendo programas que simulan el proceso generativo de los datos. Muestra cómo un programa corto equivale a la distribución conjunta de la red y recorre ejemplos clásicos como modelos de Markov, HMM, naive Bayes, LDA y el stochastic block model. Cierra con la idea de pensar primero en las cantidades de interés y después en cómo generan los datos observados.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Redes bayesianas, Programa probabilístico, Distribución conjunta, Proceso generativo, Distribución de Bernoulli, Inferencia probabilística, Cadena de Markov, Hidden Markov model (HMM), Naive Bayes, Latent Dirichlet allocation (LDA), Stochastic block model, Inferencia condicional

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ZVk8y1zVoD4) | **Repaso de redes bayesianas y objetivo del módulo** | Se recuerda que una red bayesiana define una distribución conjunta a partir de distribuciones condicionales locales y se presenta la idea de describirla con programas. |
| [01:11](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=71s) | **Primer programa probabilístico con variables B, E y A** | Se escribe un programa corto con muestras Bernoulli para B y E, y A igual a B o E, que equivale a la red y a su ecuación. |
| [02:15](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=135s) | **El programa como definición matemática de una distribución** | Se explica que un programa probabilístico produce asignaciones a las variables y que la probabilidad de cada asignación es la distribución conjunta. |
| [02:47](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=167s) | **Modelo de Markov para seguimiento de un objeto** | Un objeto se mueve a la derecha o hacia abajo con cierta probabilidad en cada paso, y la demo muestra cómo cambian las trayectorias según alpha. |
| [04:54](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=294s) | **Condicionar trayectorias con evidencia en el modelo** | Se fija x10 en un valor observado y se muestrean solo las trazas del programa compatibles con esa evidencia, visualizando la distribución condicional. |
| [05:24](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=324s) | **Modelo de lenguaje n-gram como red bayesiana** | Cada palabra se genera condicionada a la anterior, lo que da un modelo bigram usado para puntuar oraciones en reconocimiento de voz y traducción. |
| [06:27](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=387s) | **Hidden Markov model para seguimiento con sensores** | Se describen los estados ocultos de ubicación y las lecturas del sensor generadas en cada paso, y la pregunta típica de dónde está el objeto dado el sensor. |
| [07:29](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=449s) | **Factorial HMM para seguimiento de múltiples objetos** | Se generaliza el HMM con dos objetos que comparten una única lectura de sensor en cada paso de tiempo. |
| [08:33](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=513s) | **Naive Bayes para clasificación de documentos** | Se genera primero una clase para el documento y luego cada palabra de forma independiente dada la clase, y se pregunta por la etiqueta a partir del texto. |
| [09:36](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=576s) | **Latent Dirichlet allocation y modelado de temas** | Un documento tiene una distribución sobre varios temas, cada palabra se genera a partir de un tema y se busca inferir los temas de cada palabra y del documento. |
| [11:16](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=676s) | **Red de diagnóstico con enfermedades y síntomas** | Las enfermedades generan la activación de los síntomas, y para diagnosticar se consulta qué enfermedades son probables dados los síntomas reportados, ignorando los que faltan. |
| [12:21](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=741s) | **Stochastic block model para redes sociales** | Cada persona tiene un tipo y la probabilidad de que dos personas estén conectadas depende solo de los tipos de ambas, y se busca inferir los tipos a partir de la red. |
| [13:57](https://www.youtube.com/watch?v=ZVk8y1zVoD4&t=837s) | **Paradigma generativo: de las cantidades de interés a los datos** | Se resume que muchos modelos siguen la idea de que variables ocultas H generan los datos observados E, invirtiendo el enfoque habitual de clasificación que parte de las entradas. |
