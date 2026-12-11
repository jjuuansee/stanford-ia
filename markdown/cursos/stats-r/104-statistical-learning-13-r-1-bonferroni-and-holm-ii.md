# Statistical Learning: 13.R.1 Bonferroni and Holm II

**STATS-R — Statistical Learning with R** · Clase 104 de 104 · 13 min · [Ver en YouTube](https://www.youtube.com/watch?v=BLDCLw4ke-Q)

## Resumen

Los profesores explican el false discovery rate (FDR) como alternativa a Bonferroni cuando se hacen miles de tests a la vez, y muestran cómo calcular q-valores con Benjamini-Hochberg tanto con p.adjust como implementándolo a mano en R. Después aplican resampling por permutaciones a un t-test sobre datos de expresión génica para comparar el p-valor empírico con el teórico.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** False discovery rate (FDR), Benjamini-Hochberg, q-valor, p-valor, Family-wise error rate (FWER), Corrección de Bonferroni, p.adjust, Hipótesis múltiples, t-test de dos muestras, Resampling por permutaciones, Distribución nula empírica, Distribución t con 52 grados de libertad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=BLDCLw4ke-Q) | **Carga de 2000 gerentes de fondos y p-valores** | Se cargan los datos de los 2000 fund managers del paquete ISLR2 y se calcula un p-valor para cada uno. |
| [00:30](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=30s) | **q-valores de Benjamini-Hochberg con p.adjust** | Se ajustan los p-valores con p.adjust por Benjamini-Hochberg para obtener q-valores, que sirven como umbral de FDR. |
| [01:03](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=63s) | **Rechazos con umbral FDR de 0.1** | Se muestra cómo elegir rechazar las hipótesis con q-valor menor a 0.1, y el resultado de 146 gerentes con ese criterio. |
| [01:34](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=94s) | **Qué significa controlar el FDR al 10%** | Se interpreta que no más del 10% de los rechazos deberían ser falsos positivos, lo que implica unos 14 o 15 de los 146. |
| [03:10](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=190s) | **Bonferroni frente a FDR: FWER demasiado estricto** | Con Bonferroni no se rechaza ninguna de las 2000 hipótesis porque el control de FWER es mucho más exigente que el de FDR. |
| [03:41](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=221s) | **Implementación manual de Benjamini-Hochberg en R** | Se ordenan los p-valores y se usa which para encontrar el mayor índice que cumple la condición de estar bajo q por j sobre m. |
| [05:14](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=314s) | **Gráfico del corte BH y comparación con Bonferroni** | Se grafican los p-valores ordenados en escala log, se marcan en azul los que se rechazan y se compara con la línea de Bonferroni. |
| [06:56](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=416s) | **Enfoque de resampling y dataset de expresión génica** | Se introduce el enfoque de resampling y se unen los conjuntos de entrenamiento y prueba de un dataset de expresión génica con 83 observaciones y 2308 genes. |
| [08:02](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=482s) | **Selección de las clases 2 y 4 para comparar** | Se eligen las observaciones de las clases 2 y 4, con 29 y 25 muestras respectivamente, para hacer la comparación de un gen. |
| [09:04](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=544s) | **t-test de dos muestras para el gen 11** | Se aplica un t-test de dos muestras con varianzas iguales al gen 11, que da t = -2.09 y un p-valor teórico de 0.04119 bajo la distribución t. |
| [10:09](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=609s) | **Permutaciones para construir la distribución nula empírica** | Se reordenan los datos 10000 veces con sample, se calcula el estadístico de cada reordenamiento y se guardan en el vector Tbs. |
| [11:48](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=708s) | **p-valor por resampling frente al teórico** | El p-valor por resampling (0.0416) casi coincide con el teórico (0.04119), y se compara visualmente la distribución nula teórica con la empírica. |
| [12:51](https://www.youtube.com/watch?v=BLDCLw4ke-Q&t=771s) | **Temas no vistos y despedida del laboratorio** | Se mencionan el test de Tukey y el resampling para FDR como temas del libro que quedaron afuera, y se cierra la clase. |
