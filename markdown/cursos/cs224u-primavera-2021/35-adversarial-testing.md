# Adversarial Testing

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 35 de 63 · 8 min · [Ver en YouTube](https://www.youtube.com/watch?v=qLuAeFdbass)

## Resumen

La clase introduce los dataset artifacts en NLI: sesgos de los datasets como SNLI que permiten predecir la etiqueta mirando solo la hipótesis, con accuracy de 65-70% frente al 33% de azar. Después presenta el testing adversarial como forma de exponer las brechas de los sistemas, con ejemplos de Glockner et al. (sinónimos y negación) y Nie et al. (variación sintáctica).

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [NLP y embeddings](../../temas/nlp-y-embeddings.md)

**Conceptos:** dataset artifacts, NLI (SNLI), hypothesis-only models, sesgo lingüístico vs. artefacto, especificidad y generalidad léxica, negación y contradicción, testing adversarial, Breaking NLI (Glockner et al.), sustitución de sinónimos, variación sintáctica (Nie et al.), bag of words, generalización y robustez

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qLuAeFdbass) | **Presentación del tema: artefactos y testing adversarial** | Potts introduce la tercera parte de la serie sobre NLI y plantea la necesidad de sistemas robustos, ubicando el origen de la discusión en un proyecto de curso de 2016. |
| [00:35](https://www.youtube.com/watch?v=qLuAeFdbass&t=35s) | **Modelos hypothesis-only y su sorprendente desempeño** | Se define un modelo que descarta la premisa y solo usa la hipótesis, y se muestra que en SNLI logra 65-70% de accuracy, lo que cuestiona si el modelo resuelve realmente la tarea. |
| [01:36](https://www.youtube.com/watch?v=qLuAeFdbass&t=96s) | **Patrones de especificidad entre premisa e hipótesis** | Ejemplos léxicos como turtle y animal muestran que las premisas tienden a ser específicas y las hipótesis de entailment generales, mientras que la especificidad favorece la contradicción. |
| [02:39](https://www.youtube.com/watch?v=qLuAeFdbass&t=159s) | **Definición de artefacto y el caso de la negación** | Potts define artefacto como un sesgo que vuelve al sistema vulnerable a ataques adversarios aunque tenga motivación lingüística, usando la negación como ejemplo de sesgo que los humanos no explotan. |
| [04:14](https://www.youtube.com/watch?v=qLuAeFdbass&t=254s) | **Catálogo de artefactos conocidos en NLI** | Se revisan palabras que correlacionan casi perfectamente con una etiqueta, el uso de palabras generales en entailment, los modificadores en neutral, la negación en contradiction y la mayor longitud de las hipótesis neutral. |
| [05:47](https://www.youtube.com/watch?v=qLuAeFdbass&t=347s) | **Artefactos en otras tareas de NLU y lección general** | Potts sostiene que casi toda tarea de NLU tiene datasets con artefactos, por lo que hay que revisar críticamente los datos y la brecha entre lo que el sistema hace y lo que uno cree que hace. |
| [06:19](https://www.youtube.com/watch?v=qLuAeFdbass&t=379s) | **Testing adversarial y el caso Breaking NLI** | Se explica cómo modificar ejemplos reales de SNLI y se describe el trabajo de Glockner et al., que reemplaza 'sad' por 'unhappy' y muestra que los modelos predicen contradicción por la negación. |
| [07:21](https://www.youtube.com/watch?v=qLuAeFdbass&t=441s) | **Falta de sistematicidad y variación sintáctica (Nie et al.)** | Se concluye que los errores son idiosincráticos, y luego se muestra el experimento de Nie et al. que intercambia sujeto y objeto en la premisa, revelando que muchos sistemas se comportan como bag of words. |
