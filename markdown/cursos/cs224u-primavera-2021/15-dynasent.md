# DynaSent

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 15 de 63 · 14 min · [Ver en YouTube](https://www.youtube.com/watch?v=o-UFgavFlQg)

## Resumen

Chris Potts presenta DynaSent, un dataset de análisis de sentimiento de unas 122.000 oraciones en dos rondas, construido con un proceso de adversarial data creation con el modelo en el circuito (model in the loop). Explica cómo se cosecharon las oraciones de Yelp, cómo se validaron con crowd workers, cómo se usan las etiquetas distribucionales y mayoritarias, y por qué la categoría neutral de este dataset difiere de la de otros benchmarks. Cierra señalando que es un benchmark evolutivo y que el equipo planea lanzar nuevas rondas.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Análisis de sentimiento supervisado, DynaSent, Adversarial data creation con model in the loop, Dynabench, Model 0 y Model 1 (RoBERTa fine-tuned), Etiquetas distribucionales vs. etiqueta mayoritaria, Acuerdo entre anotadores y baseline humano (F1 pareado), Categoría neutral vs. mixed sentiment, Stanford Sentiment Treebank, Condición de prompt para crowd workers, Ejemplos adversariales, Benchmark evolutivo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=o-UFgavFlQg) | **Introducción a la serie y motivación del dataset** | Potts presenta DynaSent como video opcional de la serie y explica por qué puede servir para el assignment y el bake-off. |
| [00:35](https://www.youtube.com/watch?v=o-UFgavFlQg&t=35s) | **Visión general: tamaño, rondas y etiquetas** | Describe el dataset de unas 122.000 oraciones, sus dos rondas, las cinco etiquetas gold por oración y el paper asociado. |
| [01:40](https://www.youtube.com/watch?v=o-UFgavFlQg&t=100s) | **Pipeline general: Model 0, Model 1 y validación** | Recorre el flujo completo: Model 0 cosecha oraciones difíciles, los humanos las validan y Model 1 se entrena con la ronda 1 para generar la ronda 2 adversarial. |
| [03:14](https://www.youtube.com/watch?v=o-UFgavFlQg&t=194s) | **Ronda 1: Model 0 y cosecha de reseñas de Yelp** | Explica los datos de entrenamiento y el rendimiento de Model 0 en benchmarks externos, y la heurística para muestrear oraciones de Yelp con estrellas que contradicen al modelo. |
| [04:48](https://www.youtube.com/watch?v=o-UFgavFlQg&t=288s) | **Interfaz de validación y categorías de etiqueta** | Muestra la interfaz de validación y las cuatro opciones que tenían los anotadores: positive, negative, no sentiment y mixed sentiment. |
| [05:18](https://www.youtube.com/watch?v=o-UFgavFlQg&t=318s) | **Entrenamiento distribucional vs. etiqueta mayoritaria** | Explica cómo repetir cada oración según sus cinco etiquetas para simular una distribución sobre labels, y cómo se define la etiqueta mayoritaria con al menos tres de cinco votos. |
| [06:22](https://www.youtube.com/watch?v=o-UFgavFlQg&t=382s) | **Estadísticas de ronda 1 y baseline humano** | Presenta los tamaños de train, dev y test, el 47% de ejemplos adversariales para Model 0 y el baseline humano de 88% calculado con F1 pareado. |
| [07:55](https://www.youtube.com/watch?v=o-UFgavFlQg&t=475s) | **Ejemplos y discrepancia en la categoría neutral** | Muestra ejemplos de confusión de Model 0 y argumenta que su neutral mezcla casos mixed y de alta incertidumbre, por lo que DynaSent captura mejor la neutralidad. |
| [09:34](https://www.youtube.com/watch?v=o-UFgavFlQg&t=574s) | **Ronda 2: Model 1 y reponderación del entrenamiento** | Describe cómo se entrenó Model 1 con upsampling de SST y de los datos distribucionales de ronda 1 para priorizar el dataset propio. |
| [10:38](https://www.youtube.com/watch?v=o-UFgavFlQg&t=638s) | **Trade-off de rendimiento en benchmarks externos** | Muestra que Model 1 mejora en DynaSent pero baja en Yelp, Amazon y otros benchmarks fijos, lo que atribuye a cambios en la semántica de las etiquetas. |
| [11:42](https://www.youtube.com/watch?v=o-UFgavFlQg&t=702s) | **Condición de prompt en la interfaz de Dynabench** | Explica que los workers partían de una oración real de Yelp para modificarla, lo que produjo oraciones más diversas y realistas. |
| [12:12](https://www.youtube.com/watch?v=o-UFgavFlQg&t=732s) | **Resultados de ronda 2 y baseline humano** | Reporta que los workers engañaron a Model 1 solo el 19% de las veces, los tamaños de los splits y un baseline humano de unos 90 con casi la mitad de los anotadores sin desacuerdos. |
| [13:46](https://www.youtube.com/watch?v=o-UFgavFlQg&t=826s) | **Cierre: neutralidad y benchmark evolutivo** | Resume el corrimiento de la categoría neutral hacia una noción más alineada con el sentido real y anuncia que se lanzarán nuevas rondas si hay progreso en las actuales. |
