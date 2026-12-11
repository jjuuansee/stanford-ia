# Artificial Intelligence & Machine Learning 7 - Feature Templates

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 10 de 60 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=2QfSBLtvioE)

## Resumen

Esta clase de CS221 explica cómo elegir el feature extractor que define la clase de hipótesis de un predictor lineal, usando un ejemplo de validación de emails. Presenta los feature templates como una forma sistemática de generar muchas features a partir de una misma plantilla, y cierra con la representación de vectores sparse como diccionarios.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** clase de hipótesis, feature extractor φ(x), predictor lineal w·φ(x), clasificación por signo, features como votos, feature template, instanciación de templates, piecewise constant features, vectores sparse, representación con diccionarios, features perezosas, vectores densos y GPUs

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=2QfSBLtvioE) | **Recap de hipótesis lineales y su rol** | Se recuerda qué es una clase de hipótesis y cómo los predictores lineales usan w·φ(x) para regresión y sign(w·φ(x)) para clasificación. |
| [00:36](https://www.youtube.com/watch?v=2QfSBLtvioE&t=36s) | **El feature extractor como subconjunto de predictores** | Se visualiza la clase de hipótesis como un subconjunto del espacio de todos los predictores, elegido con conocimiento previo, y se discute que debe ser lo bastante grande para contener buenos predictores pero no tanto como para dificultar el aprendizaje. |
| [01:38](https://www.youtube.com/watch?v=2QfSBLtvioE&t=98s) | **Ejemplo: validar emails con un clasificador lineal** | Se plantea predecir si un string como abc@gmail.com es un email válido y se pregunta qué propiedades del input pueden ser relevantes para la predicción. |
| [02:10](https://www.youtube.com/watch?v=2QfSBLtvioE&t=130s) | **Diseño del feature extractor a partir de pares nombre-valor** | Se define el extractor como un conjunto de pares (nombre de feature, valor), con ejemplos como largo mayor que 10, fracción de caracteres alfanuméricos, presencia de @, terminación en .com o .org. |
| [03:14](https://www.youtube.com/watch?v=2QfSBLtvioE&t=194s) | **Pesos, puntaje y features como votos** | Se anotan los componentes del vector de features y de pesos con sus nombres, se calcula el producto punto como suma de wj·φj(x), y se interpreta cada feature como un voto cuyo signo y magnitud indican la dirección y la fuerza. |
| [05:19](https://www.youtube.com/watch?v=2QfSBLtvioE&t=319s) | **Limitaciones de elegir features a mano** | Se advierte que armar a mano la lista de features (@, com, org) es fácil de hacer incompleto, y que hace falta una forma sistemática de generarlas, como con sufijos o ubicación geográfica. |
| [05:51](https://www.youtube.com/watch?v=2QfSBLtvioE&t=351s) | **Feature templates: definición y ejemplo de sufijos** | Un feature template es un grupo de features calculadas de forma similar, escrito como una descripción con un blanco (por ejemplo, 'last three characters equals ___') que se completa con distintos valores. |
| [07:26](https://www.youtube.com/watch?v=2QfSBLtvioE&t=446s) | **Instanciación de templates con y sin blanco** | Se muestra cómo un template como 'length greater than ___' genera features al instanciar el blanco con 1, 2, 3, y cómo un template sin blanco equivale a una única feature con un valor particular. |
| [07:59](https://www.youtube.com/watch?v=2QfSBLtvioE&t=479s) | **Ejemplo de imágenes aéreas: intensidad de píxeles** | Se propone un template que mira la intensidad de un píxel en una fila y columna dadas, identificando el canal RGB, como ejemplo de feature sobre datos de imagen. |
| [08:30](https://www.youtube.com/watch?v=2QfSBLtvioE&t=510s) | **Piecewise constant features con latitud y longitud** | Se usa un template sobre metadatos de ubicación que se activa si latitud y longitud caen en un rango, dividiendo el mundo en regiones, lo que corresponde a piecewise constant features. |
| [09:05](https://www.youtube.com/watch?v=2QfSBLtvioE&t=545s) | **Explosión de features y vectores sparse** | Se observa que los templates pueden generar muchísimas features, como las 26 de last character equals, y que la mayoría valen 0, lo que define un vector sparse. |
| [09:37](https://www.youtube.com/watch?v=2QfSBLtvioE&t=577s) | **Arrays frente a diccionarios para representar features** | Se comparan dos representaciones: arrays para vectores densos y diccionarios que mapean nombre de feature a valor solo para los no nulos, asumiendo que el resto vale 0. |
| [10:39](https://www.youtube.com/watch?v=2QfSBLtvioE&t=639s) | **Features perezosas y uso de vectores densos en deep learning** | Con diccionarios las features pueden construirse de forma perezosa a medida que llegan los datos, a diferencia de un esquema denso con features predefinidas, y en deep learning predominan los vectores densos por las operaciones matriciales rápidas en GPU. |
| [11:10](https://www.youtube.com/watch?v=2QfSBLtvioE&t=670s) | **Resumen: feature templates, sparsity y cierre** | Se resume que el feature extractor define la clase de hipótesis, que los templates generan features de forma compacta y que los diccionarios son más eficientes para vectores sparse. |
