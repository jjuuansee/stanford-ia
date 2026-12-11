# Statistical Learning: 5.5 More on the Bootstrap

**STATS-PY — Statistical Learning with Python** · Clase 37 de 108 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=OKREmw6YP64)

## Resumen

El video retoma el bootstrap en términos generales: reemplazar la población por la distribución empírica de la muestra y remuestrear con reemplazo. Explica cómo adaptarlo a series de tiempo con block bootstrap, cómo construir intervalos de confianza por percentiles y por qué no conviene usarlo tal cual para estimar el error de predicción, donde cross-validation sigue siendo la opción más simple y recomendable.

**Temas:** [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** bootstrap, distribución empírica (P hat), muestreo con reemplazo, error estándar bootstrap, block bootstrap, series de tiempo y dependencia, intervalo de confianza percentil, cross-validation (K-fold), error de predicción, sesgo optimista del bootstrap, solapamiento de muestras (~2/3), navaja de Ockham: preferir métodos simples

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=OKREmw6YP64) | **Bootstrap en el mundo real: población y muestra** | Se presenta el esquema de Friedman, se reemplaza la población por P hat (la distribución empírica de la muestra) y se explica que el bootstrap remuestrea con reemplazo. |
| [04:11](https://www.youtube.com/watch?v=OKREmw6YP64&t=251s) | **Bootstrap en series de tiempo y block bootstrap** | Se muestra por qué el muestreo iid falla con datos correlacionados como precios de acciones y se propone remuestrear bloques de observaciones para conservar la dependencia. |
| [07:22](https://www.youtube.com/watch?v=OKREmw6YP64&t=442s) | **Intervalos de confianza con percentiles bootstrap** | Se construye un intervalo de confianza de 90% tomando los percentiles 5 y 95 de los valores bootstrap de alpha hat, y se interpreta su significado frecuentista. |
| [09:28](https://www.youtube.com/watch?v=OKREmw6YP64&t=568s) | **Cross-validation como base para el error de predicción** | Se recuerda cómo funciona K-fold cross-validation y por qué la separación limpia entre entrenamiento y validación es clave para estimar el error en datos nuevos. |
| [11:01](https://www.youtube.com/watch?v=OKREmw6YP64&t=661s) | **Por qué el bootstrap sesga el error de predicción** | Se explica que cerca de 2/3 de los puntos originales aparecen en cada muestra bootstrap, lo que hace que predecir el conjunto de entrenamiento subestime el error real. |
| [13:08](https://www.youtube.com/watch?v=OKREmw6YP64&t=788s) | **Correcciones posibles y preferencia por métodos simples** | Se describe cómo corregir el sesgo usando solo predicciones de puntos fuera de cada muestra, se concluye que es complicado y que cross-validation es preferible, con la filosofía de elegir el método más simple que resuelva el problema. |
