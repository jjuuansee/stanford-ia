# Statistical Learning: 8.1 Tree based methods

**STATS-PY — Statistical Learning with Python** · Clase 59 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=QNnayf--_yk)

## Resumen

La clase presenta los métodos basados en árboles de decisión para regresión y clasificación, desde CART (años 80) hasta su uso como bloques de ensambles. Explica cómo un árbol divide el espacio de predictores con un ejemplo de salarios de beisbolistas, y cómo el algoritmo greedy top-down elige los cortes minimizando la suma de cuadrados.

**Temas:** [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** Árboles de decisión, CART, Estratificación del espacio de predictores, Nodos terminales e internos, Suma de cuadrados residual (RSS), Algoritmo greedy top-down, Predicción como promedio por región, Poda del árbol, Interpretabilidad vs. poder predictivo, Ensambles: bagging, random forest y boosting

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=QNnayf--_yk) | **Presentación del capítulo y origen de CART** | Se introduce el tema de árboles para regresión y clasificación y se cuenta el origen de CART con Breiman y Friedman en los años 80. |
| [01:38](https://www.youtube.com/watch?v=QNnayf--_yk&t=98s) | **Ventajas y limitaciones de los árboles** | Los árboles son simples e interpretables, pero como predictores solos no son competitivos, y mejoran al combinarse en ensambles. |
| [02:10](https://www.youtube.com/watch?v=QNnayf--_yk&t=130s) | **Idea de estratificar el espacio de predictores** | Con el dataset de beisbolistas se busca separar salarios altos y bajos cortando el espacio de años en la liga y cantidad de hits. |
| [04:17](https://www.youtube.com/watch?v=QNnayf--_yk&t=257s) | **Interpretación del árbol de salarios** | Se lee el árbol de salarios: primero corta por años en la liga (4.5) y luego por hits (117.5) en el ramo derecho, con predicciones como promedio del log-salario. |
| [06:55](https://www.youtube.com/watch?v=QNnayf--_yk&t=415s) | **Construcción automática, poda y terminología** | El algoritmo crece un árbol grande y luego lo poda, y se definen los términos de nodos terminales (hojas) e internos. |
| [08:31](https://www.youtube.com/watch?v=QNnayf--_yk&t=511s) | **Árbol asimétrico y simplicidad frente al error** | Se muestra que el árbol no es simétrico porque los hits importan solo para quienes tienen más experiencia, y que su simplicidad lo hace fácil de explicar pero con error de predicción alto. |
| [10:04](https://www.youtube.com/watch?v=QNnayf--_yk&t=604s) | **Problema formal: particiones en cajas por RSS** | Se plantea encontrar regiones rectangulares que minimicen la variación de las observaciones alrededor de la media de cada caja. |
| [12:12](https://www.youtube.com/watch?v=QNnayf--_yk&t=732s) | **Inviabilidad computacional y enfoque greedy** | Encontrar las mejores cajas es computacionalmente inviable, por lo que los árboles usan una aproximación top-down y greedy que elige el mejor corte local en cada paso. |
| [12:44](https://www.youtube.com/watch?v=QNnayf--_yk&t=764s) | **Crecimiento recursivo del árbol paso a paso** | Desde el nodo raíz con todos los datos se busca el predictor y el punto de corte que más reduce la suma de cuadrados, y el proceso se repite en cada rama. |
| [14:20](https://www.youtube.com/watch?v=QNnayf--_yk&t=860s) | **Criterio de parada y tamaño del árbol** | Se plantea la pregunta de cuándo detener el crecimiento: si conviene un árbol pequeño de pocos nodos o uno más grande que luego se pode. |
