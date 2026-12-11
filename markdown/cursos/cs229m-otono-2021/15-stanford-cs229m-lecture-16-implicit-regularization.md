# Stanford CS229M - Lecture 16: Implicit regularization in classification problems

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 15 de 20 · 1 h 29 min · [Ver en YouTube](https://www.youtube.com/watch?v=mham4hHpo7A)

## Resumen

La clase continúa con la regularización implícita de la inicialización: muestra con gradient flow y un modelo cuadráticamente parametrizado cómo la escala de la inicialización determina la solución que encuentra el optimizador, pasando de minimizar la norma L1 a minimizar la norma L2 y conectando con el régimen NTK. Después pasa a clasificación con datos separables, donde el descenso por gradiente converge a la solución de margen máximo, y explica la intuición con la pérdida logística y la aproximación log-sum-exp.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Optimización y entrenamiento](../../temas/optimizacion-y-entrenamiento.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Regularización implícita, Gradient flow (learning rate infinitesimal), Modelo cuadráticamente parametrizado, Escala de inicialización alpha, Interpolación entre norma L1 y L2, Régimen NTK, Condiciones KKT, Invariantes del optimizador, Datos linealmente separables, Solución de margen máximo, Pérdida logística y exponencial, Log-sum-exp como aproximación del máximo

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=mham4hHpo7A&t=5s) | **Plan de la clase y contexto previo** | Se presenta el temario: seguir con la regularización implícita de la inicialización y luego pasar a clasificación con margen máximo. |
| [02:14](https://www.youtube.com/watch?v=mham4hHpo7A&t=134s) | **Gradient flow como límite de learning rate infinitesimal** | Se define gradient flow como gradient descent con paso infinitesimal, que elimina los efectos de segundo orden y simplifica el análisis. |
| [06:01](https://www.youtube.com/watch?v=mham4hHpo7A&t=361s) | **Modelo cuadráticamente parametrizado y su inicialización** | Se introduce un modelo lineal con parámetros w+ y w- elevados al cuadrado, que puede representar cualquier combinación lineal y arranca con función cero. |
| [09:53](https://www.youtube.com/watch?v=mham4hHpo7A&t=593s) | **Teorema de la solución de mínima complejidad** | Se enuncia que gradient flow converge a la solución factible de mínima complejidad Q_alpha, donde Q_alpha depende de la escala alpha de la inicialización. |
| [21:25](https://www.youtube.com/watch?v=mham4hHpo7A&t=1285s) | **Interpolación entre regularización L1 y L2** | Se analiza que con alpha chico se obtiene mínima norma L1 y con alpha grande mínima norma L2, con una transición intermedia que depende de la escala de inicialización. |
| [24:45](https://www.youtube.com/watch?v=mham4hHpo7A&t=1485s) | **Por qué alpha grande lleva al régimen NTK** | Se muestra que sigma y beta crecen linealmente con alpha, así que su cociente tiende a cero y el problema cae en el régimen NTK, con solución de mínima norma L2 y preguntas sobre learning rate y kernels. |
| [33:47](https://www.youtube.com/watch?v=mham4hHpo7A&t=2027s) | **Estrategia de la demostración: invariantes y KKT** | Se explica que la prueba usa un invariante del optimizador, similar al caso de regresión lineal, para caracterizar la solución y verificar las condiciones de optimalidad. |
| [37:04](https://www.youtube.com/watch?v=mham4hHpo7A&t=2224s) | **Notación matricial y derivada del modelo** | Se construye la matriz de datos extendida con x y -x y se calcula el gradiente del loss cuadrático aplicando regla de la cadena, con una corrección del factor 1/2. |
| [42:29](https://www.youtube.com/watch?v=mham4hHpo7A&t=2549s) | **Solución implícita de la EDO con exponenciales** | Se obtiene una expresión para w(t) integrando la ecuación diferencial mediante el truco del logaritmo, sin resolverla en forma cerrada. |
| [47:13](https://www.youtube.com/watch?v=mham4hHpo7A&t=2833s) | **Expresión de theta(alpha) con función sinh** | Se traduce la expresión de w a theta = w+^2 - w-^2, que queda como 2 alpha^2 sinh de una integral, y se derivan las ecuaciones que caracterizan la solución. |
| [53:18](https://www.youtube.com/watch?v=mham4hHpo7A&t=3198s) | **Condiciones KKT para optimización con restricciones** | Se repasan las condiciones KKT como ausencia de mejora de primer orden bajo restricciones lineales, explicado con perturbaciones ortogonales al espacio de x (hay un corte de audio). |
| [1:01:47](https://www.youtube.com/watch?v=mham4hHpo7A&t=3707s) | **Verificación de KKT y optimalidad por convexidad** | Se muestra que theta(alpha) cumple las condiciones KKT con el gradiente de Q en el span de x, y como el problema es convexo, eso implica el óptimo global. |
| [1:05:34](https://www.youtube.com/watch?v=mham4hHpo7A&t=3934s) | **Reflexión sobre la prueba y preguntas** | Se comenta que la prueba es elegante pero algo mágica, porque las formas encajan y el problema por coordenadas se puede tratar de forma independiente. |
| [1:07:12](https://www.youtube.com/watch?v=mham4hHpo7A&t=4032s) | **Clasificación con datos separables y max margin** | Se plantea el problema de clasificación binaria separable, donde gradient descent sin regularización converge a la dirección de margen máximo, sin depender de la inicialización. |
| [1:10:27](https://www.youtube.com/watch?v=mham4hHpo7A&t=4227s) | **Múltiples minimizadores globales con pérdida logística** | Se explica que hay infinitos separadores y que escalar cualquiera de ellos lleva la pérdida logística a cero, así que hay que determinar en qué dirección converge el algoritmo. |
| [1:15:34](https://www.youtube.com/watch?v=mham4hHpo7A&t=4534s) | **Margen normalizado y definición de max margin** | Se definen el margen y el margen normalizado por la norma de w, y la solución de margen máximo como el maximizador de ese margen sobre vectores unitarios. |
| [1:18:30](https://www.youtube.com/watch?v=mham4hHpo7A&t=4710s) | **Intuición: pérdida a cero y norma que tiende a infinito** | Se argumenta que la pérdida tiende a cero, que la logística se comporta como exponencial para valores grandes y que la norma de w debe crecer sin cota. |
| [1:22:28](https://www.youtube.com/watch?v=mham4hHpo7A&t=4948s) | **Aproximación log-sum-exp y conexión con max margin** | Se aproxima la pérdida por log-sum-exp, que para normas grandes se comporta como el máximo, y así minimizar la pérdida equivale a maximizar el margen mínimo. |
| [1:29:24](https://www.youtube.com/watch?v=mham4hHpo7A&t=5364s) | **Cierre y adelanto de la próxima clase** | Se anuncia que en la próxima clase se hará formal la demostración del resultado de margen máximo con un argumento más limpio. |
