# Stanford Seminar - Multi-Sensory Neural Objects: Modeling, Inference, and Applications in Robotics

**Videos sueltos de IA** · Clase 53 de 98 · 1 h 06 min · [Ver en YouTube](https://www.youtube.com/watch?v=6b5M0kx_MKg)

## Resumen

La charla de Jiajun Wu presenta un enfoque para modelar objetos reales como 'neural objects' multisensoriales, que combinan apariencia visual, sonido y tacto. Para lograrlo invierte procesos de simulación diferenciable a partir de observaciones reales y propone el dataset ObjectFolder. Cierra con trabajos recientes de inferencia no supervisada de objetos 3D a partir de una sola imagen, como Slot Attention y EISEN.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md)

**Conceptos:** Representaciones neuronales implícitas, NeRF y volume rendering, Object-centric neural scattering function (OSF), Inverse rendering, Simulación diferenciable, Síntesis modal de sonido, Sensado táctil (Taxim/GelSight), ObjectFolder 2.0, Slot Attention, Segmentación no supervisada por movimiento (EISEN), Transformer multisensorial con atención, Real-to-sim

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=6b5M0kx_MKg) | **Presentación y motivación de los objetos multisensoriales** | Se presenta el trabajo sobre modelado de objetos con enfoque object-centric para aplicaciones en visión, gráficos y robótica. |
| [00:41](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=41s) | **Apariencia, sonido y tacto como propiedades de objetos** | Se argumenta que un objeto debe modelarse por su geometría, materiales, sonido y respuesta táctil, no solo por su imagen. |
| [03:48](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=228s) | **Limitaciones de los datasets de objetos existentes** | Se comparan ShapeNet, con texturas simples y sin física, y YCB, con objetos reales pero difíciles de conseguir y estandarizar. |
| [05:54](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=354s) | **Modelo físico de objetos y rendering como simulación** | Se describe el estado físico de un objeto (intrínsecos, extrínsecos y escena) y el rendering como un proceso de simulación que produce las observaciones. |
| [07:27](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=447s) | **Simulación diferenciable para invertir el proceso** | Se explica que hacer diferenciables el rendering y la dinámica permite usar backpropagation y optimización por gradiente para inferir propiedades del objeto a partir de observaciones. |
| [09:00](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=540s) | **NeRF: representación implícita y volume rendering** | Se explica cómo NeRF mapea posición y ángulo de vista a color y densidad, y se integra con volume rendering para aprender de imágenes. |
| [11:03](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=663s) | **Por qué NeRF no es object-centric** | NeRF codifica la iluminación junto con el objeto, por lo que no permite relighting ni separar propiedades intrínsecas del objeto. |
| [13:05](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=785s) | **Object-centric neural scattering function (OSF)** | Se propone una función que condiciona la luz incidente y modela la transferencia de radiancia para capturar materiales, reflexiones y translucidez. |
| [17:42](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=1062s) | **Resultados de OSF y composición de escenas** | Se muestran reconstrucciones de objetos opacos y translúcidos, con relighting y composición de escenas mediante ray tracing. |
| [18:44](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=1124s) | **Modelo físico del sonido: síntesis modal** | El sonido se modela como suma de modos de vibración con frecuencias, ganancias y amortiguamientos, que pueden expresarse como un modelo diferenciable. |
| [20:17](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=1217s) | **Inferencia de impactos y respuestas acústicas por gradiente** | Se optimizan las fuerzas de impacto y las respuestas impulsivas para que el espectrograma simulado coincida con el grabado de un objeto real. |
| [22:50](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=1370s) | **ObjectFolder: dataset de objetos neuronales** | Cada objeto se representa como redes neuronales para visión, audio y tacto, con una representación implícita uniforme pensada como benchmark. |
| [26:27](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=1587s) | **ObjectFolder 2.0 y renderizado en tiempo real** | Se usan redes más chicas para acelerar el render, lo que permite obtener apariencia y sonido en tiempo real, con validación contra grabaciones reales. |
| [30:36](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=1836s) | **Simulación táctil y aplicaciones en robótica** | Se muestran imágenes táctiles generadas según la posición, orientación y profundidad de contacto, y aplicaciones de localización y reconstrucción de forma. |
| [32:42](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=1962s) | **Transformer multisensorial y demo de verter** | Se integran visión, audio y tacto con un Transformer basado en atención, y se muestra un robot que vierte exactamente 40 gramos de bolitas usando el sonido. |
| [35:19](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=2119s) | **Datos ruidosos del mundo real** | Se plantea que, para virtualizar objetos reales, hay que lidiar con oclusiones, ruido acústico y objetos que interactúan, sin controlar el entorno. |
| [37:24](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=2244s) | **Inferencia no supervisada de objetos 3D desde imágenes** | Se busca aprender representaciones de objetos sin categorías ni supervisión, explicando el proceso de formación de la imagen y siendo consciente de la geometría 3D. |
| [42:35](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=2555s) | **Slot Attention con decodificador neuronal condicionado** | Se combina Slot Attention con un decodificador condicionado por vectores latentes para reconstruir geometría y reflectancia de cada objeto y del fondo. |
| [46:15](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=2775s) | **Limitaciones de Slot Attention en escenas complejas** | Slot Attention depende de cues de apariencia y falla con texturas complejas, porque no captura que un objeto se mueve como un todo. |
| [47:46](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=2866s) | **EISEN: segmentación guiada por movimiento** | Se propone aprender qué constituye un objeto a partir de patrones de movimiento conjunto, y luego usar una sola imagen para segmentar sin supervisión. |
| [50:20](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=3020s) | **Resultados de segmentación y reconstrucción 3D** | Se muestran resultados de segmentación category-agnostic y re-renderizado desde nuevos puntos de vista a partir de una sola imagen, incluso con objetos nuevos. |
| [54:04](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=3244s) | **Mensaje final: qué aprender y qué modelar a mano** | Se sostiene que las redes neuronales deben aprender propiedades físicas difíciles de modelar analíticamente, mientras que otras partes conviene dejarlas explícitas. |
| [56:09](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=3369s) | **Preguntas sobre tacto, actualización del dataset y representaciones** | Se responde si el tacto aporta más que una cámara, cómo actualizar ObjectFolder con mejores simuladores y si NeRF es la representación adecuada para robótica. |
| [1:01:49](https://www.youtube.com/watch?v=6b5M0kx_MKg&t=3709s) | **Preguntas sobre simulación de sonido y visión en el vertido** | Se discute simular interacciones entre objetos como impactos sucesivos, las limitaciones con sonidos como rascar, y cómo se combinan visión y audio en la tarea de verter. |
