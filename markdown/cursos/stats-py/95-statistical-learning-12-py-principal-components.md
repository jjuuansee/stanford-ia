# Statistical Learning: 12.Py Principal Components

**STATS-PY — Statistical Learning with Python** · Clase 95 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=3zpISnhksqQ)

## Resumen

Es el lab del capítulo 12 de aprendizaje no supervisado: se usa PCA sobre el dataset USArrests (crímenes por estado y población urbana), con estandarización previa, scores, componentes y biplot. También se muestra cómo leer la varianza explicada y cómo graficarla, y se cierra mencionando matrix completion como tarea para hacer por cuenta propia.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** PCA (Principal Component Analysis), Aprendizaje no supervisado, Estandarización con StandardScaler, Scores de componentes principales, Vectores de dirección (loadings), Biplot, Ambigüedad de signo en componentes, Varianza explicada y proporción acumulada, Dataset USArrests, Matrix completion

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3zpISnhksqQ) | **Presentación del lab y librerías del capítulo 12** | Se anuncia el lab de aprendizaje no supervisado (PCA y clustering) y se importan las librerías necesarias, incluidas funciones del paquete ISLP. |
| [00:30](https://www.youtube.com/watch?v=3zpISnhksqQ&t=30s) | **Carga del dataset USArrests desde R** | Se usa get_rdataset para traer USArrests desde R y se explica que permite comparar métodos entre ambos lenguajes. |
| [01:01](https://www.youtube.com/watch?v=3zpISnhksqQ&t=61s) | **Descripción de las variables de USArrests** | Se describen las cuatro variables (murder, assault, rape y porcentaje urbano) con los 50 estados como filas, y se explica para qué sirve PCA en datasets anchos. |
| [02:06](https://www.youtube.com/watch?v=3zpISnhksqQ&t=126s) | **Medias y varianzas: por qué estandarizar** | Se calculan medias y varianzas, y se explica que PCA es sensible a la escala porque busca combinaciones lineales de máxima varianza. |
| [03:13](https://www.youtube.com/watch?v=3zpISnhksqQ&t=193s) | **Estandarización y ajuste de PCA en sklearn** | Se centran y escalan los datos con StandardScaler y luego se ajusta PCA; se aclara que al ser un transformer el fit recibe solo X porque no hay variable respuesta. |
| [04:17](https://www.youtube.com/watch?v=3zpISnhksqQ&t=257s) | **Medias nulas, scores y vectores de dirección** | Se verifica que las medias son cero tras la estandarización y se extraen los scores con transform y los componentes, que son los vectores de dirección de cada PC. |
| [05:56](https://www.youtube.com/watch?v=3zpISnhksqQ&t=356s) | **Biplot: scores y coeficientes en un mismo gráfico** | Se arma el biplot, que muestra a la vez los scores de las observaciones y segmentos que representan los coeficientes de cada variable. |
| [07:02](https://www.youtube.com/watch?v=3zpISnhksqQ&t=422s) | **Ambigüedad de signo y reproducción del gráfico del libro** | Se explica que cada componente tiene solución salvo signo, y se invierte el signo del segundo componente para igualar la figura del libro. |
| [07:33](https://www.youtube.com/watch?v=3zpISnhksqQ&t=453s) | **Interpretación de los ejes del biplot** | Se interpreta que el primer eje mide violencia (crimen violento) y el segundo el grado de urbanización, según la alineación de cada variable con los ejes. |
| [08:04](https://www.youtube.com/watch?v=3zpISnhksqQ&t=484s) | **Varianza de cada componente y su suma** | Se calcula la varianza de cada componente, que es decreciente, y se muestra que la suma coincide con la varianza original total (4 variables estandarizadas). |
| [09:07](https://www.youtube.com/watch?v=3zpISnhksqQ&t=547s) | **Proporción de varianza explicada por componente** | Se calcula el porcentaje de varianza explicada: el primer componente explica el 62% y el segundo un 28% adicional, con los dos restantes bastante menores. |
| [09:39](https://www.youtube.com/watch?v=3zpISnhksqQ&t=579s) | **Gráficos de varianza explicada con subplots** | Se arman dos gráficos lado a lado (proporción y proporción acumulada) usando %%capture para mostrar la figura completa al final. |
| [10:42](https://www.youtube.com/watch?v=3zpISnhksqQ&t=642s) | **Magics de IPython y cierre del capítulo** | Se explican los magics de IPython como %%capture y el magic de R, y se deja como tarea leer la sección de matrix completion usando PCA para rellenar datos faltantes. |
