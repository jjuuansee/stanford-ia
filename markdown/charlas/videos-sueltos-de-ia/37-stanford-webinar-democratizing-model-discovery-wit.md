# Stanford Webinar - Democratizing Model Discovery with Neural Networks

**Videos sueltos de IA** · Clase 37 de 98 · 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=qt2G9LQMuXg)

## Resumen

La profesora Ellen Kuhl (Stanford) presenta el descubrimiento automático de modelos con constitutive neural networks, que usan redes neuronales con restricciones físicas para elegir modelos de materiales blandos a partir de datos experimentales. Muestra aplicaciones en tejido cardíaco, arterias, cerebro y carne artificial, y cierra con información sobre el curso en línea de Stanford.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** Descubrimiento automático de modelos (automated model discovery), Constitutive neural networks, Modelos constitutivos de materiales, Restricciones físicas en la arquitectura de la red, Función de activación con física incorporada, Interpretabilidad de parámetros físicos, Elementos finitos (finite element simulation), Tejido blando: arterias, corazón y cerebro, Modelo de carne artificial, Ensayos de tensión, compresión y corte, Combinación de términos: espacio de modelos, Propagación de Alzheimer en el cerebro

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=qt2G9LQMuXg) | **Presentación de la oradora y su trayectoria** | Se presenta a Ellen Kuhl, su perfil académico y su interés en la salud humana mediante simulación computacional. |
| [01:13](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=73s) | **Living Matter Lab y líneas de investigación** | Explica que el laboratorio combina herramientas basadas en física con machine learning para modelar corazón, arterias, pulmón, músculo y cerebro. |
| [02:15](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=135s) | **Modelado de materiales blandos frente al acero** | Compara el modelado de tejidos blandos con el de metales y describe los modelos clásicos de caucho, como Ogden o Mooney-Rivlin. |
| [03:19](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=199s) | **Selección de modelos y barreras de expertise** | Se explica que elegir el modelo correcto de una biblioteca requiere mucha experiencia, lo que limita su uso a expertos. |
| [04:21](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=261s) | **Automatizar la selección con redes neuronales** | Se presenta la idea de usar redes neuronales para descubrir el modelo a partir de los datos, sin depender del usuario. |
| [05:55](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=355s) | **Cómo usar el método con datos experimentales** | Se describen los ensayos de tensión, compresión y corte como entrada, y la base de datos online para empezar a practicar. |
| [06:58](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=418s) | **Personalización del modelo para cada paciente** | Se discute si los modelos pueden adaptarse a un corazón o paciente particular y cuánto difieren los tejidos sanos entre personas. |
| [08:01](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=481s) | **Espacio combinatorio de miles de modelos** | La red combina términos y puede explorar del orden de cientos de miles o millones de modelos, incluyendo algunos ya conocidos. |
| [09:04](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=544s) | **Qué son las constitutive neural networks** | Se explica por qué una red neuronal genérica no alcanza para modelos físicos y cómo las constitutive NN incorporan la física desde el diseño. |
| [10:05](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=605s) | **Restricciones físicas: simetría, plasticidad y generalización** | Se detalla cómo se codifican en la red la simetría del material, el comportamiento de carga y descarga y la inclusión de modelos previos como casos particulares. |
| [11:40](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=700s) | **Uso práctico: laptop, GitHub e integración con Abaqus** | El software corre en una laptop, está en GitHub y se conecta directamente con simulaciones de elementos finitos de Abaqus. |
| [13:13](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=793s) | **Interpretabilidad frente a la caja negra** | Se explica que los parámetros obtenidos tienen significado físico, como rigidez o módulo de corte, y que cada término puede asociarse a una componente del tejido. |
| [15:49](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=949s) | **Caso de estudio: carne artificial y su mecánica** | Se modeló la mecánica de productos de carne vegetal comparándola con carne real, considerando la anisotropía de las fibras. |
| [17:55](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=1075s) | **Del acero al cerebro: materiales cada vez más blandos** | Se repasa la historia de los ensayos de materiales hasta llegar al cerebro y su aplicación al estudio de golpes en la cabeza. |
| [19:58](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=1198s) | **Alcance a otros materiales y límites actuales** | Se discute que el método es más útil en materiales blandos, que hoy está validado para comportamiento elástico y que el siguiente paso son efectos dependientes del tiempo y la temperatura. |
| [22:32](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=1352s) | **Fluidos y propagación de Alzheimer en el cerebro** | Se plantea extender el enfoque a fluidos y se muestra un modelo de la propagación de Alzheimer basado en datos clínicos, con sus alcances y límites. |
| [24:06](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=1446s) | **Modelos multimaterial de cabeza con elementos finitos** | Se describe cómo segmentar una tomografía de la cabeza en piel, cráneo, cerebro y ventrículos, asignando propiedades a cada región para simular impactos. |
| [25:41](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=1541s) | **Presentación del curso en Stanford Online** | Se anuncia el curso de invierno, que puede tomarse en línea, y se indica dónde encontrar la información en la interfaz. |
| [27:45](https://www.youtube.com/watch?v=qt2G9LQMuXg&t=1665s) | **Contenido del curso, público y carga de trabajo** | Se describe que el curso enseña los métodos, da acceso al código y tiene un proyecto, con dedicación exigente de varias horas semanales. |
