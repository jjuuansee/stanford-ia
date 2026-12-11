# Statistical Learning: 10.7 Interpolation and Double Descent

**STATS-PY — Statistical Learning with Python** · Clase 78 de 108 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=qRHdQz_P_Lo)

## Resumen

La clase presenta el fenómeno de double descent, por el cual redes neuronales muy sobreparametrizadas que llegan a error de entrenamiento cero siguen generalizando bien, algo que contradice la curva en U del trade-off sesgo-varianza clásico. Para explicarlo, el profesor usa una simulación con datos de una curva seno, natural splines y un número creciente de grados de libertad, y vincula el resultado con el descenso de gradiente estocástico y la solución de mínima norma. Cierra con comentarios sobre software (TensorFlow, PyTorch) y los labs del libro.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** double descent, trade-off sesgo-varianza, interpolación (error de entrenamiento cero), error de test, grados de libertad, natural splines, solución de mínima norma, descenso de gradiente estocástico (SGD), ridge path, regularización implícita, relación señal-ruido, sobreajuste

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qRHdQz_P_Lo) | **Double descent: el misterio de las redes sobreparametrizadas** | Se plantea que las redes con muchísimos parámetros y error de entrenamiento cero suelen generalizar bien, lo que contradice el trade-off clásico. |
| [01:36](https://www.youtube.com/watch?v=qRHdQz_P_Lo&t=96s) | **Simulación con curva seno y natural splines** | Se describe el experimento: datos de un seno con ruido gaussiano, un train de 20 observaciones, un test muy grande y un ajuste con d grados de libertad. |
| [03:12](https://www.youtube.com/watch?v=qRHdQz_P_Lo&t=192s) | **Interpolación con d=20 y solución de mínima norma** | Con d mayor que 20 hay infinitas soluciones de residuo cero, así que se elige la de menor suma de cuadrados de los betas. |
| [04:16](https://www.youtube.com/watch?v=qRHdQz_P_Lo&t=256s) | **Curva de double descent: error de entrenamiento y de test** | Se muestra la curva en escala logarítmica: el error de test sube al sobreajustar, se dispara alrededor de d=20 y luego vuelve a bajar hasta un mínimo. |
| [05:50](https://www.youtube.com/watch?v=qRHdQz_P_Lo&t=350s) | **Por qué baja la norma al aumentar los parámetros** | Con más coeficientes hay más formas de ajustar exacto los datos, así que los betas se reparten y la suma de sus cuadrados disminuye. |
| [06:52](https://www.youtube.com/watch?v=qRHdQz_P_Lo&t=412s) | **Ajustes visuales con 8, 20 y 42 grados de libertad** | Se comparan las funciones ajustadas: con 20 la curva se estira para pasar por todos los puntos, mientras que con 42 es mucho más suave. |
| [08:29](https://www.youtube.com/watch?v=qRHdQz_P_Lo&t=509s) | **SGD converge a la solución de mínima norma** | En un modelo lineal ancho, SGD con paso chico y entrenamiento prolongado llega a la solución de residuo cero de mínima norma, parecida al ridge path. |
| [09:34](https://www.youtube.com/watch?v=qRHdQz_P_Lo&t=574s) | **Analogía con redes neuronales y regularización implícita** | Entrenar redes profundas y anchas hasta error cero da soluciones más regularizadas, sobre todo con alta relación señal-ruido como en reconocimiento de imágenes. |
| [10:08](https://www.youtube.com/watch?v=qRHdQz_P_Lo&t=608s) | **Software: TensorFlow, PyTorch y labs del libro** | Se mencionan TensorFlow y PyTorch, los labs del capítulo 10 en R con Keras y Torch, y los recursos del libro y de la web del curso. |
