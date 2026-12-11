# NLP Methods and Metrics, Part 1: Overview

**XCS224U — Natural Language Understanding (Primavera 2023)** · Clase 39 de 50 · 26 min · [Ver en YouTube](https://www.youtube.com/watch?v=ORg6bZ3d1Rc)

## Resumen

Christopher Potts presenta la primera sesión de la serie sobre métodos y métricas para proyectos de NLP, con foco en cómo evaluar con rigor en lugar de perseguir resultados de leaderboard. Recorre cómo cambiaron las prácticas metodológicas desde 2010, critica el uso de métricas genéricas como F1 y el sesgo de los leaderboards, y propone evaluaciones multidimensionales centradas en usuarios y tareas humanas.

**Temas:** [Datos y evaluación](../../temas/datos-y-evaluacion.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md) · [IA y sociedad, ética y economía](../../temas/ia-y-sociedad-etica-y-economia.md) · [Logística del curso](../../temas/logistica-del-curso.md)

**Conceptos:** Sesgo de publicación, Overfitting al dev set, Hyperparameter tuning, Regla de no seleccionar modelos con el test set, Ley de Strathern, Leaderboards, Métricas atadas al problema, F1, Dynascore, Métricas multidimensionales, Test de Turing, Crowdsourcing y performance humana

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=ORg6bZ3d1Rc) | **Objetivos de la serie sobre métodos y métricas** | Se presenta el propósito de la serie: acompañar a los estudiantes en datos, baselines, comparación de modelos y decisiones difíciles, con recursos como notebooks y lecturas. |
| [02:07](https://www.youtube.com/watch?v=ORg6bZ3d1Rc&t=127s) | **Criterios de evaluación de proyectos y sesgo de publicación** | Se explica que los proyectos no se evalúan por qué tan buenos son los resultados, sino por la adecuación de las métricas, la solidez de los métodos y la claridad sobre las limitaciones, y se critica el sesgo hacia resultados positivos. |
| [05:13](https://www.youtube.com/watch?v=ORg6bZ3d1Rc&t=313s) | **Cómo cambiaron los métodos desde 2010 hasta hoy** | Se compara el flujo experimental ideal de 2010 con la realidad de 2023, donde el costo de la validación cruzada o del tuning vuelve inviables los ideales, y se fijan dos reglas que no se negocian: nunca seleccionar modelos con el test set y dar a cada sistema su mejor oportunidad. |
| [09:21](https://www.youtube.com/watch?v=ORg6bZ3d1Rc&t=561s) | **Leaderboards: beneficios, problemas y la Ley de Strathern** | Se analiza cómo los leaderboards aportan una base objetiva para comparar, pero también confunden mejoras en benchmarks con progreso real y benchmarks con capacidades. |
| [11:25](https://www.youtube.com/watch?v=ORg6bZ3d1Rc&t=685s) | **Elegir métricas según el problema real** | A partir de escenarios como seguridad, búsqueda de ejemplares, priorización, restricciones de hardware, equidad entre grupos y predicciones bloqueadas, se muestra que F1 no es adecuada para la mayoría de ellos. |
| [14:34](https://www.youtube.com/watch?v=ORg6bZ3d1Rc&t=874s) | **Valores codificados en la investigación de ML** | Se presenta el estudio de Birhane et al. (2021) que muestra el predominio del rendimiento frente a valores como privacidad, equidad o beneficencia, y se propone elevar esos valores mediante leaderboards multidimensionales y Dynascore. |
| [18:15](https://www.youtube.com/watch?v=ORg6bZ3d1Rc&t=1095s) | **Test de Turing como criterio de evaluación** | Se discuten los casos de Eugene Goostman, Google Duplex y la dificultad de las personas para distinguir textos humanos de los generados por LLMs, para advertir que el Test de Turing no es un diagnóstico confiable. |
| [20:51](https://www.youtube.com/watch?v=ORg6bZ3d1Rc&t=1251s) | **Performance humana en crowdsourcing** | Se muestra con ejemplos de inferencia en lenguaje natural que los anotadores de crowdsourcing son forzados a elegir una etiqueta, por lo que la performance humana reportada es en realidad el promedio de trabajadores apurados haciendo una tarea de máquina. |
| [23:28](https://www.youtube.com/watch?v=ORg6bZ3d1Rc&t=1408s) | **Qué buscamos en las métricas: más allá del benchmark** | Se plantea que una evaluación útil debe considerar si el sistema se comporta de forma sistemática, si sabe cuándo no responder y si mejora la productividad y el bienestar de las personas. |
| [25:03](https://www.youtube.com/watch?v=ORg6bZ3d1Rc&t=1503s) | **De evaluación unidimensional a evaluación contextual y cierre** | Se contrasta la evaluación actual, unidimensional y opaca, con una evaluación futura de alta dimensionalidad, sensible al contexto y definida por usuarios y stakeholders, y se invita a los estudiantes a empujar esa dirección en sus proyectos. |
