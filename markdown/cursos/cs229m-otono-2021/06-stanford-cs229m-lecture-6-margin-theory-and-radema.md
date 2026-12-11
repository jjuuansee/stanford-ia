# Stanford CS229M - Lecture 6: Margin theory and Rademacher complexity for linear models

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 6 de 20 · 1 h 22 min · [Ver en YouTube](https://www.youtube.com/watch?v=echF7IWE05c)

## Resumen

Clase de Stanford CS229M sobre cómo acotar la complejidad de Rademacher para modelos lineales. Se introduce el margen y el ramp loss como sustitutos continuos del error 0-1, se demuestra el lema de Talagrand y se derivan cotas de generalización con norma L2 y L1.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Complejidad de Rademacher, Clasificación binaria con signo de h(x), Margen y margen mínimo, Ramp loss, Pérdida 0-1, Lema de Talagrand (contracción Lipschitz), Clase finita de hipótesis, Cota con norma L2 y Cauchy-Schwarz, Cota con norma L1 y norma infinito, Convergencia uniforme sobre el margen, Dependencia de escala en las cotas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=echF7IWE05c) | **Objetivo: Rademacher para modelos lineales** | Se presenta el plan de la clase, que es acotar la complejidad de Rademacher para modelos lineales y repasar que el error de generalización se acota por ella. |
| [01:39](https://www.youtube.com/watch?v=echF7IWE05c&t=99s) | **Setup de clasificación binaria** | Se define el problema con etiquetas en {-1, 1}, un clasificador h que devuelve un real (logit) y la pérdida 0-1 como indicador de error de signo. |
| [03:19](https://www.youtube.com/watch?v=echF7IWE05c&t=199s) | **Clase finita de hipótesis y sus limitaciones** | Se enuncia brevemente que Rademacher recupera la cota para clases finitas, y se explica que la discretización de modelos continuos deja una dependencia p/n poco atractiva. |
| [07:02](https://www.youtube.com/watch?v=echF7IWE05c&t=422s) | **El problema del signo y la idea de margen** | Se explica que la pérdida 0-1 depende del signo y no de la escala de h, así que hace falta una herramienta para tratar la confianza de la predicción. |
| [11:13](https://www.youtube.com/watch?v=echF7IWE05c&t=673s) | **Margen y supuesto de error de entrenamiento cero** | Se asume error de entrenamiento cero, se define el margen de un ejemplo como y·h(x) y el margen mínimo del conjunto, y se aclara que no es la distancia normalizada. |
| [16:08](https://www.youtube.com/watch?v=echF7IWE05c&t=968s) | **Ramp loss como extensión continua del 0-1** | Se define el ramp loss con parámetro gamma, que es lineal entre 0 y gamma, y se muestra que domina puntualmente a la pérdida 0-1, así que acota el error de test. |
| [23:02](https://www.youtube.com/watch?v=echF7IWE05c&t=1382s) | **Cota de generalización para el ramp loss** | Se plantea que la diferencia entre riesgo poblacional y empírico del ramp loss se acota con 2 veces la Rademacher empírica más un término de confianza. |
| [26:14](https://www.youtube.com/watch?v=echF7IWE05c&t=1574s) | **Lema de Talagrand (contracción Lipschitz)** | Se enuncia el lema que dice que componer una clase con una función kappa-Lipschitz multiplica la Rademacher por kappa, y se comenta que su prueba no es simple. |
| [31:07](https://www.youtube.com/watch?v=echF7IWE05c&t=1867s) | **Aplicación del lema: Rs(F) ≤ Rs(H)/γ** | Se aplica Talagrand al ramp loss, cuya constante de Lipschitz es 1/gamma, y se elimina el y usando que la Rademacher es simétrica, quedando solo Rs(H). |
| [35:35](https://www.youtube.com/watch?v=echF7IWE05c&t=2135s) | **Cota sobre error binario con margen empírico** | Con error de entrenamiento cero el ramp loss empírico es 0, y se obtiene que el error 0-1 se acota por O(Rs(H)/gamma) más el término de confianza. |
| [38:56](https://www.youtube.com/watch?v=echF7IWE05c&t=2336s) | **Caveat: el margen depende de los datos** | Se discute que gamma se elige según los datos, lo que rompe la teoría de Rademacher porque la clase de funciones no puede depender de los datos. |
| [41:35](https://www.youtube.com/watch?v=echF7IWE05c&t=2495s) | **Convergencia uniforme sobre gamma por buckets** | Se propone arreglar el caveat con una unión sobre una discretización de gamma en buckets dyadicos, perdiendo como mucho un factor 2 y un término logarítmico. |
| [43:42](https://www.youtube.com/watch?v=echF7IWE05c&t=2622s) | **Teorema completo y preguntas sobre gamma máximo** | Se presenta el enunciado formal con probabilidad 1-delta para todo gamma y se responden preguntas sobre gamma máximo y gammas muy chicos. |
| [48:41](https://www.youtube.com/watch?v=echF7IWE05c&t=2921s) | **Interpretación del bound: margen, norma y escala** | Se interpreta que la cota mejora con márgenes grandes y normas chicas, y que es invariante a reescalar h, ya que Rs(H) y gamma escalan igual. |
| [52:53](https://www.youtube.com/watch?v=echF7IWE05c&t=3173s) | **Teorema para lineales con norma L2** | Se enuncia la cota para h(x) = w^T x con \|\|w\|\|_2 ≤ B y \|\|x\|\|_2 ≤ C, que da Rs ≤ B·C/sqrt(n), con dependencia 1/sqrt(n). |
| [55:00](https://www.youtube.com/watch?v=echF7IWE05c&t=3300s) | **Demostración de la cota L2 con Cauchy-Schwarz** | Se resuelve el sup sobre w usando Cauchy-Schwarz, se eleva al cuadrado la norma de la suma de sigma_i x_i y se usa que los términos cruzados se anulan en esperanza. |
| [1:04:08](https://www.youtube.com/watch?v=echF7IWE05c&t=3848s) | **Cauchy-Schwarz frente a desigualdad triangular** | Una pregunta del público motiva comparar ambas: con triangular se pierde la cancelación de los signos y la cota deja de decaer con n. |
| [1:07:20](https://www.youtube.com/watch?v=echF7IWE05c&t=4040s) | **Teorema para lineales con norma L1** | Se enuncia la cota para \|\|w\|\|_1 ≤ B y \|\|x\|\|_inf ≤ C en dimensión d, con Rs ≤ B·C·sqrt(2 log d / n), donde la dimensión aparece por primera vez. |
| [1:10:02](https://www.youtube.com/watch?v=echF7IWE05c&t=4202s) | **Demostración L1: dualidad con norma infinito** | Se usa que el sup de w^T v sobre la bola L1 es la norma infinito de v, y que el sup se alcanza en los vértices de la bola, es decir ±e_i. |
| [1:17:54](https://www.youtube.com/watch?v=echF7IWE05c&t=4674s) | **Vértices del simplex y clase finita reducida** | Se reduce la clase lineal a la clase finita H-bar formada por ±e_i, y se verifica que la norma del vector de salidas está acotada por C·sqrt(n). |
| [1:19:30](https://www.youtube.com/watch?v=echF7IWE05c&t=4770s) | **Cota final L1 por log de la dimensión** | Se aplica la cota de clase finita con log(2d) para obtener Rs(H) ≤ B·C·sqrt(2 log d / n), y se cierra la demostración. |
| [1:22:16](https://www.youtube.com/watch?v=echF7IWE05c&t=4936s) | **Cierre y próxima clase** | Se anticipa que la próxima clase comparará las dos cotas según el tipo de pesos y datos, y se despide el profesor hasta el lunes siguiente. |
