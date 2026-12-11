# Logic 10 - Recap

**CS221 — Artificial Intelligence: Principles and Techniques (Otoño 2021)** · Clase 50 de 60 · 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=LYsOjtmLpPo)

## Resumen

Es el repaso final del módulo de lógica de CS221. Explica los tres ingredientes de la lógica (sintaxis, semántica y reglas de inferencia), con ejemplos de modus ponens y resolution, y compara la lógica proposicional con la de primer orden. Cierra con las limitaciones de la lógica frente al machine learning y con la idea de incorporar sus ideas en sistemas modernos.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md)

**Conceptos:** Sintaxis y semántica, Modelos (M(f)), Reglas de inferencia, Modus ponens, Resolution, Soundness y completeness, Derivación vs. entailment, Horn clauses, Lógica de primer orden, Propositionalization, Unification y substitution

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=LYsOjtmLpPo) | **Repaso: sintaxis, semántica y modelos** | Se define la sintaxis como manipulación de símbolos y la semántica como asignación de significado mediante el conjunto de modelos de cada fórmula. |
| [01:39](https://www.youtube.com/watch?v=LYsOjtmLpPo&t=99s) | **Reglas de inferencia sobre una base de conocimiento** | Se explica cómo aplicar reglas como modus ponens y resolution para derivar nuevas fórmulas a partir de una knowledge base. |
| [02:43](https://www.youtube.com/watch?v=LYsOjtmLpPo&t=163s) | **Soundness, completeness y derivación frente a entailment** | Se define soundness como derivar solo lo que es verdadero y completeness como derivar toda la verdad, y se muestra que con ambas la derivación equivale al entailment. |
| [04:17](https://www.youtube.com/watch?v=LYsOjtmLpPo&t=257s) | **Limitación de modus ponens en lógica proposicional** | Se señala que modus ponens es sound pero no complete en lógica proposicional general, por lo que hacen falta dos soluciones. |
| [05:49](https://www.youtube.com/watch?v=LYsOjtmLpPo&t=349s) | **Horn clauses y completeness con modus ponens** | Se restringe la lógica proposicional a Horn clauses, con a lo sumo un literal positivo, lo que vuelve a modus ponens sound y complete. |
| [07:22](https://www.youtube.com/watch?v=LYsOjtmLpPo&t=442s) | **Resolution: completa pero de tiempo exponencial** | Resolution logra soundness y completeness en lógica proposicional, pero su costo puede ser exponencial, a diferencia del modus ponens. |
| [07:55](https://www.youtube.com/watch?v=LYsOjtmLpPo&t=475s) | **Lógica de primer orden y propositionalization** | Se introducen variables y cuantificadores, y se compara model checking con propositionalization para reducir primer orden a proposicional. |
| [08:59](https://www.youtube.com/watch?v=LYsOjtmLpPo&t=539s) | **Modus ponens y resolution en primer orden** | Se muestra que modus ponens con Horn clauses y resolution siguen siendo sound y complete en primer orden, incorporando unification y substitution. |
| [10:03](https://www.youtube.com/watch?v=LYsOjtmLpPo&t=603s) | **Limitaciones de la lógica y su principal fortaleza** | Se repasan las limitaciones de la lógica (incertidumbre, fragilidad, dificultad para incorporar datos) y se destaca su representación compacta y manipulable de conocimiento. |
| [11:07](https://www.youtube.com/watch?v=LYsOjtmLpPo&t=667s) | **Ideas de lógica en sistemas modernos de ML** | Se propone pensar cómo llevar ideas de la lógica, no necesariamente la lógica exacta, a sistemas modernos de machine learning. |
