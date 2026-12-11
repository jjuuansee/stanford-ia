# Statistical Learning: 12.Py Application: NCI60 Data

**STATS-PY — Statistical Learning with Python** · Clase 97 de 108 · 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=aygQSHAbMFQ)

## Resumen

La clase aplica PCA y clustering jerárquico a un dataset de microarray del NCI60 (paquete ISLP), con 64 tumores y unos 7000 features. Se evalúa si las componentes principales y los clusters reproducen los tipos de cáncer conocidos, usando las etiquetas sólo como validación visual.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** PCA (análisis de componentes principales), Scores de componentes, Varianza explicada, Scree plot, Clustering jerárquico, Dendrograma, Complete linkage, Single linkage, Average linkage, Chaining, Microarray (NCI60), Validación visual con etiquetas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=aygQSHAbMFQ) | **Presentación del dataset NCI60 de microarray** | Se introduce el lab final, que aplica PCA y clustering a un dataset de microarray de ISLP, más grande que los ejemplos de juguete. |
| [00:30](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=30s) | **64 tumores y 7000 features: estructura de los datos** | Se describe la matriz de 64 casos de tipos de cáncer con unas 7000 mediciones de microarray por tumor, y la idea de usar las etiquetas sólo para validar visualmente. |
| [02:07](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=127s) | **Máximo de componentes principales posibles** | Con 64 observaciones, PCA da como máximo 63 componentes y no 7000, y no hace falta conservarlas todas. |
| [03:07](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=187s) | **PCA con escalado y scatter plots por etiqueta** | Se escalan los datos aunque todas las mediciones tengan la misma unidad, se calculan los scores con fit_transform y se grafican PC1 vs PC2 y PC3 coloreadas por tipo de cáncer. |
| [04:44](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=284s) | **Varianza explicada y elección de componentes** | PC1 explica cerca del 15% de la varianza, bastante para 7000 variables, y el scree plot sugiere un codo alrededor de 7 componentes (cerca del 40% acumulado). |
| [06:50](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=410s) | **Clustering jerárquico en genómica** | La idea es que, al cortar el dendrograma, los clusters coincidan con los tipos de cáncer; este método es muy popular en genómica porque da una forma de mirar datos tan anchos. |
| [07:20](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=440s) | **Complete linkage: clusters bien definidos** | Con complete linkage aparecen barras largas y grupos claros: los tumores de colon y los de leucemia se separan bien. |
| [08:24](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=504s) | **Single linkage y el efecto chaining** | Single linkage no tiene un corte natural porque los merges agregan puntos sueltos a un cluster grande, fenómeno llamado chaining. |
| [09:26](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=566s) | **Average linkage como punto intermedio** | Average linkage queda entre complete y single: tiene rangos posibles para cortar, pero menos claros que complete. |
| [09:56](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=596s) | **Corte en 4 clusters y comparación con etiquetas** | Se corta el dendrograma a altura 140 y se revisa qué tipos de tumor quedan en cada color: el morado es sobre todo leucemia, el rojo sobre todo colon y un cluster verde mezcla con mayoría de breast. |
| [10:59](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=659s) | **Límites: 4 clusters frente a 13 tipos de cáncer** | Cortar en 4 grupos necesariamente mezcla clases, y con sólo 64 muestras y 7000 medidas no se puede esperar una separación perfecta. |
| [12:03](https://www.youtube.com/watch?v=aygQSHAbMFQ&t=723s) | **Cierre: K-means queda como tarea offline** | Se aclara que el lab también incluye K-means, que queda para hacer por cuenta propia, y que el clustering jerárquico es más común en este tipo de datos. |
