# Vector Comparison

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 6 de 63 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=eKvbYOc2rOs)

## Resumen

El video compara métodos para medir la distancia o similitud entre vectores de palabras, como Euclidean distance, cosine distance y otras medidas de matching y probabilísticas. Muestra cómo la normalización L2 cambia qué información del espacio se conserva y qué criterios formales (simetría, identidad y triangle inequality) debe cumplir una métrica. Cierra con una advertencia sobre los resultados poco intuitivos de la función Neighbors con el espacio vectorial sin ajustar.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Espacio vectorial de conteos, Frecuencia bruta vs. perfil proporcional, Distancia euclidiana, Normalización L2, Similitud coseno, Coeficientes de matching (Jaccard, Dice, Overlap), Divergencia KL y Jensen-Shannon, Métrica de distancia propia, Desigualdad triangular, Equivalencia de ranking entre métricas, Función Neighbors

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=eKvbYOc2rOs) | **Ejemplo de juguete y dos perspectivas sobre frecuencia** | Se presenta un espacio vectorial pequeño con tres palabras (A, B, C) y dos dimensiones, y se muestran dos maneras de ver la similitud: por frecuencia bruta y por proporciones. |
| [01:35](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=95s) | **Distancia euclidiana en el espacio de ejemplo** | Se define la distancia euclidiana como la raíz de la suma de diferencias al cuadrado y se muestra que favorece la frecuencia bruta, uniendo B y C. |
| [02:39](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=159s) | **Normalización por longitud L2** | Se explica cómo dividir cada vector por su norma L2 cambia el espacio, acercando A y B y capturando el perfil proporcional. |
| [03:42](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=222s) | **Similitud y distancia coseno** | Se define la similitud coseno como el producto punto dividido por el producto de las normas L2, y la distancia como 1 menos esa similitud, midiendo ángulos entre vectores. |
| [04:46](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=286s) | **Relación entre coseno y normalización L2** | Se muestra que el coseno produce los mismos valores con o sin el paso de normalización L2, porque ese efecto ya está incluido en el denominador. |
| [05:50](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=350s) | **Métodos de matching y probabilísticos** | Se presentan Jaccard, Dice y Overlap como métodos de matching, y la divergencia KL con sus variantes simétricas y Jensen-Shannon como métodos probabilísticos. |
| [06:53](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=413s) | **Requisitos para una métrica de distancia propia** | Se enumeran las tres propiedades necesarias: simetría, distancia cero entre vectores idénticos y cumplimiento de la desigualdad triangular, y se señala que KL divergence no es simétrica. |
| [07:26](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=446s) | **El coseno no cumple la desigualdad triangular** | Con un ejemplo simple se muestra que la distancia coseno sin corregir viola la desigualdad triangular, aunque el problema es fácil de corregir. |
| [07:59](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=479s) | **Elegir métricas propias y coseno corregido** | Si se priorizan métricas propias, quedan Euclidean, Jaccard para binarios y Jensen-Shannon para probabilidades, y se propone una versión corregida del coseno que sí cumple las tres propiedades. |
| [08:29](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=509s) | **Comparación empírica del coseno corregido y el simple** | Sobre vectores muestreados de un VSM, la correlación entre ambas versiones del coseno es casi perfecta, así que para comparar rankings conviene usar la versión más simple. |
| [08:59](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=539s) | **Generalizaciones y equivalencias en el ranking** | Euclidean y coseno con vectores normalizados en L2 dan el mismo ranking, y Jaccard y Dice también son equivalentes en ranking, aunque Euclidean sobre conteos crudos favorece la frecuencia. |
| [09:31](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=571s) | **Normalización L2 y distribuciones por filas** | Se advierte que la normalización L2 y la conversión a distribuciones de probabilidad pueden ocultar la cantidad de evidencia, afectando la confiabilidad de coseno, Euclidean y KL. |
| [10:02](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=602s) | **Valor de la frecuencia bruta y su balance** | Se concluye que la frecuencia cruda aporta información valiosa, que se pierde al abstraerla, y que balancear esas presiones competitivas es difícil. |
| [10:34](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=634s) | **Utilidades del repositorio y función Neighbors** | Se presentan las utilidades del repositorio del curso para distancias y normalización, y la función Neighbors del módulo VSM, que rankea el vocabulario respecto de una palabra objetivo. |
| [11:04](https://www.youtube.com/watch?v=eKvbYOc2rOs&t=664s) | **Vecinos de 'bad' y anticipo de mejoras** | Se muestran los vecinos de 'bad' con coseno y Jaccard, se señala que no son muy intuitivos y se anticipa que el curso va a ajustar y mejorar los espacios vectoriales. |
