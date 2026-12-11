# Lecture 15.1 - Deep Generative Models for Graphs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 37 de 47 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=IMpkHvQ0LA4)

## Resumen

La clase introduce la generación de grafos como tarea de machine learning: aprender una distribución a partir de grafos reales para muestrear nuevos grafos parecidos. Presenta dos tareas (generación realista y generación dirigida por objetivos) y plantea el marco formal de máxima verosimilitud con un modelo autorregresivo que trata al grafo como una secuencia de acciones.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** generación de grafos, deep graph decoders, p_data y p_model, máxima verosimilitud (maximum likelihood estimation), density estimation, muestreo desde ruido, modelo autorregresivo, regla de la cadena, generación realista vs. goal-directed, redes complejas y preferential attachment

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=IMpkHvQ0LA4) | **Introducción a la generación de grafos y aplicaciones** | Se define la generación de grafos como aprender a crear grafos sintéticos parecidos a los reales, con ejemplos como moléculas, materiales, redes sociales, rutas y instancias de SAT. |
| [02:09](https://www.youtube.com/watch?v=IMpkHvQ0LA4&t=129s) | **Modelos clásicos de generación de grafos** | Se repasan las propiedades de las redes complejas (degree distributions de ley de potencia, small world) y los dos enfoques previos: modelos mecanicistas como preferential attachment y modelos estadísticos con grupos sociales latentes. |
| [04:15](https://www.youtube.com/watch?v=IMpkHvQ0LA4&t=255s) | **Deep graph encoders frente a deep graph decoders** | Se contrasta el encoder, que comprime un grafo en embeddings, con el decoder, que expande un vector pequeño de ruido hasta generar el grafo completo. |
| [05:50](https://www.youtube.com/watch?v=IMpkHvQ0LA4&t=350s) | **Dos tareas: generación realista y dirigida por objetivos** | Se distinguen la generación realista, que imita un conjunto de grafos dado, y la generación goal-directed, que optimiza una función objetivo black box, como la solubilidad o la no toxicidad de una molécula. |
| [07:28](https://www.youtube.com/watch?v=IMpkHvQ0LA4&t=448s) | **Formulación del problema: p_data y p_model** | Se plantea que los grafos son muestras de una distribución desconocida p_data, y que el objetivo es aprender una distribución p_model parametrizada por theta que la aproxime y permita muestrear. |
| [10:04](https://www.youtube.com/watch?v=IMpkHvQ0LA4&t=604s) | **Máxima verosimilitud y estimación de densidad** | Se explica elegir los parámetros theta que maximizan la log-likelihood de los grafos observados, y se señala que p_model tiene que ser lo bastante flexible para modelar p_data. |
| [12:12](https://www.youtube.com/watch?v=IMpkHvQ0LA4&t=732s) | **Muestreo desde ruido con redes neuronales** | Se describe generar muestras partiendo de una semilla de ruido gaussiano y expandiéndola con una función f implementada por redes neuronales profundas hasta obtener un grafo completo. |
| [12:43](https://www.youtube.com/watch?v=IMpkHvQ0LA4&t=763s) | **Modelos autorregresivos y regla de la cadena** | Se justifica el uso de un modelo autorregresivo que descompone la distribución conjunta en un producto de condicionales, usando la regla de la cadena sin pérdida de generalidad. |
| [14:50](https://www.youtube.com/watch?v=IMpkHvQ0LA4&t=890s) | **Grafo como secuencia de acciones de generación** | Se propone representar un grafo como una secuencia de acciones (agregar nodo, agregar arista), donde la probabilidad de cada acción depende de todas las anteriores. |
