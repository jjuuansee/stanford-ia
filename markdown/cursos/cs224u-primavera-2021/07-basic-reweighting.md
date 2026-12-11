# Basic Reweighting

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 7 de 63 · 16 min · [Ver en YouTube](https://www.youtube.com/watch?v=dv559tVBQRk)

## Resumen

Christopher Potts presenta esquemas de reweighting para matrices de co-ocurrencia en representaciones distribucionales de palabras, con el objetivo de amplificar asociaciones importantes y poco comunes y atenuar las triviales. Compara normalización L2, observed over expected, PMI, PPMI, t-test y TF-IDF según cómo se alejan de los conteos crudos y qué distribución de valores producen. Cierra con recomendaciones y un ejemplo con PPMI sobre la matriz yelp5.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** reweighting, normalización L2, observed over expected, PMI (pointwise mutual information), PPMI (positive PMI), log de 0 como 0, TF-IDF, t-test para reweighting, matrices palabra-documento vs palabra-palabra, distribución sesgada de conteos, correlación entre conteos y valores reponderados, independencia estadística como referencia

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=dv559tVBQRk) | **Objetivos del reweighting en matrices de conteo** | Se plantea que los conteos crudos son un proxy pobre del significado y que conviene amplificar asociaciones importantes sin filtrar vocabulario a priori. |
| [02:09](https://www.youtube.com/watch?v=dv559tVBQRk&t=129s) | **Normalización L2 y distribución de probabilidad** | Se explican dos esquemas que sólo miran el contexto de la fila, dividiendo cada valor por la norma L2 o por la suma de la fila. |
| [03:11](https://www.youtube.com/watch?v=dv559tVBQRk&t=191s) | **Observed over expected: definición y ejemplo** | Se define el valor esperado como producto de sumas de fila y columna dividido el total, y se calcula con una matriz pequeña el caso de 'keep tabs' y 'enjoy tabs'. |
| [05:45](https://www.youtube.com/watch?v=dv559tVBQRk&t=345s) | **PMI como observed over expected en log** | Se presenta PMI como el logaritmo del cociente entre lo observado y lo esperado, y su versión probabilística con tabla conjunta y marginales. |
| [07:21](https://www.youtube.com/watch?v=dv559tVBQRk&t=441s) | **Ejemplo de PMI y riesgo de amplificar ruido** | Se muestra cómo una celda con conteo 1 en fila y columna poco frecuentes obtiene el PMI más alto, lo que puede ser señal importante o error en los datos. |
| [07:54](https://www.youtube.com/watch?v=dv559tVBQRk&t=474s) | **PPMI y el problema del log de cero** | Se argumenta que asignar 0 a los conteos nulos en PMI es incoherente, y se propone PPMI, que lleva los valores negativos a 0. |
| [08:58](https://www.youtube.com/watch?v=dv559tVBQRk&t=538s) | **t-test y TF-IDF en recuperación de información** | Se introduce el t-test como esquema útil que se trabaja en la primera tarea y se describe TF-IDF con término, IDF y su uso típico sobre matrices palabra-documento. |
| [10:02](https://www.youtube.com/watch?v=dv559tVBQRk&t=602s) | **Por qué TF-IDF falla en matrices densas** | Se explica que en matrices palabra-palabra densas algunas palabras co-ocurren con todas las demás, dando IDF igual a 0, por lo que conviene usarlo sólo con matrices dispersas. |
| [10:33](https://www.youtube.com/watch?v=dv559tVBQRk&t=633s) | **Alternativa: distancias coseno entre pares de palabras** | Se menciona como enfoque muy distinto, calculando la distancia coseno entre todos los pares de palabras para formar una nueva matriz. |
| [11:04](https://www.youtube.com/watch?v=dv559tVBQRk&t=664s) | **Comparación de distribuciones sobre la matriz giga5** | Se muestran histogramas de los conteos crudos y de los valores reponderados, señalando que los crudos tienen una cola larga y un fuerte sesgo hacia 0. |
| [12:07](https://www.youtube.com/watch?v=dv559tVBQRk&t=727s) | **Distribuciones de L2, OE, TF-IDF y PMI** | Se compara la forma de las distribuciones: L2 y probabilidades siguen sesgadas, OE tiene rango muy amplio y TF-IDF mantiene el sesgo, mientras PMI se parece a una normal acotada. |
| [13:09](https://www.youtube.com/watch?v=dv559tVBQRk&t=789s) | **PMI y PPMI como distribuciones tratables** | Se concluye que PMI y PPMI son buenas opciones porque se apartan de los conteos crudos y dan una distribución más manejable para métodos posteriores. |
| [13:40](https://www.youtube.com/watch?v=dv559tVBQRk&t=820s) | **Correlación entre conteos originales y valores reponderados** | Se analiza qué esquemas tienen baja correlación con los conteos y cuáles usan bien el rango de valores, destacando que PMI y PPMI son los más significativos. |
| [14:41](https://www.youtube.com/watch?v=dv559tVBQRk&t=881s) | **Resumen de principios y compromisos del reweighting** | Se recuerda que los esquemas comparan la celda con lo esperado por fila y columna, que las probabilidades borran la magnitud del conteo y que PMI amplifica celdas pequeñas. |
| [15:45](https://www.youtube.com/watch?v=dv559tVBQRk&t=945s) | **Advertencias sobre TF-IDF y cierre metodológico** | Se sugiere precaución con TF-IDF en el contexto del curso, dado que castiga palabras frecuentes en muchos documentos y se comporta mal en matrices densas. |
| [16:17](https://www.youtube.com/watch?v=dv559tVBQRk&t=977s) | **Ejemplo con PPMI sobre la matriz yelp5** | Se muestra que los vecinos de 'bad' sin reweighting no son semánticamente coherentes, mientras que tras aplicar PPMI aparecen vecinos más coherentes. |
