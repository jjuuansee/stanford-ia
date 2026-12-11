# Lecture 13 - Brain-Computer Interfaces, Chaofei Fan

**CS224N — NLP with Deep Learning (Primavera 2024)** · Clase 14 de 23 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=tfVgHsKpRC8)

## Resumen

Chaofei Fan, del Stanford NPTL Lab, presenta las brain-computer interfaces (BCI) como herramienta para restaurar la comunicación y el movimiento en personas con parálisis. Explica cómo se registran las señales neuronales, cómo se decodifican con machine learning y cómo su laboratorio logró un sistema de habla decodificada en tiempo real para una participante con ELA. Cierra con el futuro de la habla interna y los dilemas éticos que plantea.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Brain-computer interface (BCI), EEG y su baja resolución, Spikes y tuning curves, Microelectrode arrays, Decodificación neural con ML, Fonemas como tokens intermedios, CTC loss, GRU vs. transformer en datos chicos, Beam search con language model, Word error rate (WER), Habla interna (inner speech), Privacidad mental y ética

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=tfVgHsKpRC8) | **Presentación y motivación: pacientes sin habla** | Chaofei presenta su laboratorio y el caso de Howard, con ELA o stroke, para mostrar por qué la BCI puede devolver comunicación y movimiento. |
| [05:23](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=323s) | **Historia de la BCI: de Caton a Berger** | Repasa cómo Caton midió la actividad eléctrica del cerebro en animales, cómo Berger inventó el EEG en 1924 y los primeros experimentos de control cerebral con música. |
| [10:08](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=608s) | **Neuronas, spikes y decodificación en monos** | Explica por qué el EEG tiene señal débil, describe los spikes de una neurona en la corteza motora y muestra con tuning curves y clasificación ML cómo decodificar la dirección de movimiento a partir de varias neuronas ruidosas. |
| [22:26](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=1346s) | **Técnicas de grabación: resolución espacial y temporal** | Compara las técnicas de registro cerebral según su resolución espacial y temporal y justifica el uso de multi-electrode arrays en la corteza. |
| [26:08](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=1568s) | **Arrays intracorticales y teclado virtual con la mente** | Describe cómo se implantan microelectrodos en un paciente con lesión medular y muestra el demo de 2017 donde una participante escribe en un teclado virtual solo con pensamiento, con preguntas de la audiencia. |
| [32:29](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=1949s) | **Brazo robótico, escritura a mano y velocidades** | Muestra el control de un brazo robótico con la mente en Caltech y la BCI de escritura a mano de 2021, y compara sus velocidades con el habla natural. |
| [36:23](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=2183s) | **Barreras para restaurar el habla y estudio ECoG** | Explica la complejidad del procesamiento del lenguaje en el cerebro, por qué conviene decodificar fonemas en lugar de articuladores y el estudio de ECoG de UCSF con vocabulario chico. |
| [41:07](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=2467s) | **Caso T12: arrays, resultados y demo de habla** | Presenta a la participante T12 con ELA, los cuatro arrays en corteza motora y Broca, los resultados de clasificación de fonemas y palabras, y el demo de decodificación de habla en tiempo real, incluido el habla silenciosa. |
| [48:04](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=2884s) | **Recolección de datos y decodificar fonemas** | Describe cómo se recolectan los pares neuronales y oraciones en bloques durante varias sesiones, y por qué el problema se plantea como neural features a fonemas y luego a palabras. |
| [51:47](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=3107s) | **CTC y GRU para alinear señales y fonemas** | Explica la alineación monótona entre señal y fonemas, la CTC loss con blank token y por qué usa GRU en lugar de LSTM o transformers con un dataset chico. |
| [58:09](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=3489s) | **Beam search, language models y evaluación** | Muestra cómo el beam search combina las probabilidades de fonemas con un n-gram en tiempo real y un transformer para reranking, y cierra con la evaluación por word error rate (cerca del 25%) y los datos abiertos. |
| [1:04:30](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=3870s) | **Impacto en la participante y futuro de la BCI** | Muestra la reacción de T12 al poder hablar y repasa BCI multimodales de UCSF y el sistema de UC Davis con cuatro arrays, que llegó a un word error rate cercano a cero. |
| [1:07:14](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=4034s) | **Habla interna: resultados preliminares** | Presenta el trabajo de su laboratorio para decodificar el habla interna, con precisión alta en habla intentada y resultados todavía por encima del azar en imaginada. |
| [1:09:24](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=4164s) | **Dilemas éticos: privacidad mental y mejora** | Plantea las preguntas éticas sobre decodificar pensamientos privados, memorias o miedos, y sobre la mejora cognitiva con BCI, sin dar respuestas cerradas. |
| [1:11:29](https://www.youtube.com/watch?v=tfVgHsKpRC8&t=4289s) | **Cierre y agradecimientos** | Resume que la BCI combina AI, neurociencia y neuroingeniería, y que su aporte principal es dar esperanza a personas como Howard y T12, y agradece a su laboratorio. |
