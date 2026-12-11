# Robust Machine Learning

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 52 de 60 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=xr8AHGlieOE)

## Resumen

La charla de Tatsu Hashimoto en CS221 (Stanford) explica por qué los modelos de machine learning fallan cuando los datos de test difieren de los de entrenamiento. Repasa tres grandes problemas: discriminación contra minorías, vulnerabilidad a adversarial examples y falta de comprensión por shortcut learning. Cierra con enfoques para generalizar bajo distribution shift, como reweighting, domain adaptation y optimización minimax.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** distribution shift, covariate shift, label shift, concept drift, sesgo contra minorías, adversarial examples, features no robustas, adversarial training, shortcut learning, reweighting, domain adaptation, optimización minimax

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=xr8AHGlieOE) | **Presentación del orador y contexto de la charla** | Se presenta a Tatsu Hashimoto y se introduce el tema de robustez en machine learning como un problema central en los despliegues reales. |
| [01:40](https://www.youtube.com/watch?v=xr8AHGlieOE&t=100s) | **Progreso del ML y el problema del distribution shift** | Se muestran los avances en reconocimiento de imágenes y NLP y se plantea que los modelos fallan cuando el test no se parece al entrenamiento, presentando tres clases de problemas. |
| [04:18](https://www.youtube.com/watch?v=xr8AHGlieOE&t=258s) | **Sesgos de dependency parsing contra African-American English** | Se explica la tarea de dependency parsing y el estudio de Blodgett (2016), que muestra una brecha de unos 14 puntos de LAS entre inglés estándar y AAE. |
| [08:27](https://www.youtube.com/watch?v=xr8AHGlieOE&t=507s) | **Sesgos en video captioning y reconocimiento facial** | Se muestran peores tasas de error en voces femeninas y de acentos escoceses en captioning de YouTube, y el estudio Gender Shades con peor desempeño en mujeres de piel oscura. |
| [13:07](https://www.youtube.com/watch?v=xr8AHGlieOE&t=787s) | **Identificación de idioma y daños representacionales** | Se analizan errores de language identification que no reconocen el AAE como inglés y se distinguen daños representacionales, de utilidad y el beneficio económico desigual. |
| [16:51](https://www.youtube.com/watch?v=xr8AHGlieOE&t=1011s) | **Preguntas sobre fairness: datos balanceados y auditoría** | Se responde que el dataset perfectamente balanceado no existe, que hay que diseñar modelos que funcionen en grupos chicos, y cómo auditar modelos y elegir subpoblaciones. |
| [21:41](https://www.youtube.com/watch?v=xr8AHGlieOE&t=1301s) | **Adversarial examples: ejemplos y por qué ocurren** | Se muestran perturbaciones imperceptibles que cambian la predicción (panda a gibbon, stickers en señales de tránsito) y la hipótesis de que el modelo usa features no robustas. |
| [27:31](https://www.youtube.com/watch?v=xr8AHGlieOE&t=1651s) | **Preguntas sobre adversarial: features no robustas y adversarial training** | Se discute por qué un ejemplo se clasifica de cierta forma, la definición ad hoc de feature robusta, el adversarial training y los ataques white-box en sistemas como autos autónomos. |
| [34:20](https://www.youtube.com/watch?v=xr8AHGlieOE&t=2060s) | **Shortcut learning y falta de comprensión** | Se define el shortcut learning como usar atajos del entrenamiento en vez del razonamiento real, y se cuenta la historia del tanque como advertencia. |
| [38:01](https://www.youtube.com/watch?v=xr8AHGlieOE&t=2281s) | **Ejemplos de shortcuts en imágenes y medicina** | Se revisan casos de iris con mascara, el concurso de pesca de Kaggle con el barco como atajo, marcas quirúrgicas, reglas en rayos X y el hospital como atajo. |
| [43:20](https://www.youtube.com/watch?v=xr8AHGlieOE&t=2600s) | **Shortcuts en datasets: watermarks y entailment** | Se muestran el watermark en las imágenes de caballos de Pascal VOC y los sesgos de negación y hypothesis-only en el dataset de entailment de NLP. |
| [48:07](https://www.youtube.com/watch?v=xr8AHGlieOE&t=2887s) | **Preguntas sobre capacidad, interpretabilidad y active learning** | Se debate si modelos más grandes evitan mejor los shortcuts, cómo usar atribución de features (Shapley) y si el active learning ayuda a corregir sesgos. |
| [57:02](https://www.youtube.com/watch?v=xr8AHGlieOE&t=3422s) | **Breakout: ¿las fallas son inevitables y los humanos son robustos?** | Se propone a los estudiantes discutir en grupos si la fragilidad es inevitable y qué hace robustos a los humanos frente a las máquinas. |
| [58:07](https://www.youtube.com/watch?v=xr8AHGlieOE&t=3487s) | **Tipos de distribution shift: covariate, label y concept drift** | Se definen tres tipos de cambio de distribución con ejemplos de reconocimiento facial y se explica cuándo el problema es tratable. |
| [1:00:09](https://www.youtube.com/watch?v=xr8AHGlieOE&t=3609s) | **Domain adaptation con datos no etiquetados** | Se presentan unsupervised y supervised domain adaptation usando MNIST y SVHN, y la idea de generalizar al test con datos de la distribución objetivo sin etiquetas. |
| [1:02:43](https://www.youtube.com/watch?v=xr8AHGlieOE&t=3763s) | **Reweighting y el problema de la falta de overlap** | Se explica reponderar los datos por su probabilidad de aparición y por qué los pesos explotan cuando no hay solapamiento entre train y test. |
| [1:05:21](https://www.youtube.com/watch?v=xr8AHGlieOE&t=3921s) | **Distancias entre dominios y redes para adaptación** | Se presenta la cota de error con distancia entre dominios, por qué suele ser vacía en la práctica y cómo las redes adversariales aprenden representaciones indistinguibles entre dominios. |
| [1:07:29](https://www.youtube.com/watch?v=xr8AHGlieOE&t=4049s) | **Optimización minimax sobre conjuntos de distribuciones** | Se describe entrenar para el peor caso dentro de un conjunto de posibles distribuciones de test, con sus límites por conjuntos muy chicos o muy grandes, y su aplicación a fairness, adversarios y shortcuts. |
| [1:10:04](https://www.youtube.com/watch?v=xr8AHGlieOE&t=4204s) | **Cierre y agradecimientos** | Se cierra la charla, se agradece al orador y se invita a estudiar los problemas abiertos de robustez. |
