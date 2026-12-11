# Practical Fine-tuning

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 25 de 63 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=Ns0JHUXyLE0)

## Resumen

Christopher Potts presenta cómo usar representaciones contextuales de Hugging Face (BERT) en modelos de PyTorch del código del curso, en dos niveles: featurization simple, donde BERT genera vectores de entrada congelados para una RNN, y fine-tuning completo, donde los parámetros de BERT se actualizan junto con una capa clasificadora. También muestra cómo extender clases base del curso (clasificadores, regresión lineal) con muy pocas líneas de código.

**Temas:** [LLMs: fine-tuning, RLHF y alineación](../../temas/llms-fine-tuning-rlhf-y-alineacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** Contextual word representations, Featurization con BERT, Embeddings fijos vs contextuales, RNN que recibe vectores en lugar de tokens, Fine-tuning de BERT, Pooler output sobre el token [CLS], Subclassing de TorchShallowNeuralClassifier, build_graph y build_dataset, Tokenizer de Hugging Face, Regresión lineal en PyTorch, Hiperparámetros y fit de la clase base

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=Ns0JHUXyLE0) | **Introducción: featurization y fine-tuning práctico** | Se presenta la idea de aprovechar representaciones contextuales en una arquitectura existente, con dos formas: featurization simple y fine-tuning completo. |
| [01:07](https://www.youtube.com/watch?v=Ns0JHUXyLE0&t=67s) | **Ejemplos como listas de vectores en RNN** | Se explica que el modelo recibe listas de vectores y que los embeddings fijos asignan el mismo vector a cada aparición de una palabra, a diferencia de un modelo contextual. |
| [02:08](https://www.youtube.com/watch?v=Ns0JHUXyLE0&t=128s) | **BERT como featurizador contextual para la RNN** | Se muestra cómo BERT convierte tokens en vectores contextuales que la RNN consume directamente, tomando la representación del token de clase. |
| [03:10](https://www.youtube.com/watch?v=Ns0JHUXyLE0&t=190s) | **Receta RNN con BERT sin embedding ni vocabulario** | Se configura el clasificador con use_embedding=False y vectorized=False, y se aclara que esto todavía no es fine-tuning porque BERT queda congelado. |
| [03:42](https://www.youtube.com/watch?v=Ns0JHUXyLE0&t=222s) | **Subclassing de clasificadores de la clase base** | Se muestra cómo heredar de TorchShallowNeuralClassifier y reescribir build_graph para un softmax de una capa o una red más profunda, delegando optimización y datos a la clase base. |
| [04:44](https://www.youtube.com/watch?v=Ns0JHUXyLE0&t=284s) | **Regresión lineal como módulo personalizado** | Se construye un nn.Module de regresión lineal, ajustando la loss, build_dataset, predict y score para integrarlo al código base del curso. |
| [05:47](https://www.youtube.com/watch?v=Ns0JHUXyLE0&t=347s) | **Fine-tuning de BERT con capa clasificadora** | Se define un nn.Module que carga BERT en modo train, agrega una capa densa encima y usa el pooler output, de modo que BERT y el clasificador se actualizan juntos durante el entrenamiento. |
| [06:49](https://www.youtube.com/watch?v=Ns0JHUXyLE0&t=409s) | **Interfaz: build_graph y build_dataset con tokenizer** | Se explica que build_dataset usa el tokenizer de BERT para codificar en lote los datos y procesa las etiquetas para que PyTorch las pueda usar. |
| [07:21](https://www.youtube.com/watch?v=Ns0JHUXyLE0&t=441s) | **Cierre: otras opciones de representación de entrada** | Se cierra señalando que el pooler output es una elección simple y que otras representaciones de BERT podrían funcionar mejor como entrada del clasificador. |
