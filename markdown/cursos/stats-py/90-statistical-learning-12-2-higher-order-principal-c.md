# Statistical Learning: 12.2 Higher order principal components

**STATS-PY — Statistical Learning with Python** · Clase 90 de 108 · 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=O30nHhyBiAs)

## Resumen

La clase continúa el análisis de componentes principales (PCA): explica cómo la segunda componente principal se obtiene con la restricción de no correlación, que equivale a ortogonalidad de los loadings y se resuelve con SVD. Después muestra un ejemplo con datos de arrestos en EE.UU. usando biplots, interpreta PCA como aproximación por hiperplano, analiza el efecto de estandarizar variables y cómo decidir cuántas componentes usar, y cierra anticipando clustering.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** Segunda componente principal, No correlación y ortogonalidad de los loadings, Descomposición en valores singulares (SVD), Biplot, Loading vectors y scores, Interpretación por hiperplano de mínima distancia, Estandarización de variables, Proporción de varianza explicada, Scree plot y criterio del codo, Validación cruzada con respuesta en regresión

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=O30nHhyBiAs) | **Segunda componente principal y no correlación** | Se plantea la segunda componente como la de máxima varianza sujeta a ser no correlacionada con la primera, lo que lleva a loadings ortogonales resueltos por SVD. |
| [02:05](https://www.youtube.com/watch?v=O30nHhyBiAs&t=125s) | **Ejemplo de arrestos en EE.UU.: datos y dimensiones** | Se presenta el dataset US Arrests con 50 estados, tres crímenes y población urbana, y se explica la dimensión de las componentes y los loadings, con variables estandarizadas. |
| [03:36](https://www.youtube.com/watch?v=O30nHhyBiAs&t=216s) | **Biplot: scores y loadings de los estados** | Se interpreta el biplot de las dos primeras componentes, leyendo los loadings como vectores y la ubicación de cada estado como su score, incluyendo el significado de valores negativos. |
| [06:16](https://www.youtube.com/watch?v=O30nHhyBiAs&t=376s) | **Tabla de loadings y lectura de la segunda componente** | Se resume en una tabla lo que muestra el gráfico: la primera componente pesa parejo en los tres crímenes y la segunda se asocia con población urbana. |
| [07:18](https://www.youtube.com/watch?v=O30nHhyBiAs&t=438s) | **PCA como aproximación por hiperplano** | Se presenta la visión alternativa de PCA como el hiperplano que minimiza la suma de distancias perpendiculares al cuadrado a los puntos, equivalente a maximizar la varianza proyectada. |
| [08:54](https://www.youtube.com/watch?v=O30nHhyBiAs&t=534s) | **Diferencia entre PCA y regresión por mínimos cuadrados** | Rob pregunta por la semejanza con least squares, y se aclara que la regresión mide distancia en la dirección de y mientras que PCA mide distancia perpendicular porque no hay variable respuesta. |
| [10:28](https://www.youtube.com/watch?v=O30nHhyBiAs&t=628s) | **Efecto de la escala y estandarización** | Sin estandarizar, la variable assault domina la primera componente por tener mayor varianza en sus unidades; estandarizar permite comparar la contribución real de cada variable. |
| [12:03](https://www.youtube.com/watch?v=O30nHhyBiAs&t=723s) | **Descomposición de la varianza y proporción explicada** | Se define la varianza total como la suma de varianzas de las variables, que coincide con la suma de varianzas de las componentes, y se calcula la proporción explicada por cada una, que va de 0 a 1. |
| [14:09](https://www.youtube.com/watch?v=O30nHhyBiAs&t=849s) | **Varianza acumulada y cuántas componentes usar** | Se muestra que la proporción explicada decrece componente a componente y se usa la varianza acumulada para decidir cuándo parar, sin una regla fija. |
| [15:11](https://www.youtube.com/watch?v=O30nHhyBiAs&t=911s) | **Por qué no sirve validación cruzada en PCA** | Se explica que la validación cruzada requiere una respuesta para medir predicción, por lo que sin y no se puede usar directamente, aunque sí cuando PCA se usa como paso previo en regresión. |
| [16:14](https://www.youtube.com/watch?v=O30nHhyBiAs&t=974s) | **Scree plot y criterio del codo** | Se propone buscar un codo en el scree plot de varianza explicada para elegir el número de componentes, usando como ejemplo un caso con dos componentes. |
| [17:17](https://www.youtube.com/watch?v=O30nHhyBiAs&t=1037s) | **Cierre de PCA y anticipo de clustering** | Se resume que PCA es una herramienta muy usada en estadística aplicada y se anuncia que la próxima sesión trata clustering con dos métodos. |
