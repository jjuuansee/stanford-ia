# Stanford Seminar - Smart Physical Systems from the Standpoint of an AI Company

**Videos sueltos de IA** · Clase 79 de 98 · 56 min · [Ver en YouTube](https://www.youtube.com/watch?v=1A5nVdup1-4)

## Resumen

Hiroshi (orador) presenta Preferred Networks, una empresa japonesa de deep learning enfocada en el mundo físico, y explica qué es el deep learning como una función que se aprende a partir de datos. Repasa ejemplos de conducción, picking, control de robots y drones, junto con las limitaciones fundamentales del método, y cierra con la estrategia de negocio y los valores de la empresa.

**Temas:** [Fundamentos de ML](../../temas/fundamentos-de-ml.md) · [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** deep learning como función entrada-salida, programación tradicional vs aprendizaje a partir de datos, overfitting y capacidad del modelo, interpolación vs extrapolación, supuesto iid y sesgo de muestreo, ground truth anotado por humanos, aprendizaje por refuerzo con simulador, Chainer y escalado multi-nodo con GPUs, tres olas históricas de la IA, modelo de negocio con software open source, consultoría vs crecimiento escalable

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=1A5nVdup1-4) | **Presentación del orador y de Preferred Networks** | Se presenta la trayectoria del orador en IBM y la historia, oficinas, tamaño y inversores de la empresa. |
| [03:26](https://www.youtube.com/watch?v=1A5nVdup1-4&t=206s) | **Enfoques de IA y sus tres olas históricas** | Se distinguen los enfoques de la IA desde distintas disciplinas y se recorren la IA simbólica, los sistemas expertos y el aprendizaje estadístico. |
| [10:22](https://www.youtube.com/watch?v=1A5nVdup1-4&t=622s) | **Qué significa IA: general vs especializada** | Se aclara que el término IA cambia según el contexto y se distingue la IA especializada, la que se usa hoy, de la IA general de la ciencia ficción. |
| [12:38](https://www.youtube.com/watch?v=1A5nVdup1-4&t=758s) | **Deep learning como función aprendida** | Se define el deep learning como una función que toma un input de alta dimensión y produce un output, sin necesidad de un modelo matemático explícito. |
| [15:23](https://www.youtube.com/watch?v=1A5nVdup1-4&t=923s) | **Modelado tradicional vs modelado estadístico** | Se compara programar con modelos conocidos contra ajustar un modelo a partir de datos de ejemplo, usando conversión de Celsius a Fahrenheit como caso. |
| [16:24](https://www.youtube.com/watch?v=1A5nVdup1-4&t=984s) | **Overfitting y la potencia de las redes profundas** | Se muestra cómo la elección de la familia de modelos genera overfitting y por qué una red con más parámetros que datos igual logra buenas aproximaciones. |
| [19:36](https://www.youtube.com/watch?v=1A5nVdup1-4&t=1176s) | **Entrenamiento de la red: ajuste iterativo de parámetros** | Se explica cómo se entrena una red para distinguir autos de perros ajustando millones de parámetros mediante muchas repeticiones de prueba y error. |
| [21:44](https://www.youtube.com/watch?v=1A5nVdup1-4&t=1304s) | **Ejemplos: conducción autónoma y picking en almacenes** | Se muestra la segmentación semántica de imágenes para conducción y la detección de objetos para picking, con datasets anotados a mano. |
| [25:29](https://www.youtube.com/watch?v=1A5nVdup1-4&t=1529s) | **Comandos de voz y colorización: datos generados por humanos** | Se describe cómo se recolectaron frases de usuarios para controlar robots y cómo se generaron pares de dibujos y fotos coloreadas para entrenar la colorización. |
| [29:57](https://www.youtube.com/watch?v=1A5nVdup1-4&t=1797s) | **Aprendizaje por refuerzo aplicado a autos y drones** | Se muestran autos y drones autónomos entrenados en simulador con recompensas y penalizaciones, y el uso de una segunda red para predecir el movimiento del drone. |
| [36:21](https://www.youtube.com/watch?v=1A5nVdup1-4&t=2181s) | **Costo computacional y framework Chainer** | Se estima la demanda de cómputo del entrenamiento y se presenta Chainer, el framework escalable, junto con el récord de ImageNet en 15 minutos con 1024 GPUs. |
| [41:11](https://www.youtube.com/watch?v=1A5nVdup1-4&t=2471s) | **Limitaciones fundamentales del deep learning** | Se explican tres límites: el supuesto de que el futuro se parece al pasado, la imposibilidad de generalizar fuera de los datos de entrenamiento y el sesgo del muestreo iid. |
| [45:31](https://www.youtube.com/watch?v=1A5nVdup1-4&t=2731s) | **Resumen: deep learning como nueva forma de programar** | Se recapitula que el deep learning reemplaza el modelo explícito por datos y señales de enseñanza, requiere mucho cómputo y no garantiza exactitud total. |
| [47:05](https://www.youtube.com/watch?v=1A5nVdup1-4&t=2825s) | **Modelo de negocio con software open source** | Se discute cómo ganar dinero con tecnología open source, evitando la consultoría que no escala, y se apuesta por proyectos conjuntos con empresas grandes. |
| [51:15](https://www.youtube.com/watch?v=1A5nVdup1-4&t=3075s) | **Cuatro valores de la empresa** | Se presentan los valores definidos en la PFN Value Week: motivación, aprender o morir, humildad con excelencia y hacer solo lo que nadie más puede hacer. |
| [55:31](https://www.youtube.com/watch?v=1A5nVdup1-4&t=3331s) | **Cierre y agradecimiento** | El orador cierra la charla agradeciendo a la audiencia y se escucha el aplauso final. |
