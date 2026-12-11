# Architecture Stability Across Depth/Time Predictions

**CS312 — Deep Learning Alchemy** · Clase 12 de 12 · 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=k5J1pvMsSdQ)

## Resumen

Repaso del Quiz 4 de CS312 sobre estabilidad de arquitecturas a lo largo de la profundidad y el tiempo. Se analizan pre-norm, post-norm y residuals en transformers vs. RNN/GRU, la sensibilidad a la longitud del contexto, y experimentos como fijar normas de activación, variantes de residuals y gates en el GRU. Cierra anticipando la próxima unidad sobre capacidad del modelo.

**Temas:** [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Transformers y atención](../../temas/transformers-y-atencion.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md)

**Conceptos:** pre-norm vs post-norm, residual stream, activation norm growth, gradient statistics por capa, RNN vs transformer, GRU gates, vanishing gradients en el tiempo, attention sink, attention residuals, pinning de activation norms, rope, residuals across time

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=k5J1pvMsSdQ) | **Normas de activación en profundidad** | Se comparan arquitecturas sin pre-norm, con post-norm y sin residuals, y por qué el post-norm mantiene la norma plana mientras sin residuals crece sin control. |
| [02:10](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=130s) | **Estadísticas de gradientes por bloque** | Se explica por qué las primeras capas reciben más gradiente con residuals y por qué el post-norm lo reduce en las capas tempranas al acumular factores de shrink. |
| [03:42](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=222s) | **Crecimiento del residual stream: transformer vs RNN** | Se muestra que las normas de activación crecen de forma similar en ambos modelos, ligado al mecanismo de residuals y no al tipo de capa. |
| [05:16](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=316s) | **Qué intervenciones ayudan más a cada modelo** | Pre-norm y rope ayudan más al transformer, post-norm lo daña, y el RNN casi no cambia porque la tanh ya acota las salidas. |
| [08:51](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=531s) | **Recorte de contexto: transformer, GRU y RNN** | Se asocia cada curva de loss al remover tokens del contexto: el transformer depende más del contexto previo, y el GRU aprovecha mejor tokens lejanos que la tanh RNN. |
| [10:54](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=654s) | **Gradientes respecto de hidden states** | El gradiente de la loss del último token decae exponencialmente en el RNN, mientras que el de la loss de secuencia completa es plano; se menciona el attention sink. |
| [14:35](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=875s) | **Pinear normas de activación a mitad del entrenamiento** | Fijar las normas al valor medido a mitad del entrenamiento casi no afecta la loss, pero hacerlo desde la inicialización impide entrenar. |
| [18:48](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=1128s) | **Una sola residual por bloque** | Tener una residual por bloque en vez de dos genera un daño moderado de loss (~0.1), muy lejos del caso sin residuals. |
| [19:49](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=1189s) | **Attention residuals sobre la profundidad** | Las capas finales prestan más atención a capas recientes; se discuten attention sinks, QK norm y transferencia de ideas entre profundidad y tiempo. |
| [23:54](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=1434s) | **Residuals a través del tiempo en RNNs** | Agregar residuals en la dimensión temporal sin gates perjudica el entrenamiento por acumulación de norma y gradientes explosivos; agregar norm solo lo rescata parcialmente. |
| [27:32](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=1652s) | **Gate del GRU dependiente de la entrada** | Reemplazar el write gate por un valor fijo optimizado es catastrófico porque los gates varían por capa y son mayormente 0 o 1. |
| [29:37](https://www.youtube.com/watch?v=k5J1pvMsSdQ&t=1777s) | **Cierre y próxima unidad** | Se anuncia que la siguiente unidad trata sobre capacidad del modelo, el assignment sale esta noche y no hay clase el martes. |
