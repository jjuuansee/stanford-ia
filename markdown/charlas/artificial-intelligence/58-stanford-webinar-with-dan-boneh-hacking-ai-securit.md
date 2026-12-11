# Stanford Webinar with Dan Boneh - Hacking AI: Security & Privacy of Machine Learning Models

**Artificial Intelligence** · Clase 58 de 58 · 58 min · [Ver en YouTube](https://www.youtube.com/watch?v=vKikt2d9PE0)

## Resumen

Dan Boneh presenta una charla introductoria sobre la seguridad y privacidad de los modelos de machine learning, recorriendo el pipeline de entrenamiento e inferencia y sus vulnerabilidades. Cubre ataques de data poisoning, adversarial examples (con casos como ad blocking, malware y NLP), mecanismos de protección como hardware enclaves y el entrenamiento con differential privacy, y cierra con una sesión de preguntas sobre malware, robustez y computación cuántica.

**Temas:** [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md)

**Conceptos:** Adversarial examples, Data poisoning, FGSM (Fast Gradient Sign Method), Transferability, Hardware enclaves, Slalom (GPU con verificación), Differential privacy, Epsilon (presupuesto de privacidad), Gradient descent con ruido, Transfer learning, Perceptual ad blocking, Criptografía post-cuántica

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=vKikt2d9PE0) | **Presentación del orador y del webinar** | El moderador presenta a Dan Boneh, su trayectoria en criptografía aplicada y sus materiales educativos, y explica el formato de preguntas. |
| [01:10](https://www.youtube.com/watch?v=vKikt2d9PE0&t=70s) | **Introducción y pipeline del machine learning supervisado** | Se describe el flujo de recolección de datos, entrenamiento e inferencia con el ejemplo de autos autónomos que reconocen señales de tránsito. |
| [05:16](https://www.youtube.com/watch?v=vKikt2d9PE0&t=316s) | **Data poisoning durante el entrenamiento** | Se muestra cómo modificar una sola imagen del conjunto de entrenamiento con ruido diseñado puede hacer que el modelo clasifique perros como peces. |
| [07:53](https://www.youtube.com/watch?v=vKikt2d9PE0&t=473s) | **Adversarial examples en inferencia** | Se explica cómo una perturbación casi invisible hace que una imagen de gato sea clasificada como guacamole, usando la dirección del gradiente (FGSM) y el concepto de zonas de decisión. |
| [12:31](https://www.youtube.com/watch?v=vKikt2d9PE0&t=751s) | **Ejemplos reales: anteojos, señales de tránsito y audio** | Se muestran ataques físicos como anteojos impresos que engañan reconocimiento facial, stickers en señales de stop y ruido de audio que activa asistentes de voz. |
| [15:36](https://www.youtube.com/watch?v=vKikt2d9PE0&t=936s) | **Por qué importan los adversarial examples y defensas** | Se discute la importancia de entender fallas bajo ataque, la carrera entre defensas y ataques, y las limitaciones de defender solo contra un tipo de perturbación. |
| [19:42](https://www.youtube.com/watch?v=vKikt2d9PE0&t=1182s) | **Robustez humana, transferibilidad y ad blocking** | Se comparan con ilusiones ópticas humanas, se explica la transferibilidad entre modelos y se presenta cómo se evade un bloqueador de anuncios basado en visión por computadora. |
| [29:04](https://www.youtube.com/watch?v=vKikt2d9PE0&t=1744s) | **Protección de datos de inferencia en la nube con enclaves** | Se presenta el escenario de un usuario que no confía en la nube y el uso de hardware enclaves (como Intel SGX) para proteger datos y modelos. |
| [33:10](https://www.youtube.com/watch?v=vKikt2d9PE0&t=1990s) | **Slalom: usar GPUs con enclaves y verificación** | Se describe un protocolo multi-ronda entre CPU con enclave y GPU sin enclave que cifra las operaciones y verifica resultados, con mejoras de rendimiento frente a la CPU. |
| [36:17](https://www.youtube.com/watch?v=vKikt2d9PE0&t=2177s) | **Privacidad de los datos de entrenamiento y differential privacy** | Se plantea el riesgo de extraer datos de entrenamiento desde el modelo y se introduce differential privacy mediante ruido en el gradient descent y el parámetro epsilon. |
| [45:07](https://www.youtube.com/watch?v=vKikt2d9PE0&t=2707s) | **Trade-off entre privacidad y precisión; transfer learning privado** | Se muestra la caída de precisión del entrenamiento privado, la ventaja de features preentrenadas con datos públicos y el cierre con referencias bibliográficas. |
| [47:42](https://www.youtube.com/watch?v=vKikt2d9PE0&t=2862s) | **Preguntas: malware, NLP y medición de robustez** | Se responde sobre detección de malware con ML, ataques adversarios en procesamiento de lenguaje natural, por qué no se detecta el poisoning y si existen métricas de robustez. |
| [53:58](https://www.youtube.com/watch?v=vKikt2d9PE0&t=3238s) | **Computación cuántica y criptografía post-cuántica** | Se explica el impacto de la computación cuántica sobre la criptografía de clave pública y la transición a esquemas post-cuánticos como los que estandariza NIST. |
