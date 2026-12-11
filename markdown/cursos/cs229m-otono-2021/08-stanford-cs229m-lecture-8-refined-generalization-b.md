# Stanford CS229M - Lecture 8: Refined generalization bounds for neural nets, Kernel methods

**CS229M — Machine Learning Theory (Otoño 2021)** · Clase 8 de 20 · 1 h 27 min · [Ver en YouTube](https://www.youtube.com/watch?v=gwKfeDRCvSg)

## Resumen

La clase recupera el bound de generalización con raíz de n para redes de dos capas con ReLU y presenta una cota refinada que elimina ese factor, usando una medida de complejidad invariante a reescalados. Después conecta el resultado con max-margin, regularización L2, L1-SVM y kernels, y cierra con las herramientas de Rademacher (lema de Massart, clases finitas y Dudley chaining) necesarias para redes profundas.

**Temas:** [Teoría del aprendizaje](../../temas/teoria-del-aprendizaje.md) · [Redes neuronales y backpropagation](../../temas/redes-neuronales-y-backpropagation.md) · [Regresión y clasificación](../../temas/regresion-y-clasificacion.md)

**Conceptos:** Complejidad de Rademacher, Generalization bound con raíz de n, Medida de complejidad C(θ), Invariancia de escala en ReLU, Path-norm, Margen máximo (max-margin), Regularización L2 y cross-entropy, L1-SVM, Feature map universal y kernel trick, Lema de Talagrand, Lema de Massart, Dudley chaining

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=gwKfeDRCvSg) | **Repaso del setup y del bound con raíz de n** | Se recuerda la red de dos capas con ReLU, el bound previo de Rademacher con √n y la idea de la invariancia de escala entre capas. |
| [04:29](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=269s) | **Enunciado del teorema y por qué mejora el bound anterior** | Se define C(θ) como suma de \|w_j\|·‖u_j‖, se enuncia la cota sin √n bajo ‖x_i‖ ≤ C y se compara con el bound previo usando Cauchy-Schwarz. |
| [08:48](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=528s) | **Invariancia de escala y supuesto sobre los datos** | Se muestra que C(θ) no cambia al reescalar cada par de neuronas y se discute si el supuesto de norma acotada por punto es una limitación real. |
| [13:07](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=787s) | **Cota que mejora al aumentar el número de neuronas** | Se argumenta que la clase H_m está anidada en m, por lo que la cota puede volverse más fuerte cuando m tiende a infinito. |
| [15:14](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=914s) | **Path-norm y comentarios previos a la prueba** | Se relaciona C(θ) con la path-norm, que suma las normas de todos los caminos de entrada a salida, y se anticipa la idea de la demostración. |
| [17:22](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=1042s) | **Demostración: reescalado de U y lema de Talagrand** | Se reescalan los pesos para llevar la norma de w a la de U, se acota con desigualdad de Hölder y se quita la función de activación con el lema de Talagrand. |
| [27:17](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=1637s) | **Programas de max-margin y cota en función del margen** | Se plantean dos programas equivalentes de maximización de margen con restricción de complejidad y se escribe la cota de generalización en términos del margen. |
| [33:57](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=2037s) | **Por qué la cota no crece con más neuronas** | Se argumenta que el margen óptimo γ*_m es no decreciente en m, así que la cota puede mejorar con más neuronas, aunque sigue siendo solo una cota superior. |
| [40:20](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=2420s) | **Lema 1: minimizar L2 equivale a minimizar C(θ)** | Se prueba que minimizar la norma L2 con margen mayor a 1 y minimizar C(θ) dan el mismo óptimo, rebalanceando los pesos sin cambiar la función. |
| [51:42](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=3102s) | **Lema 2: cross-entropy con regularización débil** | Se enuncia, sin demostrar, que la regularización L2 con cross-entropy y λ chico converge a la solución de max-margin, y se discute por qué en la práctica λ no es tan chico. |
| [58:55](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=3535s) | **Neuronas como L1-SVM sobre un feature map universal** | Con infinitas neuronas y pesos normalizados, la red equivale a un L1-SVM con un feature map fijo que contiene todos los vectores unitarios. |
| [1:07:00](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=4020s) | **Norma L1, kernel trick y preguntas de implementabilidad** | Se explica que la norma L1 hace que no aplique el kernel trick, por lo que la red hace algo que el kernel estándar no puede, aunque no se sabe si la optimización converge en la práctica. |
| [1:12:23](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=4343s) | **Transición: herramientas para acotar redes profundas** | Se anuncia que la próxima parte necesita herramientas nuevas de Rademacher y que parte de ellas se verá en la siguiente clase. |
| [1:13:58](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=4438s) | **Rademacher sobre outputs Q y lema de Massart** | Se reescribe la complejidad de Rademacher en función del conjunto Q de salidas sobre los datos fijos y se enuncia el lema de Massart, que es parte de la tarea. |
| [1:21:32](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=4892s) | **Clase finita: cota con log|Q| y función generadora de momentos** | Se deriva la cota de Rademacher para conjuntos finitos con término √(2 log\|Q\|/n) y se sugiere usar la función generadora de momentos como pista. |
| [1:24:50](https://www.youtube.com/watch?v=gwKfeDRCvSg&t=5090s) | **Próximo paso: discretización de Q y Dudley chaining** | Se adelanta que para conjuntos infinitos se discretiza el espacio de outputs con cubrimientos y uniones, usando Dudley chaining para una discretización jerárquica. |
