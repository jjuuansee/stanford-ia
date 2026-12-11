# Statistical Learning: 2.Py Indexing and Dataframes

**STATS-PY — Statistical Learning with Python** · Clase 12 de 108 · 10 min · [Ver en YouTube](https://www.youtube.com/watch?v=Zcb-1JmmO_U)

## Resumen

La clase es el segundo video del lab de Statistical Learning en Python. Se saltean varias partes del lab por falta de tiempo y se enfoca en los data frames de Pandas: cómo leer un CSV, manejar valores faltantes, indexar filas y columnas, y graficar desde un data frame.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Data frame, Pandas, CSV, Arrays vs. data frames, Tipos de columna (float, object), Valores faltantes, dropna, Indexación por columnas, Slices, Filtro booleano, Método plot de un data frame, Exception

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Zcb-1JmmO_U) | **Salteo de partes del lab y tabla de contenidos** | Se explica que varias partes del lab no se verán por falta de tiempo y cómo usar la tabla de contenidos para encontrarlas. |
| [00:31](https://www.youtube.com/watch?v=Zcb-1JmmO_U&t=31s) | **Data frames, Pandas y el formato CSV** | Se presenta el data frame como estructura para datos no numéricos, a diferencia de los arrays, y se muestra el archivo CSV de autos con sus columnas. |
| [02:46](https://www.youtube.com/watch?v=Zcb-1JmmO_U&t=166s) | **Lectura del archivo y tipos de columna** | Pandas lee el CSV, infiere columnas float y de texto, y se destaca que en un data frame las columnas pueden tener tipos distintos. |
| [04:21](https://www.youtube.com/watch?v=Zcb-1JmmO_U&t=261s) | **Valores faltantes marcados con signos de pregunta** | La columna de caballos de fuerza se lee como object por los signos de pregunta, y se le indica a Pandas qué strings representan datos faltantes para que la convierta a float. |
| [05:52](https://www.youtube.com/watch?v=Zcb-1JmmO_U&t=352s) | **Eliminación de filas con dropna** | Se usa dropna para quitar las filas con datos faltantes, pasando de 397 a 392 entradas, y se explica que en este caso es razonable porque solo son cinco. |
| [06:24](https://www.youtube.com/watch?v=Zcb-1JmmO_U&t=384s) | **Indexación de columnas, slices y filtros booleanos** | Se seleccionan columnas por nombre, filas con slices y filas con un vector booleano (autos posteriores a 1980), y también varias columnas a la vez. |
| [08:02](https://www.youtube.com/watch?v=Zcb-1JmmO_U&t=482s) | **Lab para principiantes y paso a graficar** | Se aclara que el lab es largo porque está pensado para quienes aprenden Python por primera vez, y se introduce el tema de graficar desde un data frame. |
| [08:34](https://www.youtube.com/watch?v=Zcb-1JmmO_U&t=514s) | **Graficar con el método plot de un data frame** | Se muestra que buscar una columna inexistente genera una exception, y luego se grafica un scatter de horsepower contra MPG usando el método plot del data frame, que devuelve un axis para personalizarlo. |
