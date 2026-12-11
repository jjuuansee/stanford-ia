# Lecture 15: Hierarchical RL and IL

**CS224R — Deep Reinforcement Learning** · Clase 15 de 19 · 1 h 09 min · [Ver en YouTube](https://www.youtube.com/watch?v=iKWYLSVAtfM)

## Resumen

Clase sobre aprendizaje por refuerzo e imitación jerárquicos para tareas de largo horizonte. Se explica por qué la jerarquía ayuda, las decisiones de diseño clave (representación de goals, supervisión de cada nivel, cuándo pasar al siguiente goal) y se muestran ejemplos reales en robótica con subgoals en lenguaje e imágenes, además de hierarchical RL y descubrimiento de skills.

**Temas:** [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md)

**Conceptos:** tareas de largo horizonte, política de alto y bajo nivel, subgoals, goal-conditioned policy, representación de goals, supervisión intermedia, cuándo re-consultar el goal, DAgger jerárquico, chain of thought, goals en imágenes con difusión, hindsight relabeling, descubrimiento de skills

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=iKWYLSVAtfM) | **Repaso y objetivo de la clase** | Se repasa multi-task y meta-RL y se presenta el plan de la clase sobre jerarquía para tareas de largo horizonte. |
| [02:00](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=120s) | **Tareas de largo horizonte y por qué son difíciles** | Se describen ejemplos de tareas largas y las dificultades: distribución de estados amplia, errores acumulados y quedar atascado. |
| [04:15](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=255s) | **Idea de jerarquía: políticas de alto y bajo nivel** | Una política de alto nivel propone goals que una política de bajo nivel condicionada en goals ejecuta, ilustrado con el ejemplo del cheesecake. |
| [10:00](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=600s) | **Cómo se ejecuta la política jerárquica** | Se detalla el loop de rollout: planear un goal, muestrear acciones del bajo nivel y volver a planear. |
| [12:35](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=755s) | **Beneficios de la jerarquía** | Supervisión intermedia, compartir conocimiento entre subtareas, exploración estructurada y ahorro de cómputo, con preguntas del público. |
| [16:30](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=990s) | **Alternativa: chain of thought como política plana** | Predecir primero el goal y después la acción en una sola política conserva varios beneficios pero no el ahorro de cómputo. |
| [19:30](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=1170s) | **Ejercicio: representar goals intermedios** | Se discuten representaciones de goals según el dominio (GPS, lenguaje, imágenes) y criterios de expresividad, estructura y nivel de abstracción. |
| [25:45](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=1545s) | **Supervisión de cada nivel y ejemplo de la pasta** | Se analiza cómo entrenar cada nivel, el riesgo de desajuste entre skills y la necesidad de overlap de estados y adaptación conjunta. |
| [37:15](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=2235s) | **LLMs como política de alto nivel** | Los LLMs razonan bien sobre pasos de alto nivel pero necesitan adaptarse a las capacidades del bajo nivel. |
| [38:45](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=2325s) | **Cuándo pasar al siguiente goal** | Se comparan re-consultar al completar el goal contra hacerlo cada n pasos fijos, y por qué lo segundo es lo más usado. |
| [45:10](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=2710s) | **Sistemas jerárquicos recientes** | Ejemplos actuales en robótica y en LLMs que usan modelos de alto y bajo nivel. |
| [46:20](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=2780s) | **Imitación jerárquica con subgoals en lenguaje** | Datos segmentados con etiquetas de lenguaje, entrenamiento por imitación de ambos niveles y DAgger con correcciones en lenguaje. |
| [54:10](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=3250s) | **Resultados y tareas largas con robots** | Comparación contra políticas planas y demostraciones como poner objetos en una bolsa o limpiar un cuarto. |
| [55:50](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=3350s) | **Subgoals en imágenes con modelos generativos** | El alto nivel genera imágenes de goal con difusión, el bajo nivel es condicionado en imágenes, y se aprovecha video sin etiquetas. |
| [59:25](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=3565s) | **Chain of thought en robótica y preguntas** | Variantes con razonamiento intermedio, la limitación de usar solo imitación y preguntas sobre generación de imágenes, sketches y lenguaje impreciso. |
| [1:05:10](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=3910s) | **Hierarchical RL con goals de estado y lenguaje** | Ejemplos de RL jerárquico con el ant agent, hindsight relabeling y goals en lenguaje. |
| [1:08:25](https://www.youtube.com/watch?v=iKWYLSVAtfM&t=4105s) | **Descubrimiento de skills sin supervisión** | Línea de investigación sobre descubrir skills útiles sin supervisión, aún difícil de escalar, y adelanto de la próxima clase. |
