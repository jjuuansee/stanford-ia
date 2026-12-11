# Inherently Interpretable Models

**XAI-WS — Machine Learning Explainability Workshop** · Clase 2 de 5 · 44 min · [Ver en YouTube](https://www.youtube.com/watch?v=9Th86_3Ea7o)

## Resumen

La clase repasa modelos inherentemente interpretables desarrollados desde 2015, sin cubrir modelos lineales ni árboles de decisión clásicos. Recorre listas y conjuntos de reglas, risk scores, GAMs, modelos basados en prototipos, capas de prototipos en redes profundas y atención como herramienta de interpretación.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Bayesian rule lists, Interpretable decision sets, Risk scores, GAM y GA2M, Shape functions, Splines, Prototipos con epsilon-ball, Prototype layer, Submodularidad, Metropolis-Hastings, Attention weights, Context vector

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=9Th86_3Ea7o) | **Alcance de la clase y mapa de modelos interpretables** | Se aclara que no se cubren modelos lineales regularizados ni árboles greedy, y se presentan las familias de modelos interpretables a estudiar. |
| [02:10](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=130s) | **Bayesian rule lists y caso de predicción de stroke** | Se muestra una lista de reglas if-else-if usada con médicos para predecir stroke y se critica que los métodos greedy den soluciones subóptimas. |
| [04:47](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=287s) | **Proceso generativo de las rule lists** | Se describe el modelo generativo bayesiano que muestrea la longitud de la lista, la regla por defecto, los antecedentes y las etiquetas. |
| [07:28](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=448s) | **Antecedentes preminados y MCMC para aprender la lista** | Se explica cómo el minado de itemsets frecuentes reduce el espacio de búsqueda y cómo Metropolis-Hastings estima los parámetros desconocidos. |
| [09:42](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=582s) | **Interpretable decision sets: if-then sin orden** | Se presentan conjuntos de reglas if-then no ordenadas y se discute cómo ese cambio de forma afecta la carga cognitiva de quien las interpreta. |
| [11:18](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=678s) | **Criterios y función objetivo de los decision sets** | Se describen los criterios de precisión, recall, distinción, parsimonia y cobertura de clases, y se explica que el objetivo resultante es submodular y NP-hard, con aproximaciones eficientes. |
| [16:33](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=993s) | **Risk scores: checklists de puntaje** | Se presentan los risk scores como checklists donde cada condición suma puntos, usados en medicina y justicia penal. |
| [19:14](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=1154s) | **Formulación de risk scores como programa entero mixto** | Se describe el objetivo con término de ajuste al riesgo y regularización de la cantidad de términos, con restricciones de puntajes enteros resueltas con cutting planes y branch-and-bound. |
| [21:57](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=1317s) | **GAMs: funciones de forma por variable** | Se comparan regresión lineal, GLM, modelos aditivos y GAM, mostrando las curvas de forma que explican la salida en función de cada feature. |
| [25:45](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=1545s) | **GA2M: splines e interacciones entre pares** | Se explica que los GAM se ajustan con splines y mínimos cuadrados, y que GA2M agrega interacciones por pares seleccionadas sobre el residuo. |
| [27:50](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=1670s) | **Debate en clase sobre la interpretabilidad de los GAM** | Se hace una encuesta a la audiencia y se discute que entender cada variable por separado es claro, pero el efecto combinado resulta difícil de interpretar. |
| [29:52](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=1792s) | **Modelos basados en prototipos con epsilon-ball** | Se seleccionan instancias representativas cuya vecindad epsilon cubre los datos, funcionando como un clasificador de vecinos más cercanos con pocos prototipos. |
| [34:01](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=2041s) | **Prototype layer para hacer interpretables redes profundas** | Se propone insertar un autoencoder, una capa de prototipos que calcula distancias L2 en el espacio latente y una capa totalmente conectada con softmax. |
| [39:51](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=2391s) | **Atención en traducción automática encoder-decoder** | Se presenta la arquitectura seq2seq clásica, donde un único context vector resume toda la entrada antes de generar la salida. |
| [42:30](https://www.youtube.com/watch?v=9Th86_3Ea7o&t=2550s) | **Atención como importancia de cada token de entrada** | Se reemplaza el context vector único por uno por cada token de salida, combinando los estados del encoder con pesos aij que indican cuánto depende cada palabra de salida de cada palabra de entrada. |
