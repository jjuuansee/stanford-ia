# AI and Robotics - Chelsea Finn & Andrew Ng

**AI Luminaries** · Clase 5 de 11 · 33 min · [Ver en YouTube](https://www.youtube.com/watch?v=IT734HriiHQ)

## Resumen

Andrew Ng conversa con Chelsea Finn (Stanford) sobre por qué la robótica es difícil de generalizar: las demos impresionantes suelen funcionar solo en entornos controlados. Finn explica sus líneas de trabajo en datos diversos, simulación, meta-learning y reinforcement learning, y comenta cómo es trabajar en un laboratorio de robótica y qué recursos sirven para empezar.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md)

**Conceptos:** Generalización en robótica, Robustez ante cambios del entorno, Datos diversos recolectados por robots, Simulación y brecha sim-to-real, Robots en entornos no controlados (hogares), Meta-learning, Optimización bilevel, Debugging de hardware y software, Reward function aprendida, Reinforcement learning end-to-end desde pixeles, Datasets compartidos para robótica, ROS (Robot Operating System)

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=IT734HriiHQ) | **Presentación y elección de la carrera** | Finn cuenta por qué eligió computer science y machine learning por su flexibilidad y su interés en que las computadoras perciban y actúen. |
| [02:43](https://www.youtube.com/watch?v=IT734HriiHQ&t=163s) | **Demos de robots y robustez ante cambios** | Se discute qué pueden hacer realmente los robots, por qué los videos impresionantes suelen estar ajustados a un entorno particular y qué preguntas hacerse ante una demo. |
| [05:19](https://www.youtube.com/watch?v=IT734HriiHQ&t=319s) | **Datos diversos para generalizar en robótica** | Finn propone replicar el éxito de los grandes datasets en robótica usando datos recolectados por los propios robots, demostraciones y videos de humanos. |
| [07:24](https://www.youtube.com/watch?v=IT734HriiHQ&t=444s) | **Simulación y sus límites** | Se analiza por qué la simulación ayuda pero no alcanza: la física imprecisa, el costo computacional y el trabajo manual de crear contenido realista. |
| [10:02](https://www.youtube.com/watch?v=IT734HriiHQ&t=602s) | **Robots en hogares y cocinas** | Finn explica que los entornos controlados como las fábricas funcionan bien, y que el objetivo a largo plazo es llevar robots a hogares y oficinas recolectando datos allí. |
| [11:08](https://www.youtube.com/watch?v=IT734HriiHQ&t=668s) | **Cuántas cocinas necesita un robot** | Ng pregunta cuántos ejemplos hacen falta para que un robot haga una tarea en una cocina nueva, y Finn estima decenas o miles según la complejidad, con límites aun así. |
| [12:44](https://www.youtube.com/watch?v=IT734HriiHQ&t=764s) | **Meta-learning: aprender a aprender** | Se explica cómo el meta-learning optimiza la capacidad de adaptarse rápido a nuevas situaciones, desde ajustar un learning rate hasta optimizar todo el algoritmo, con el enfoque bilevel de la tesis de Finn. |
| [14:53](https://www.youtube.com/watch?v=IT734HriiHQ&t=893s) | **Trabajo diario en un laboratorio de robótica** | Finn describe el flujo de trabajo: simulación, control del robot real, recolección de datos con VR y evaluación de modelos corriendo en hardware. |
| [17:04](https://www.youtube.com/watch?v=IT734HriiHQ&t=1024s) | **Debugging de hardware y software** | Se compara depurar software y machine learning con depurar robots, donde los fallos pueden venir de motores, cámaras o datos, y se habla de la dificultad de reemplazar piezas. |
| [19:49](https://www.youtube.com/watch?v=IT734HriiHQ&t=1189s) | **Desafíos del reinforcement learning en robots** | Se analiza que el mundo real no da score, por lo que hay que aprender la reward function (con demostraciones o inverse RL) y automatizar el reseteo entre intentos. |
| [22:27](https://www.youtube.com/watch?v=IT734HriiHQ&t=1347s) | **Primeros trabajos end-to-end de píxeles a torques** | Finn relata cómo una red neuronal mapeó directamente imágenes de cámara a torques de articulaciones, un enfoque que al principio fue resistido por la comunidad robótica. |
| [24:36](https://www.youtube.com/watch?v=IT734HriiHQ&t=1476s) | **Futuro: end-to-end y datasets más grandes** | Finn predice que crecerá el uso de redes neuronales en robótica y que la mayoría de los proyectos deberían reutilizar datasets mucho más grandes, como ImageNet en visión. |
| [26:45](https://www.youtube.com/watch?v=IT734HriiHQ&t=1605s) | **Estandarizar plataformas para compartir datos** | Se propone empezar con una plataforma robótica común y datos diversos sobre ella, y luego diversificar gradualmente hardware, controladores y entornos. |
| [27:51](https://www.youtube.com/watch?v=IT734HriiHQ&t=1671s) | **Reinforcement learning fuera de la robótica** | Finn cuenta un trabajo de meta-RL que da feedback a estudiantes de programación analizando bugs en juegos como Breakout, y Ng comenta anécdotas sobre soldadura. |
| [29:26](https://www.youtube.com/watch?v=IT734HriiHQ&t=1766s) | **Consejos para empezar en RL y robótica** | Finn recomienda construir algo propio, empezar en simulación o con hardware barato como LEGO o un smartphone, y aclara que la robótica es muy difícil pero gratificante. |
| [31:37](https://www.youtube.com/watch?v=IT734HriiHQ&t=1897s) | **Recursos para aprender RL y robótica** | Se mencionan cursos, el libro de Sutton y Barto, el motor de física MuJoCo y ROS como herramienta para interactuar con robots. |
| [32:41](https://www.youtube.com/watch?v=IT734HriiHQ&t=1961s) | **Cierre y presentación de la invitada** | Ng y Finn cierran reconociendo que el campo se vuelve más accesible cada año y se despiden. |
