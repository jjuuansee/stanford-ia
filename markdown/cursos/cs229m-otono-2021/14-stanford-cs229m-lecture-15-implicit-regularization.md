# Stanford CS229M - Lecture 15: Implicit regularization effect of initialization

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 14 de 20 · 1 h 24 min · [Ver en YouTube](https://www.youtube.com/watch?v=l-CR_TLihdg)

## Resumen

La clase estudia el efecto de regularización implícita en un modelo lineal no lineal en los parámetros, donde beta se eleva al cuadrado entrada por entrada. Con GD desde una inicialización muy chica y datos sobreparametrizados y sparse, el optimizador recupera la solución real sin regularización explícita. El docente muestra la intuición, el teorema y parte de la demostración, tanto para el caso poblacional como para el empírico, y cierra con la discusión sobre weight decay en la práctica.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** regularización implícita, inicialización pequeña, parametrización β⊙β, sobreparametrización (n < d), vectores r-sparse, lasso y norma L1, solución de mínima norma L2, propiedad RIP, riesgo poblacional vs. empírico, punto de silla en el origen, gradient descent, early stopping, weight decay

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=l-CR_TLihdg) | **Repaso y presentación del modelo no lineal** | Se retoma la clase anterior sobre inicialización en cero y se introduce el modelo f(x)=⟨β⊙β, x⟩, lineal en x pero no en β. |
| [03:43](https://www.youtube.com/watch?v=l-CR_TLihdg&t=223s) | **Supuesto de sparsity y sobreparametrización** | Se define β* r-sparse con n menor que d, de modo que sin sparsity no sería posible aprender nada con pocos datos. |
| [05:58](https://www.youtube.com/watch?v=l-CR_TLihdg&t=358s) | **Datos sintéticos y alternativa clásica con lasso** | Se describe la generación de datos sin ruido y se muestra que L1 sobre θ equivale a L2 sobre β, lo que conecta con la regularización clásica. |
| [10:47](https://www.youtube.com/watch?v=l-CR_TLihdg&t=647s) | **Algoritmo de GD con inicialización chica y teorema** | Se plantea GD sin regularización desde α·1 y se enuncia el teorema de convergencia a β* bajo las condiciones de n, α y número de pasos. |
| [16:52](https://www.youtube.com/watch?v=l-CR_TLihdg&t=1012s) | **Interpretación del teorema y el rol de α** | Se discuten los múltiples mínimos globales por sobreparametrización, por qué el runtime depende de log(α), el early stopping como artefacto de la prueba y por qué no se puede inicializar en cero. |
| [21:54](https://www.youtube.com/watch?v=l-CR_TLihdg&t=1314s) | **Mínima norma L2 y comparación con regresión lineal** | Se muestra que β* es el argmin de la norma L2 entre los mínimos que ajustan los datos, en paralelo con el caso lineal de GD desde cero. |
| [25:36](https://www.youtube.com/watch?v=l-CR_TLihdg&t=1536s) | **Riesgo poblacional y propiedad RIP** | Se calcula el riesgo poblacional y se muestra que la concentración uniforme vale solo para vectores sparse, algo que se formaliza con la condición RIP. |
| [36:43](https://www.youtube.com/watch?v=l-CR_TLihdg&t=2203s) | **Intuición geométrica de trayectorias en vectores sparse** | Se argumenta que las trayectorias empírica y poblacional se mantienen dentro del conjunto de vectores sparse y evitan las soluciones que sobreajustan, con preguntas de la audiencia. |
| [47:35](https://www.youtube.com/watch?v=l-CR_TLihdg&t=2855s) | **Dinámica de GD poblacional coordenada a coordenada** | Se calcula el gradiente, se separa la actualización por coordenadas y se analizan los casos de coordenadas dentro y fuera del soporte de β*, con crecimiento exponencial y convergencia a 1. |
| [1:05:38](https://www.youtube.com/watch?v=l-CR_TLihdg&t=3938s) | **Caso empírico con R=1 y control del error** | Se bosqueja la prueba para datos finitos, donde la dificultad es controlar cómo crece la diferencia entre la trayectoria empírica y la poblacional. |
| [1:12:13](https://www.youtube.com/watch?v=l-CR_TLihdg&t=4333s) | **Descomposición r_t·e1 + ζ_t y sus recursiones** | Se representa β_t como r_t e1 más un error ζ_t pequeño, y se muestra que la recursión de r_t es igual a la poblacional y que ζ_t se acota usando la de β_t. |
| [1:20:42](https://www.youtube.com/watch?v=l-CR_TLihdg&t=4842s) | **Weight decay en la práctica y preguntas finales** | Se discute por qué weight decay en redes profundas no regulariza como en la teoría, por ejemplo al memorizar etiquetas aleatorias, y se cierra la clase. |
