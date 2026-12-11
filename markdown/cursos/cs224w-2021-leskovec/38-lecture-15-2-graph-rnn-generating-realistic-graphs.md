# Lecture 15.2 - Graph RNN: Generating Realistic Graphs

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 38 de 47 · 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=xGDUYQGvRac)

## Resumen

La clase presenta GraphRNN, un modelo generativo que produce grafos realistas sin asumir sesgos inductivos fuertes. Lo logra descomponiendo la generación en una secuencia de agregado de nodos y aristas, modelada con RNNs anidadas. Después explica cómo se entrena con teacher forcing y cómo se muestrea al generar.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** GraphRNN, Generación autorregresiva de grafos, Orden de nodos (node ordering), Matriz de adyacencia como secuencia de columnas, RNN a dos niveles (nodo y arista), Tokens SOS y EOS, Muestreo Bernoulli, Teacher forcing, Binary cross entropy, Backpropagation through time

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xGDUYQGvRac) | **Presentación de GraphRNN como modelo generativo** | Se introduce GraphRNN como un modelo capaz de generar grafos realistas y diversos sin asumir sesgos inductivos fuertes. |
| [00:35](https://www.youtube.com/watch?v=xGDUYQGvRac&t=35s) | **Factorizar la distribución en acciones secuenciales** | Se explica que la distribución compleja sobre grafos se descompone en probabilidades de transición, condicionadas a las acciones ya tomadas. |
| [02:11](https://www.youtube.com/watch?v=xGDUYQGvRac&t=131s) | **Grafo como secuencia dado un orden de nodos** | Un grafo con un orden de nodos dado se mapea de forma única a una secuencia de adiciones de nodos y aristas. |
| [03:45](https://www.youtube.com/watch?v=xGDUYQGvRac&t=225s) | **Secuencia de dos niveles: nodos y aristas** | La generación tiene un nivel de secuencia de nodos y, dentro de cada uno, una secuencia de decisiones binarias sobre aristas. |
| [05:19](https://www.youtube.com/watch?v=xGDUYQGvRac&t=319s) | **Matriz de adyacencia como secuencia de columnas** | Agregar un nodo equivale a generar una columna de la matriz de adyacencia, donde cada entrada indica si hay arista con un nodo previo. |
| [06:20](https://www.youtube.com/watch?v=xGDUYQGvRac&t=380s) | **Repaso de RNN: estado oculto y ecuaciones** | Se repasa cómo una RNN actualiza su estado oculto con la entrada actual y genera una salida, con parámetros W, U y V entrenables. |
| [09:29](https://www.youtube.com/watch?v=xGDUYQGvRac&t=569s) | **Arquitectura anidada: RNN de nodos y de aristas** | La RNN de nivel nodo inicializa a la RNN de nivel arista, que predice las conexiones del nuevo nodo y devuelve su estado para el siguiente paso. |
| [12:05](https://www.youtube.com/watch?v=xGDUYQGvRac&t=725s) | **Tokens SOS y EOS para controlar la generación** | Se usa un token de inicio de secuencia como entrada inicial y un token de fin para detener la generación cuando corresponde. |
| [13:10](https://www.youtube.com/watch?v=xGDUYQGvRac&t=790s) | **Hacer el modelo estocástico con muestreo Bernoulli** | Cada paso devuelve una probabilidad de arista, se muestrea con una moneda sesgada y el resultado vuelve como entrada al siguiente paso en la generación. |
| [16:26](https://www.youtube.com/watch?v=xGDUYQGvRac&t=986s) | **Teacher forcing durante el entrenamiento** | En entrenamiento se fuerzan como entradas los valores reales del grafo observado, en lugar de los valores muestreados por el modelo. |
| [17:59](https://www.youtube.com/watch?v=xGDUYQGvRac&t=1079s) | **Pérdida de entropía cruzada binaria** | Se define la binary cross entropy como la función de pérdida que penaliza las probabilidades de arista alejadas de la verdad observada. |
| [20:09](https://www.youtube.com/watch?v=xGDUYQGvRac&t=1209s) | **Combinar las dos RNN y criterio de parada** | Se resume el ciclo completo: la RNN de nodos agrega un nodo, la de aristas decide sus conexiones, y un nodo aislado con EOS indica el fin. |
| [21:13](https://www.youtube.com/watch?v=xGDUYQGvRac&t=1273s) | **Ejemplo paso a paso del entrenamiento** | Se recorre con un ejemplo concreto cómo se agregan nodos, se predicen aristas y se aplica teacher forcing en cada decisión. |
| [23:48](https://www.youtube.com/watch?v=xGDUYQGvRac&t=1428s) | **Backpropagation through time y generación en test** | Se explica que el gradiente se propaga a lo largo de toda la secuencia y que, al generar, el modelo usa sus propias muestras como entrada. |
| [24:20](https://www.youtube.com/watch?v=xGDUYQGvRac&t=1460s) | **Cierre: tractabilidad y evaluación del modelo** | Se resume que la generación de grafos se trató como secuencia de dos niveles y se anticipa que la próxima pregunta es cómo hacer el modelo tratable y evaluarlo. |
