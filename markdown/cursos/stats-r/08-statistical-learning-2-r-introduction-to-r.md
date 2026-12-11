# Statistical Learning: 2.R Introduction to R

**STATS-R — Statistical Learning with R** · Clase 8 de 104 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=L03A81OgLlk)

## Resumen

Introducción práctica a R y RStudio: el profesor muestra cómo crear y subsetear vectores y matrices, ls y rm, generar datos aleatorios con runif y rnorm, y hacer gráficos base con par(mfrow). Cierra con la lectura de un CSV, el uso de data frames, $ y attach(), y un boxplot de cilindros contra millas por galón.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** R y RStudio, Vectores, Operaciones vectorizadas, Subsetting con índices negativos, Matrices y drop = FALSE, Generación de datos aleatorios (runif, rnorm), Gráficos base y par(mfrow), read.csv, Data frames y summary(), Acceso con $ y attach(), Search path, Boxplot

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=L03A81OgLlk) | **R y RStudio como entorno de análisis** | Se presenta R como herramienta central del curso, gratuita y muy capaz, y RStudio como entorno para correrlo y armar presentaciones. |
| [01:33](https://www.youtube.com/watch?v=L03A81OgLlk&t=93s) | **Creación de vectores y ayuda con ?** | Se crean vectores con c() y seq(), se consulta la ayuda con ? y se muestran las operaciones elemento a elemento entre vectores. |
| [03:41](https://www.youtube.com/watch?v=L03A81OgLlk&t=221s) | **Subsetting de vectores** | Se accede a elementos con corchetes, se usan rangos y se eliminan elementos con índices negativos. |
| [04:45](https://www.youtube.com/watch?v=L03A81OgLlk&t=285s) | **Matrices: creación y subsetting** | Se crea una matriz con matrix(), se subsetea por filas y columnas, y se usa drop = FALSE para conservar la forma matricial. |
| [06:48](https://www.youtube.com/watch?v=L03A81OgLlk&t=408s) | **Revisar y limpiar el espacio de trabajo** | Se usan ls() para listar los objetos de la sesión, dim() para las dimensiones y rm() para borrar variables. |
| [07:19](https://www.youtube.com/watch?v=L03A81OgLlk&t=439s) | **Generación de datos aleatorios** | Se generan datos para simulaciones con runif() (uniformes) y rnorm() (normales estándar), y se grafican. |
| [07:52](https://www.youtube.com/watch?v=L03A81OgLlk&t=472s) | **Gráficos base en R** | Se comenta el diseño de los gráficos de R, se personalizan con símbolos y etiquetas de ejes, y se arman paneles con par(mfrow). |
| [09:59](https://www.youtube.com/watch?v=L03A81OgLlk&t=599s) | **Lectura de datos desde CSV** | Se importan datos exportados desde Excel con read.csv(), y se verifican columnas, dimensiones (397 por 9) y clase del objeto. |
| [11:01](https://www.youtube.com/watch?v=L03A81OgLlk&t=661s) | **Data frames y summary()** | Se explica que un data frame mezcla tipos de variables como factores y continuas, y summary() resume cada columna. |
| [12:05](https://www.youtube.com/watch?v=L03A81OgLlk&t=725s) | **Acceso a columnas con $** | Se accede a columnas de la lista Auto con el operador $ y se grafica cylinders contra mpg. |
| [12:35](https://www.youtube.com/watch?v=L03A81OgLlk&t=755s) | **attach() y el search path** | attach() pone las columnas del data frame al alcance por nombre, y search() muestra los entornos cargados, incluidos los paquetes. |
| [13:40](https://www.youtube.com/watch?v=L03A81OgLlk&t=820s) | **Boxplot de cilindros contra mpg** | Con las variables ya accesibles por nombre se hace un boxplot de mpg por cada nivel de cylinders, como resumen unidimensional por grupo. |
