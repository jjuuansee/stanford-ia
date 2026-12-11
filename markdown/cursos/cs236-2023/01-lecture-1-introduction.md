# Lecture 1 - Introduction

**CS236 — Deep Generative Models (2023)** · Clase 1 de 18 · 57 min · [Ver en YouTube](https://www.youtube.com/watch?v=XZ0PMRWXBEU)

## Resumen

Stefano, el instructor, presenta CS236 y explica la idea central de los modelos generativos profundos: si un modelo puede generar imágenes, texto, audio o video, es señal de que entiende los datos. Recorre aplicaciones en imágenes, audio, lenguaje, video, robótica y ciencia, y después describe el temario, los prerrequisitos y la evaluación del curso.

**Temas:** [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Modelos generativos como distribuciones de probabilidad p(x), Data simulators y señales de control (conditioning), Inverse graphics, Modelos de difusión (diffusion models), GANs (redes generativas adversarias), Modelos autoregresivos, Modelos de flujo (flow-based models), Modelos de variable latente y VAE, Modelos implícitos y two-sample tests, Inpainting y super-resolution, Imitation learning, Proyecto final (40% de la nota)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=XZ0PMRWXBEU) | **Bienvenida y entender es poder crear** | El instructor presenta el curso y la analogía de Feynman: si entendés un concepto, deberías poder generarlo. |
| [05:23](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=323s) | **Graphics, inverse graphics y priors vs. datos** | Compara la generación por computer graphics con los modelos estadísticos basados en datos y el espectro entre priors y datos. |
| [09:15](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=555s) | **Modelos generativos como distribuciones de probabilidad** | Define el modelo como una distribución p(x) que se entrena con datos, se muestrea para generar y funciona como simulador controlable. |
| [12:57](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=777s) | **Control por señales, medicina y detección de outliers** | Muestra cómo controlar el generador con bocetos, captions o mediciones de CT, y cómo la probabilidad sirve para detectar entradas anómalas o adversarias. |
| [16:03](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=963s) | **Evolución de GANs y difusión en imágenes** | Recorre el progreso de las GANs a los modelos de difusión y cómo estos impulsan sistemas de text-to-image como Stable Diffusion y DALL-E. |
| [21:20](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=1280s) | **Problemas inversos: inpainting, super-resolution y edición** | Explica cómo los modelos resuelven colorización, super-resolution, inpainting y edición de imágenes guiada por texto o bocetos. |
| [26:04](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=1564s) | **Audio y speech: WaveNet y text-to-speech** | Compara WaveNet con sistemas recientes de text-to-speech y muestra super-resolution aplicada a audio. |
| [28:13](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=1693s) | **Lenguaje, LLMs, traducción y generación de código** | Muestra modelos de lenguaje que completan texto, responden consultas y generan código y traducciones automáticas. |
| [33:29](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=2009s) | **Generación de video a partir de texto** | Muestra ejemplos de video generado desde captions o imágenes semilla, junto con sus limitaciones actuales de duración y coherencia. |
| [38:24](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=2304s) | **Robótica y diseño científico de moléculas y proteínas** | Explica el uso de imitation learning para generar trayectorias de acciones y de modelos generativos para diseñar fármacos, proteínas y catalizadores. |
| [41:32](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=2492s) | **Otras modalidades 3D y riesgo de deepfakes** | Menciona la generación de objetos 3D y advierte sobre los deepfakes y el potencial de uso indebido de estos sistemas. |
| [43:05](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=2585s) | **Enfoque del curso: representación, aprendizaje e inferencia** | Plantea las tres ideas clave: representar distribuciones con muchas variables, aprender comparando con los datos e inferir muestras eficientemente. |
| [47:50](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=2870s) | **Familias de modelos: autoregresivos, flujos, VAE, GAN y difusión** | Presenta el temario por familias: modelos con likelihood explícita, variables latentes, modelos implícitos como GANs y modelos basados en energía y difusión. |
| [50:26](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=3026s) | **Prerrequisitos: probabilidad, cálculo y PyTorch** | Indica los conocimientos previos necesarios, como probabilidad, cálculo, álgebra lineal, gradient descent y Python con PyTorch. |
| [51:57](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=3117s) | **Recursos del curso, notas y equipo docente** | Aclara que no hay libro de texto, que existen notas de clase y un sitio web en actualización, y que el equipo de TAs atiende por office hours y por Ed. |
| [53:06](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=3186s) | **Evaluación: homeworks, midterm y peso del proyecto** | Detalla tres homeworks de 15% cada uno, un midterm presencial y un proyecto que vale 40% de la nota. |
| [54:08](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=3248s) | **Proyecto final: hitos, formato y tipos de trabajo** | Describe los hitos del proyecto (propuesta, informe de avance, poster y reporte final), el trabajo en grupos de hasta tres personas y tres tipos típicos de proyecto. |
| [56:15](https://www.youtube.com/watch?v=XZ0PMRWXBEU&t=3375s) | **Sugerencias de proyectos, cloud credits y cierre** | Anuncia proyectos sugeridos por TAs y profesores, cupones de Google Cloud, ejemplos de años anteriores y el inicio de la próxima clase sobre autoregresivos. |
