# Multimodal Modeling for Precision Medicine

**EE292R — AI and Data for Science** · Clase 4 de 3 · 59 min · [Ver en YouTube](https://www.youtube.com/watch?v=GyjB3GYxEj0)

## Resumen

Charla de una investigadora de la Escuela de Medicina de Stanford sobre modelado multimodal para medicina de precisión en oncología y neurología. Cubre data fusion supervisado, imputación de RNA-seq desde imágenes de histopatología, generación de imágenes sintéticas con diffusion y flow matching, y modelos de base y generativos para MRI cerebral y CT de tórax en 3D.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** multimodal data fusion, early/late/intermediate fusion, missing modalities, vision transformer, RNA-seq desde H&E, diffusion condicionada, variational autoencoder, masked autoencoder 3D, flow matching, linear probe, GRPO post-training, datos sintéticos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=GyjB3GYxEj0) | **Introducción y plan de la charla** | Se presenta el esquema: modelado multimodal supervisado, datos faltantes, imputación, generación sintética y trabajo en radiología. |
| [00:40](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=40s) | **Data fusion multimodal en oncología** | Se muestran modelos que combinan multiomics, patología, imágenes y datos clínicos con embeddings por modalidad para predecir pronóstico, y la comparación entre early, late e intermediate fusion. |
| [05:23](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=323s) | **Desafíos: modalidades faltantes y radiología** | Se plantea que no todos los pacientes tienen todas las modalidades y que los embeddings de imágenes radiológicas recién ahora son viables. |
| [06:30](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=390s) | **Imputar RNA-seq desde histopatología (Sequoia)** | Un vision transformer sobre patches de whole slide images, con feature extractors como ResNet o UNI, predice la expresión de unos 20.000 genes. |
| [09:39](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=579s) | **Preguntas sobre resolución y patches** | Se discute si hace falta trabajar con imágenes gigantes, la resolución de magnificación y la posibilidad de modelos multiescala. |
| [11:16](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=676s) | **Arquitectura y resultados de la predicción de genes** | Se clusterizan los features de los patches y se comparan ResNet vs UNI y tres modelos, con miles de genes predichos con alta correlación y validación externa. |
| [15:27](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=927s) | **Predicción espacial y casos de uso** | Se visualiza la expresión génica por patch contra spatial transcriptomics y se plantea su uso para estratificar pacientes y predecir respuesta a drogas. |
| [17:05](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=1025s) | **Generar imágenes de tejido desde RNA-seq** | Un VAE reduce la expresión a 200 medias y varianzas que condicionan un cascaded diffusion model, y patólogos no distinguen imágenes reales de sintéticas. |
| [19:47](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=1187s) | **Preguntas: información complementaria y datos escasos** | Se debate si imagen y RNA-seq aportan información distinta, el rol del VAE, la heterogeneidad espacial y la escasez de cohortes multimodales. |
| [26:24](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=1584s) | **Validación y uso de datos sintéticos** | Se evalúa la distribución de células con HoVer-Net, el pretraining con datos sintéticos mejora la predicción de MSI y el modelo se extiende a 33 tejidos y 30 millones de imágenes. |
| [29:02](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=1742s) | **Autoencoders para MRI cerebral 3D** | Se comparan U-NET, VAE y autoencoder regular sobre UK Biobank y cohortes de enfermedad, y el autoencoder regular da mejores representaciones para tareas downstream. |
| [35:24](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=2124s) | **Foundation model y generador de MRI cerebral** | Se arma un masked autoencoder 3D sobre 35.000 volúmenes armonizados y un generador condicional con flow matching y diffusion transformers. |
| [40:51](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=2451s) | **Resultados con linear probe y simulación de Alzheimer** | Los embeddings congelados predicen IDH1, grado tumoral y edad cerebral, y el modelo simula la progresión longitudinal a Alzheimer. |
| [43:29](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=2609s) | **Preguntas sobre interpretabilidad y validación** | Se discute cómo comparar lo que capta el modelo con lo que mira un radiólogo, con validación indirecta y tests ciegos. |
| [47:10](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=2830s) | **Generación de CT de tórax con GRPO** | Se genera CT 3D con VAE y flow matching condicionados en hallazgos y demografía, y el post-training con GRPO mejora las métricas. |
| [52:28](https://www.youtube.com/watch?v=GyjB3GYxEj0&t=3148s) | **Resumen y preguntas finales** | Se cierra con la reward en GRPO, el uso de Marlowe, la curación de datos, el uso clínico, la transferencia adulto-pediátrico y por qué generar imágenes desde moleculares. |
