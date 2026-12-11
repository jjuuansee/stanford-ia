# Statistical Learning: 2.Py.3 Graphics

**STATS-PY — Statistical Learning with Python** · Clase 11 de 108 · 6 min · [Ver en YouTube](https://www.youtube.com/watch?v=JykmuvCY130)

## Resumen

La clase presenta la librería matplotlib de Python y su modelo orientado a objetos, con figure y axis como base para hacer gráficos. Se muestran ejemplos de scatter plots, anotaciones, grillas de subplots, guardado de figuras, contour plots y heat maps con imshow, todos usados en los labs del curso.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** matplotlib, figure y axis, subplots, scatter plot, line plot, anotaciones de ejes, savefig, contour plot, outer product, imshow (heat map), RNG reproducible

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=JykmuvCY130) | **Introducción a matplotlib y el modelo figure/axis** | Se presenta matplotlib como la librería principal de gráficos y se explica que subplots devuelve un objeto figure y un objeto axis, donde se hacen las llamadas a plot. |
| [01:03](https://www.youtube.com/watch?v=JykmuvCY130&t=63s) | **Scatter plot frente a line plot** | Se muestra que plot une los puntos con líneas y que agregar el marcador "o" produce un scatter plot, mencionando también el método scatter. |
| [02:09](https://www.youtube.com/watch?v=JykmuvCY130&t=129s) | **Anotaciones y modificación del axis** | Se explica que el axis es un objeto de Python que se puede cambiar por etapas (set_xlabel, etc.) y que los cambios se ven al volver a mostrar la figura. |
| [02:41](https://www.youtube.com/watch?v=JykmuvCY130&t=161s) | **Tamaño de figura y grillas de subplots** | Se cambia el tamaño de la figura de 8x8 a 12x3 y se arma una grilla con los argumentos rows y columns para llenar varios paneles antes de mostrarlos. |
| [03:43](https://www.youtube.com/watch?v=JykmuvCY130&t=223s) | **Guardar figuras y valor de los gráficos** | Se presenta savefig para guardar gráficos para tareas o papers y se destaca la importancia de graficar fácilmente en estadística aplicada. |
| [04:15](https://www.youtube.com/watch?v=JykmuvCY130&t=255s) | **Convenciones de los labs y RNG reproducible** | Se explica que los labs usan un estilo consistente de figuras con subplots y que el generador de números aleatorios por defecto se usa para obtener resultados reproducibles. |
| [04:47](https://www.youtube.com/watch?v=JykmuvCY130&t=287s) | **Contour plots con producto externo** | Se crean contour plots a partir de grillas de x e y y de una función evaluada sobre ellas, usando np.multiply.outer y ajustando la cantidad de contornos. |
| [05:50](https://www.youtube.com/watch?v=JykmuvCY130&t=350s) | **Heat map con imshow** | Se cierra mostrando que imshow genera un heat map a partir de un array de datos, como alternativa al contour plot. |
