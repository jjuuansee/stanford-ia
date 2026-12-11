# Stanford CS153 Frontier Systems | Teaching AI to Touch Atoms

**Artificial Intelligence** · Clase 3 de 58 · 42 min · [Ver en YouTube](https://www.youtube.com/watch?v=8cAQdELWYuo)

## Resumen

Charla de Liam Fedus y Ekin Dogus Cubuk, cofundadores de Periodic Labs, sobre cómo construyen un laboratorio que combina modelos de IA con experimentos automatizados para descubrir materiales nuevos, con foco en superconductores y semiconductores. Explican el ciclo completo de predicción, síntesis y verificación, por qué la ciencia exige aprendizaje activo y muestreo eficiente, y cómo ven el futuro de la investigación frente a los LLM.

**Temas:** [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Aprendizaje por refuerzo y control](../../temas/aprendizaje-por-refuerzo-y-control.md) · [LLMs: preentrenamiento y escalado](../../temas/llms-preentrenamiento-y-escalado.md)

**Conceptos:** Periodic Labs, laboratorio autónomo, superconductividad, semiconductores, active learning, optimización bayesiana, density functional theory (DFT), force fields, sample efficiency, model-based reinforcement learning, caracterización por difracción de rayos X, aprendizaje de world models

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=8cAQdELWYuo) | **Presentación de Periodic Labs y sus fundadores** | El moderador presenta a los invitados, su trayectoria en OpenAI y DeepMind y la creación de Periodic Labs hace casi un año. |
| [01:13](https://www.youtube.com/watch?v=8cAQdELWYuo&t=73s) | **Lecciones sobre laboratorios pequeños semiautónomos** | Explican que el plan de construir primero el software y luego el laboratorio físico cambió por labs pequeños que cierran el ciclo de feedback más rápido. |
| [03:14](https://www.youtube.com/watch?v=8cAQdELWYuo&t=194s) | **Pipeline del laboratorio: predicción, síntesis y verificación** | Describen la instalación en Menlo Park, donde la IA propone materiales, robots los sintetizan, máquinas los verifican y el resultado vuelve al entrenamiento. |
| [05:48](https://www.youtube.com/watch?v=8cAQdELWYuo&t=348s) | **Por qué usar semiconductores como eval** | Se discute el consejo de empezar con un eval específico y por qué los semiconductores son un buen dominio, dada la incertidumbre propia de la ciencia frente a tareas verificables. |
| [08:23](https://www.youtube.com/watch?v=8cAQdELWYuo&t=503s) | **Física de superconductividad, escalas de energía y analogía** | Explican que la superconductividad depende de interacciones entre átomos y electrones, que la mecánica cuántica es el nivel relevante y usan la analogía de un caño para introducir el concepto. |
| [11:29](https://www.youtube.com/watch?v=8cAQdELWYuo&t=689s) | **Pérdidas de energía por resistencia y superconductores** | Se explica que la resistencia convierte energía en calor en chips y data centers y que ciertos materiales, descubiertos en 1910, no tienen resistencia. |
| [14:03](https://www.youtube.com/watch?v=8cAQdELWYuo&t=843s) | **Nombre Anes y comparación con OpenAI** | Explican que el agente se llama Anes en homenaje a Kamerlingh Onnes y comparan su enfoque en comprensión del mundo físico con el trabajo previo en modelos de lenguaje. |
| [16:37](https://www.youtube.com/watch?v=8cAQdELWYuo&t=997s) | **Combinar modelos: active learning frente a Bayesian optimization** | Argumentan que la optimización bayesiana es poco útil por problemas de generalización de la incertidumbre, mientras que el active learning es clave en ciencia para expandir lo que el modelo conoce. |
| [19:11](https://www.youtube.com/watch?v=8cAQdELWYuo&t=1151s) | **Anomalías experimentales, agentes y definición de descubrimiento** | Muestran cómo las anomalías en experimentos alimentan el sistema y distinguen un AI scientist de un agente basado en LLM que orquesta herramientas, además de definir qué cuenta como nuevo material. |
| [21:46](https://www.youtube.com/watch?v=8cAQdELWYuo&t=1306s) | **Motivación del equipo y tesis de la empresa** | Cuentan cómo surgió la idea de Periodic a partir de un paper con modelos de frontera que rindieron mal en física de la materia condensada y por qué consideran los materiales un cuello de botella. |
| [25:52](https://www.youtube.com/watch?v=8cAQdELWYuo&t=1552s) | **Ansiedad estudiantil frente a la AGI en física** | Responden a una pregunta sobre si los estudiantes deberían preocuparse, señalando que los LLM revolucionan solo algunas áreas y que hay mucho por hacer en ciencia. |
| [27:23](https://www.youtube.com/watch?v=8cAQdELWYuo&t=1643s) | **DFT, force fields y catálisis** | Discuten las limitaciones de DFT para estados excitados, el avance de los force fields con machine learning y por qué la catálisis sigue siendo difícil de modelar. |
| [28:55](https://www.youtube.com/watch?v=8cAQdELWYuo&t=1735s) | **Ciencia sin fin, datasets y sample efficiency en RL** | Comparan la ciencia con datasets como ImageNet, sostienen que la ciencia no tiene techo y explican la importancia de la eficiencia de muestra y el model-based RL frente a rollouts masivos. |
| [31:29](https://www.youtube.com/watch?v=8cAQdELWYuo&t=1889s) | **Síntesis intencional y problemas abiertos para academia** | Señalan que sintetizar materiales nuevos sigue siendo prueba y error, y proponen problemas abiertos como el análisis de datos ruidosos y la generación de hipótesis. |
| [34:37](https://www.youtube.com/watch?v=8cAQdELWYuo&t=2077s) | **Análisis automático de caracterización y datos ruidosos** | Describen cómo un LLM con herramientas puede interpretar mediciones de instrumentos y el valor de revisar consistencia entre evidencias, además de cómo el conocimiento queda en los pesos sin surgir siempre. |
| [36:43](https://www.youtube.com/watch?v=8cAQdELWYuo&t=2203s) | **Motivación, barreras físicas y elección de dominio** | Explican cómo sostienen la motivación con progreso medible en subcomponentes y discuten que las barreras para el trabajo físico bajarán con mejores robots, eligiendo dominios de menor capital. |
| [40:52](https://www.youtube.com/watch?v=8cAQdELWYuo&t=2452s) | **Finanzas, verificabilidad y contexto no registrable** | Mencionan la predicción de precios de activos como dominio verificable pero descartado por latencia, y plantean que en el mundo real no se puede registrar todo el contexto de un experimento. |
