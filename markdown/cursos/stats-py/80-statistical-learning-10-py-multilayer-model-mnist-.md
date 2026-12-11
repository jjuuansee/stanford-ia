# Statistical Learning: 10.Py Multilayer Model: MNIST Digit Data

**STATS-PY — Statistical Learning with Python** · Clase 80 de 108 · 7 min · [Ver en YouTube](https://www.youtube.com/watch?v=csmHZGEsONU)

## Resumen

La clase presenta el dataset MNIST de dígitos manuscritos y muestra cómo armar un modelo de red neuronal de dos capas en PyTorch, con su módulo de datos, la subclase de nn.Module y el ciclo de entrenamiento con seguimiento de accuracy. Al final compara el resultado con una regresión multinomial lineal, sin capa oculta, que obtiene alrededor de 90% de accuracy en test frente a algo más de 95% de la red.

**Temas:** [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md) · [Fundamentos de ML](../../temas/fundamentos-de-ml.md)

**Conceptos:** MNIST, nn.Module, super().__init__, Sequential, Dropout, ReLU, Softmax y función de pérdida, DataLoader y batch de 256, Epoch, Accuracy de validación y test, Regresión multinomial, Arquitectura de capas ocultas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=csmHZGEsONU) | **Presentación del dataset MNIST y carga de datos** | Se introduce el dataset MNIST de dígitos manuscritos y cómo cargarlo en torch con torchvision, junto con el módulo de datos que define el batch de 256 y qué es una epoch. |
| [01:33](https://www.youtube.com/watch?v=csmHZGEsONU&t=93s) | **Subclases de nn.Module y el método super** | Se explica por qué toda subclase de nn.Module necesita llamar a super().__init__ y qué métodos definir (init y forward) para que torch pueda ajustar el modelo. |
| [02:36](https://www.youtube.com/watch?v=csmHZGEsONU&t=156s) | **Arquitectura de dos capas ocultas con dropout** | Se construye la red con capas de 784 a 256 y de 256 a 128 unidades, con dropout de 0.4, y una capa de salida de 10 dígitos, y se muestra cómo escalar a más capas con un for loop. |
| [04:44](https://www.youtube.com/watch?v=csmHZGEsONU&t=284s) | **Forward, Sequential y salida con softmax** | Se explica que el método forward describe cómo las features se transforman en los 10 scores y que la softmax va dentro de la función de pérdida, anticipando la CNN. |
| [05:15](https://www.youtube.com/watch?v=csmHZGEsONU&t=315s) | **Instanciación, resumen y configuración del entrenamiento** | Se instancia el modelo, se revisa su summary y se configura el trainer con classification para que los 10 outputs pasen por softmax y se comparen con la respuesta. |
| [06:17](https://www.youtube.com/watch?v=csmHZGEsONU&t=377s) | **Curvas de accuracy y resultado de la red** | Se grafica la accuracy de entrenamiento y validación por epoch, que termina en alrededor de 95% y con test también algo por encima de 95%. |
| [07:21](https://www.youtube.com/watch?v=csmHZGEsONU&t=441s) | **Regresión multinomial lineal como comparación** | Se describe un modelo sin capas ocultas ni ReLU ni dropout, que solo usa una función lineal para los 10 scores, y se reporta alrededor de 90% de accuracy en test. |
