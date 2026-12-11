# Analysis NLU, Pt 4: Casual Abstraction & Interchange Intervention Training (IIT)

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 36 de 50 · 15 min · [Ver en YouTube](https://www.youtube.com/watch?v=6pwpOOj33aw)

## Resumen

Cuarta clase de la serie sobre métodos de análisis de NLP, dedicada a causal abstraction y a su extensión, Interchange Intervention Training (IIT). Se explica cómo usar interchange interventions para comprobar si una variable de un modelo neuronal cumple el mismo rol causal que una variable de un modelo simbólico, se resumen hallazgos sobre BERT, MQNLI y T5/BART, y se muestra cómo IIT entrena modelos para que tengan la estructura causal deseada.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Causal abstraction, Interchange intervention, Alineación entre variables causales y neuronas, Interchange intervention accuracy (IIA), Modelo causal como abstracción, IIT (Interchange Intervention Training), Gradiente con copia de grafo computacional, Modularización de información, Destilación con restricciones causales, Causal proxy models, BERT y lexical entailment, MQNLI y composicionalidad

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6pwpOOj33aw) | **Receta de causal abstraction y su idea central** | Se presentan los pasos de la receta: formular una hipótesis causal y buscar una alineación entre sus variables y conjuntos de neuronas del modelo. |
| [01:10](https://www.youtube.com/watch?v=6pwpOOj33aw&t=70s) | **Ejemplo de la red que suma tres números** | Se plantea una red neuronal que suma tres entradas y una hipótesis causal con variables intermedias S1 y w para explicar su funcionamiento. |
| [02:12](https://www.youtube.com/watch?v=6pwpOOj33aw&t=132s) | **Interchange interventions sobre L3 y L1** | Se intercambian valores intermedios entre dos ejemplos en el modelo causal y en la red para comprobar si L3 cumple el rol de S1 y L1 el de w. |
| [04:50](https://www.youtube.com/watch?v=6pwpOOj33aw&t=290s) | **Pruebas sobre L2 y abstracción completa** | Se muestra que L2 no influye en la salida, y que si todas las intervenciones coinciden, el modelo causal es una abstracción del modelo neuronal. |
| [05:57](https://www.youtube.com/watch?v=6pwpOOj33aw&t=357s) | **Límites prácticos y métrica IIA** | Se explica que no se pueden probar todos los inputs, por lo que se usa la interchange intervention accuracy como métrica graduada, sensible al conjunto de intervenciones elegido. |
| [08:03](https://www.youtube.com/watch?v=6pwpOOj33aw&t=483s) | **Hallazgos de causal abstraction en BERT y MQNLI** | Se resumen resultados donde BERT ajustado generaliza en lexical entailment y MQNLI gracias a programas causales simples y soluciones composicionales. |
| [09:07](https://www.youtube.com/watch?v=6pwpOOj33aw&t=547s) | **Hallazgos en MNIST, BART, T5 y debate simbólico-neural** | Se muestran programas simples que explican una tarea de visión, representaciones de entidades en BART y T5, y una reflexión sobre la diferencia entre IA simbólica y neuronal. |
| [10:43](https://www.youtube.com/watch?v=6pwpOOj33aw&t=643s) | **Recursos prácticos y familia de métodos por intervención** | Se recomienda el notebook IIT equality y se ubica causal abstraction dentro de una familia más amplia de métodos basados en intervenciones. |
| [11:17](https://www.youtube.com/watch?v=6pwpOOj33aw&t=677s) | **Puente hacia IIT y resumen del scorecard** | Se retoma el scorecard: los métodos por intervención caracterizan representaciones y son métodos de inferencia causal, y se anticipa que IIT probará la mejora de modelos. |
| [11:49](https://www.youtube.com/watch?v=6pwpOOj33aw&t=709s) | **Entrenamiento con IIT y actualización de gradientes** | Cuando la intervención da un resultado incorrecto, el error se propaga a L1, L2 y L3, y L3 recibe una doble actualización por copiar el grafo de cómputo del ejemplo fuente. |
| [13:25](https://www.youtube.com/watch?v=6pwpOOj33aw&t=805s) | **Hallazgos de IIT: resultados, destilación y subwords** | Se reportan resultados de estado del arte en MNIST PVR y ReaSCAN, IIT como objetivo de destilación, y su uso para dar a modelos basados en subwords conocimiento de caracteres. |
| [15:32](https://www.youtube.com/watch?v=6pwpOOj33aw&t=932s) | **Cierre y conclusión sobre métodos por intervención** | Se revisa el scorecard completo y se concluye que los métodos basados en intervenciones son la mejor apuesta para entender modelos de NLP. |
