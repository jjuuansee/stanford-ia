# Lecture 4  – Word Vectors 3

**CS224U — Natural Language Understanding (Primavera 2019)** · Clase 4 de 15 · 38 min · [Ver en YouTube](https://www.youtube.com/watch?v=pip8h9vjTHY)

## Resumen

La clase cierra la primera unidad sobre representaciones distribuidas: repasa el modelo GloVe y su relación con PMI, con su objetivo ponderado y sus hiperparámetros, y muestra con un ejemplo cómo aprende similitudes entre palabras que nunca co-ocurren. Después introduce Word2Vec (skip-gram con negative sampling) y el método de retrofitting para incorporar información de grafos de conocimiento, y termina con logística del bake-off y de la tarea práctica.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** GloVe, PMI (pointwise mutual information), Matriz de co-ocurrencia, Función de ponderación f y x_max, Hiperparámetros de GloVe (dimensión, x_max, alpha), Word2Vec, Skip-gram, Negative sampling y noise contrastive estimation, Factorización matricial de embeddings, Retrofitting, Grafos de conocimiento (WordNet), Bake-off

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pip8h9vjTHY) | **Plan de la clase: GloVe, Word2Vec y retrofitting** | El profesor presenta lo que cubrirá la clase, que cierra la unidad sobre representaciones distribuidas, y avisa que habrá preguntas abiertas. |
| [00:35](https://www.youtube.com/watch?v=pip8h9vjTHY&t=35s) | **Setup, homework 1, office hours y consultas a TAs** | Se pide verificar el entorno de trabajo, explorar los notebooks y arrancar la tarea 1, y se explican los horarios de office hours y cómo consultar a los TAs en remoto. |
| [03:10](https://www.youtube.com/watch?v=pip8h9vjTHY&t=190s) | **GloVe y su conexión con PMI** | Se reescribe el objetivo de GloVe como reconstrucción del logaritmo de la co-ocurrencia, mostrando que equivale a un cálculo de PMI sobre una matriz regularizada y de dimensión reducida. |
| [05:51](https://www.youtube.com/watch?v=pip8h9vjTHY&t=351s) | **Objetivo ponderado de GloVe y función f** | Se presenta la versión ponderada del objetivo, con la función f que aplana y reescala los conteos usando x_max y alpha, con valores típicos de 100 y 0.75. |
| [07:28](https://www.youtube.com/watch?v=pip8h9vjTHY&t=448s) | **Hiperparámetros de GloVe: dimensión, x_max y alpha** | Se explica qué controla cada hiperparámetro y se propone revisar qué porcentaje de la matriz queda en o por encima de x_max, porque un valor mal elegido puede volver casi toda la matriz en unos. |
| [09:05](https://www.youtube.com/watch?v=pip8h9vjTHY&t=545s) | **Ejemplo analítico: gnarly, wicked y awesome** | Se simula paso a paso la optimización de GloVe con palabras que nunca co-ocurren, mostrando cómo ambas se acercan a awesome y se alejan de terrible, lo que captura su similitud semántica. |
| [15:22](https://www.youtube.com/watch?v=pip8h9vjTHY&t=922s) | **Escalado de valores y efecto de x_max en la densidad** | Se muestra que tras la reponderación los valores quedan aproximadamente normales entre -2 y 2, algo útil para redes neuronales, y que x_max interactúa con la densidad de la matriz según el tamaño de la ventana. |
| [17:58](https://www.youtube.com/watch?v=pip8h9vjTHY&t=1078s) | **Test de correlación del objetivo de GloVe** | Se mide la correlación entre el producto punto de los vectores y la co-ocurrencia original, y se corrige un error de doble logaritmo que había inflado los resultados. |
| [19:00](https://www.youtube.com/watch?v=pip8h9vjTHY&t=1140s) | **Word2Vec: pares de co-ocurrencia como datos etiquetados** | Se plantea que, con una ventana fija, los pares de palabras que co-ocurren se tratan como ejemplos positivos de un clasificador, en lugar de construir la matriz de conteos. |
| [22:10](https://www.youtube.com/watch?v=pip8h9vjTHY&t=1330s) | **Skip-gram: factorización matricial y negative sampling** | Se muestra que el clasificador softmax de skip-gram es costoso por la dimensión del vocabulario y se explica la aproximación con noise contrastive estimation, donde los negativos se muestrean de la distribución de frecuencias. |
| [24:48](https://www.youtube.com/watch?v=pip8h9vjTHY&t=1488s) | **Retrofitting: límites de la semántica distribucional** | Se argumenta que los vectores basados solo en co-ocurrencia no capturan todo el significado, porque faltan grounding e interacción social, y se propone incorporar supervisión externa. |
| [27:59](https://www.youtube.com/watch?v=pip8h9vjTHY&t=1679s) | **Retrofitting con grafos: objetivo, ejemplos y alpha/beta** | Se explica el objetivo de Faruqui et al., que equilibra mantenerse cerca del vector original y acercarse a los vecinos del grafo, y cómo alpha y beta regulan ese balance. |
| [31:10](https://www.youtube.com/watch?v=pip8h9vjTHY&t=1870s) | **Origen de los grafos y extensiones con antónimos** | Se discute de dónde pueden salir los grafos, como WordNet o datos estructurados en general, y se presentan extensiones que distinguen tipos de relación, como antónimos frente a sinónimos. |
| [32:49](https://www.youtube.com/watch?v=pip8h9vjTHY&t=1969s) | **Preguntas sobre grafos construidos y combinar embeddings** | Se responden preguntas sobre construir grafos a partir de vecinos cercanos, el efecto del retrofitting en analogías y la combinación de espacios de embeddings, mencionando que BERT y ELMo también usan GloVe. |
| [36:06](https://www.youtube.com/watch?v=pip8h9vjTHY&t=2166s) | **Bake-off: semillas aleatorias y sistemas poco convencionales** | Se recomienda usar fix_random_seeds para reproducibilidad y se invita a entregar también el sistema peor pero bien motivado y el que más recursos consumió, además del mejor. |
| [37:44](https://www.youtube.com/watch?v=pip8h9vjTHY&t=2264s) | **Cierre y consultas remotas con los TAs** | Se confirma que los TAs atienden por llamada telefónica según lo publicado en Piazza, y la clase termina con la indicación de ponerse a trabajar. |
