# Stanford Seminar - Neural Networks on Chip Design from the User Perspective

**Videos sueltos de IA** · Clase 67 de 98 · 58 min · [Ver en YouTube](https://www.youtube.com/watch?v=bxZMJOu0Emo)

## Resumen

Charla de Stanford sobre el diseño de aceleradores de hardware para inferencia de redes neuronales, desde la perspectiva del usuario, con foco en FPGA y ASIC. El expositor repasa su trayectoria desde Tsinghua y Microsoft Research Asia hasta la adquisición de su empresa por Xilinx. Luego presenta trabajos de investigación sobre interrupciones en robótica, reconfiguración en la nube, tolerancia a fallos y seguridad de pesos en memorias no volátiles.

**Temas:** [Sistemas, GPUs y eficiencia](../../temas/sistemas-gpus-y-eficiencia.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md)

**Conceptos:** Inferencia en hardware dedicado, FPGA vs. ASIC vs. GPU, Cuantización a 8 bits, Pruning y matrices dispersas, Compilador a DPU (ISA), Eficiencia energética (TOPS/W), Interrupciones con instrucciones virtuales, Reconfiguración dinámica de FPGA, Bit flips y tolerancia a fallos, NAS para robustez, Memorias no volátiles (RRAM), Cifrado selectivo de pesos

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:10](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=10s) | **Contexto de la era de la IA y mercado de hardware** | Se plantea que la IA redefine el hardware hacia diseños guiados por aplicación y se estima el enorme volumen de mercado de chips embebidos. |
| [05:19](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=319s) | **Trayectoria del expositor y primeros aceleradores FPGA** | Cuenta su paso por EDA, Microsoft Research Asia con FPGA para ranking y el inicio de su línea de investigación en Tsinghua. |
| [06:24](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=384s) | **Por qué enfocarse en inferencia y no en entrenamiento** | Explica que la GPU domina el entrenamiento con multiplicaciones densas, mientras que la inferencia ofrece oportunidades por consumo y latencia. |
| [08:28](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=508s) | **Tres palancas para mejorar la eficiencia energética** | Define el rendimiento pico, la utilización de los núcleos y la reducción de carga de trabajo como claves para un motor de inferencia eficiente. |
| [11:06](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=666s) | **Flujo completo: compresión, compilador y DPU** | Describe el flujo que integra pruning y cuantización, un compilador desde Caffe o TensorFlow y un procesador DPU con ISA propia en FPGA. |
| [16:16](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=976s) | **Aplicaciones objetivo y adquisición por Xilinx** | Menciona las aplicaciones de ciudades inteligentes, data center y asistencia de conducción, y cómo la empresa fue adquirida por Xilinx. |
| [19:21](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=1161s) | **Relevamiento de aceleradores: potencia vs. GOPS** | Muestra un gráfico comparativo de ASIC, FPGA y GPU, y analiza cuántos TOPS/W se logran según el rango de potencia del dispositivo. |
| [23:03](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=1383s) | **Panorama de chips de IA: empresas y edge** | Revisa el mercado de chips de IA con gigantes tecnológicos, startups y proveedores de IP, y propone el edge y las estaciones base 5G como oportunidad. |
| [27:12](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=1632s) | **Robótica móvil: interrupciones en aceleradores CNN** | Presenta cómo permitir interrupciones entre tareas CNN en un mismo acelerador usando instrucciones virtuales para odometría y reconocimiento de lugar. |
| [33:39](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=2019s) | **Compartición de recursos y reconfiguración en la nube** | Propone dividir FPGA en núcleos más chicos y separar el compilador en etapa estática y dinámica para reducir el costo de reconfiguración. |
| [39:55](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=2395s) | **Tolerancia a fallos por radiación y NAS** | Muestra que pocos bit flips en parámetros clave degradan la precisión y explora arquitecturas más robustas usando búsqueda de arquitectura neuronal. |
| [46:12](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=2772s) | **Protección de pesos en memorias no volátiles** | Plantea que las RRAM guardan los pesos tras apagar el equipo, por lo que propone cifrar solo los pesos más importantes mediante perturbaciones sutiles. |
| [51:57](https://www.youtube.com/watch?v=bxZMJOu0Emo&t=3117s) | **Preguntas sobre claves, bit flips y configuración** | En el cierre se discuten dónde guardar la clave, la posible reconstrucción de pesos a partir de gradientes y cómo mitigar bit flips en FPGA y memorias SRAM. |
