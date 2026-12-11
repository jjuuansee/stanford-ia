# Stanford CS547 HCI Seminar | Autumn 2025 | HCI Systems in the Age of AI Code Generation

**Videos sueltos de IA** · Clase 24 de 98 · 54 min · [Ver en YouTube](https://www.youtube.com/watch?v=mGqQGFZ6ve4)

## Resumen

La charla de Stanford CS547 (Berkeley) plantea cómo hacer investigación en HCI de sistemas en la era de la generación de código con IA. Presenta dos líneas de trabajo: entornos de desarrollo aumentados (PALE, Ply) y aplicaciones alterables que generan código en tiempo de ejecución (Grommet, CARE). Cierra con una reflexión sobre si el playbook clásico de systems HCI sigue funcionando cuando todos dependen de los mismos modelos preentrenados.

**Temas:** [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Generación de código con LLMs, Entornos de desarrollo aumentados, Exploración del espacio de diseño, Program synthesis vs. predicción de tokens, Trigger-action programming, Programación de usuarios finales (end-user programming), Generación de comportamiento en runtime, Código desechable vs. durable, DSL de dominio restringido, Modelos preentrenados como capa base, Metodología de systems HCI

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=mGqQGFZ6ve4) | **Introducción y mapa de la charla** | El expositor presenta los dos ejes de la charla: entornos de desarrollo aumentados y aplicaciones con generación de código integrada. |
| [01:44](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=104s) | **Irrupción de la IA generativa en la comunidad HCI** | Se ubica el momento en que la IA generativa entró en HCI (CHI 2023) y cómo creció desde entonces la cantidad de papers con modelos preentrenados. |
| [02:45](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=165s) | **Metaanálisis de papers y herramientas de código comerciales** | Se revisan encuestas sobre aplicaciones de modelos preentrenados, donde la programación aparece como un área central, junto con productos como Copilot o Cursor y sus promesas de productividad. |
| [04:51](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=291s) | **Paralelismos con MOOCs y límites para no expertos** | Se compara la situación actual con la promesa de los MOOCs, que funcionaron bien para aprendices ya avanzados pero no para el resto, y se sugiere que las herramientas de código siguen el mismo patrón. |
| [05:53](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=353s) | **De wrappers de chat a integración con el IDE** | Se contrasta una interfaz tipo chat, desconectada del flujo de trabajo, con modelos que acceden al código base y modifican directamente el editor. |
| [06:55](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=415s) | **Generación de código como componente oculto** | Se introduce la idea de usar la generación de código dentro de aplicaciones interactivas, donde el usuario no programa, con el ejemplo de React Genie. |
| [08:59](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=539s) | **Program synthesis: antecedentes y AutomaTutor** | Se explica la diferencia entre buscar en el espacio de programas (synthesis) y predecir tokens, y se muestran Sketch y AutomaTutor como antecedentes de la misma idea. |
| [11:37](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=697s) | **PALE: programación como actividad de diseño** | Se presenta PALE, que traslada el proceso de diseño (reencuadre del problema y exploración de alternativas) al desarrollo de software antes de generar código. |
| [22:03](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=1323s) | **Evaluación de PALE y sobrecarga de información** | Con 11 participantes, PALE aceleró los ciclos de diseño, pero los usuarios se abrumaron con la cantidad de paneles y alternativas generadas, lo que dificultó mantener el foco. |
| [24:40](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=1480s) | **Trigger-action programming y el problema del código oculto** | Se plantea que los usuarios finales necesitan lógica más compleja que if-this-then-that, y que el dilema es cómo confiar en código que nunca ven. |
| [27:18](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=1638s) | **Ply: capas, visualizaciones y parámetros generados** | Ply descompone el código en capas con visualizaciones automáticas y controles de parámetros generados, que sirven para verificar que el comportamiento es el esperado. |
| [32:16](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=1936s) | **Límites de Ply: la descomposición sigue siendo difícil** | En la discusión se aclara que el público de end-user programming tiene conceptos sofisticados y que Ply da el sustrato, pero no ayuda a descomponer problemas, que es la parte más difícil. |
| [33:49](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=2029s) | **Aplicaciones alterables y Grommet en juegos** | Se pasa al segundo eje con Grommet, que genera comportamientos de juego en runtime con LLMs cuando el desarrollador no definió una interacción. |
| [38:33](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=2313s) | **Preocupaciones de 13 desarrolladores de juegos** | Las entrevistas muestran temor a perder el control creativo y a generar mala experiencia, pero también interés en usar la generación como herramienta de prototipado y recolección de datos en alfa. |
| [40:35](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=2435s) | **Código desechable vs. código durable** | Siguiendo a Armando Fox, se propone usar la generación de código para producir código desechable que ayude a descubrir qué código durable conviene escribir después. |
| [42:38](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=2558s) | **¿Sigue funcionando el playbook de systems HCI?** | Se revisa la metodología clásica de systems HCI y se cuestiona si es posible investigar con recursos limitados cuando todos usan los mismos modelos preentrenados. |
| [47:55](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=2875s) | **CARE: prescripciones de rehabilitación generadas** | Se describe CARE, donde fisioterapeutas escriben prescripciones en texto y el sistema genera programas de ejercicio para pacientes con ACV, usando una API restringida como DSL. |
| [51:01](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=3061s) | **Preguntas: investigación y educación con code generation** | Se discute si los investigadores usan estas herramientas en su propio trabajo y qué pasará con quienes aprendan a programar con la IA en el circuito. |
| [52:37](https://www.youtube.com/watch?v=mGqQGFZ6ve4&t=3157s) | **Patrones de interfaz y código generado repetido** | Se responde que los patrones de UI podrían recuperarse vía RAG, y se señala que la generación actual viola el principio DRY al regenerar funciones casi idénticas una y otra vez. |
