# Advancing Science and Medicine with Collaborative AI Agents

**CS25 — Transformers United** · Clase 47 de 50 · 1 h 06 min · [Ver en YouTube](https://www.youtube.com/watch?v=jFdH7n6BAl0)

## Resumen

Vivek presenta co-scientist, un sistema multiagente basado en Gemini que genera y rankea hipótesis científicas mediante debates internos y un bucle de mejora continua. Muestra validaciones en laboratorio en resistencia antimicrobiana, reposicionamiento de fármacos, fibrosis hepática, senescencia y Alzheimer, y discute límites, evaluación y seguridad.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Prompting, razonamiento y agentes](../../temas/prompting-razonamiento-y-agentes.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md)

**Conceptos:** co-scientist, sistema multiagente, Med-PaLM, pensamiento sistema 1 vs sistema 2, self-play, debates científicos, ranking por Elo, biblioteca de estrategias, epistemic humility, AlphaFold en el bucle, reposicionamiento de fármacos, validación en laboratorio

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=jFdH7n6BAl0) | **Presentación del speaker y objetivo del trabajo** | Vivek presenta su trayectoria en Med-PaLM y AMIE y plantea la meta de construir sistemas agénticos que sean colaboradores de científicos y médicos. |
| [02:12](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=132s) | **Origen de co-scientist: de Med-PaLM a hipótesis** | Cuenta cómo la sugerencia de Gary Peltz de usar LLMs para generar hipótesis dio lugar al proyecto, con una primera validación en laboratorio. |
| [05:19](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=319s) | **Limitaciones de los LLMs y pensamiento tipo sistema 2** | Explica que los LLMs actuales razonan de forma rápida e intuitiva, mientras que la ciencia requiere un pensamiento lento, deliberado y riguroso. |
| [08:57](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=537s) | **Progreso científico medido por complejidad y tiempo** | Presenta un gráfico que ubica tareas científicas según complejidad y tiempo humano, y critica a AlphaFold por su falta de generalidad. |
| [13:15](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=795s) | **Generalidad, lenguaje natural y el espacio vacío** | Usa la anécdota de Kasparov y Deep Blue para defender la generalidad y el lenguaje natural como interfaz clave, y señala que hay poca evidencia de tareas científicas complejas. |
| [17:28](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=1048s) | **Self-play y debates científicos inspirados en AlphaGo** | Traslada la idea de self-play con refuerzo de AlphaGo a un entorno donde agentes debaten hipótesis y se mejoran con señales de recompensa. |
| [22:13](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=1333s) | **Arquitectura multiagente: entradas, bucle y cuatro funciones** | Describe la interfaz de research goal y reporte, y el bucle asíncrono de generación, revisión, ranking y evolución de hipótesis. |
| [26:50](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=1610s) | **Biblioteca de estrategias, ranking por Elo y humildad epistémica** | Explica cómo se seleccionan estrategias de agentes, cómo los debates producen rankings Elo y por qué el sistema debe comunicar su incertidumbre. |
| [34:08](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=2048s) | **Preguntas sobre evaluación y escalado con cómputo** | Responde sobre cómo evaluar hipótesis y cuándo el cómputo adicional sigue mejorando resultados, según el tipo de problema. |
| [37:16](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=2236s) | **Preguntas sobre el humano en el bucle y la ciencia** | Discute si el sistema puede producir avances reales y no solo muchas tesis, y cómo mantener al experto informado y decidiendo. |
| [39:56](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=2396s) | **Validación en resistencia antimicrobiana con Imperial** | Relata cómo el sistema recapituló un descubrimiento inédito sobre transferencia horizontal de genes en bacterias, antes de publicarse. |
| [43:40](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=2620s) | **Reposicionamiento de fármacos y fibrosis hepática** | Muestra curvas IC50 de fármacos sugeridos para AML y resultados antifibróticos en organoides hepáticos, incluyendo vorinostat. |
| [48:49](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=2929s) | **Inmunidad vegetal, Oct4 y senescencia celular** | Presenta un análisis de estructuras AlphaFold que revela inmunoproteínas vegetales inéditas, el diseño de Oct4 más seguros y candidatos contra la senescencia. |
| [53:31](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=3211s) | **Alzheimer e inhibidores de ACE frente a otros modelos** | Muestra cómo el sistema recapituló una cascada de nueve pasos y predijo un eslabón faltante, algo que Claude y GPT-5 no lograron completar. |
| [56:42](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=3402s) | **Relación entre neurodegeneración y cáncer** | Relata una consulta propia que llevó a los genes DHX9 y SRRM4 en cáncer de pulmón de células pequeñas, con validación posterior por CRISPR. |
| [59:18](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=3558s) | **Knowledge cutoff, leakage y predicción de ensayos** | Discute la dificultad de aislar corpus sin filtración de información y propone predecir resultados de ensayos clínicos. |
| [1:01:25](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=3685s) | **Peer review, papers y la inundación de publicaciones** | Reflexiona sobre el uso de IA en papers y peer review, y propone protocolos y bases de conocimiento para que agentes compartan descubrimientos. |
| [1:02:29](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=3749s) | **Lectura de reportes de 100 páginas y revisión humana** | Explica cómo el sistema prioriza hipótesis en sus reportes y cómo el humano puede reformular el problema cuando la IA no encuentra caminos viables. |
| [1:04:34](https://www.youtube.com/watch?v=jFdH7n6BAl0&t=3874s) | **Seguridad multicapa: chequeo de metas e ideas** | Describe las capas de seguridad: revisión del prompt, monitoreo de ideas con un umbral del 10 por ciento de ideas inseguras y salvaguardas del modelo base. |
