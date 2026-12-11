# Geometric Graph Learning, Minkai Xu

**CS224W — Machine Learning with Graphs (2021 (Leskovec))** · Clase 46 de 47 · 1 h 17 min · [Ver en YouTube](https://www.youtube.com/watch?v=hDnlfTx4dZs)

## Resumen

Clase invitada de Minkai Xu sobre grafos geométricos, es decir, grafos con coordenadas 3D para átomos, y cómo diseñar modelos que respeten simetrías como rotaciones y traslaciones. Recorre GNNs invariantes (SchNet, DimeNet) y equivariantes (PaiNN) para predecir energías y fuerzas moleculares. Cierra con modelos de difusión que generan estructuras 3D de moléculas, proteínas y anticuerpos.

**Temas:** [Grafos y GNNs](../../temas/grafos-y-gnns.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [IA aplicada (salud, ciencia, robótica)](../../temas/ia-aplicada-salud-ciencia-robotica.md)

**Conceptos:** Grafo geométrico (coordenadas 3D por nodo), Message passing y agregación en GNNs, Invarianza vs. equivarianza, Grupo SE(3): rotación y traslación, Simetría de permutación, SchNet y distancias como features, DimeNet y ángulos entre enlaces, PaiNN y features vectoriales, Simulación molecular y campo de fuerzas, Pooling a nivel de grafo, Diffusion model para geometría 3D, Predicción de binding affinity

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=hDnlfTx4dZs) | **Presentación de la clase y del expositor** | Jure presenta la clase invitada sobre geometric graph learning y el expositor, Minkai Xu, comenta su trabajo en modelos generativos moleculares. |
| [01:40](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=100s) | **Esquema de la charla y repaso de GNNs** | Se presenta el plan de la charla y se repasa cómo una GNN agrega información de vecinos mediante message passing y actualiza los embeddings de cada nodo. |
| [07:05](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=425s) | **Predicción a nivel de grafo y pooling** | Se explica cómo predecir propiedades de una molécula completa y cómo el pooling agrupa estructuras locales como anillos químicos en supernodos. |
| [09:43](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=583s) | **Representaciones de moléculas: 2D vs. 3D** | Se muestra que la mayoría de las propiedades dependen de la estructura 3D, que cambia según la temperatura y el solvente, y no sólo de la matriz de adyacencia. |
| [12:50](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=770s) | **Definición de grafo geométrico** | Se define el grafo geométrico agregando coordenadas 3D a cada nodo, y se distingue entre features escalares (tipo de átomo) y features tensoriales (direcciones). |
| [14:31](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=871s) | **Tareas: binding affinity, simulación y generación** | Se ejemplifican tareas como predecir binding affinity de proteínas, aprender fuerzas para simulación molecular y generar nuevas moléculas en el contexto del descubrimiento de fármacos. |
| [21:55](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=1315s) | **El problema del sistema de coordenadas** | Se muestra que concatenar coordenadas como features a una GNN tradicional rompe la invarianza, porque la misma molécula rotada o trasladada produce predicciones distintas. |
| [24:32](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=1472s) | **Invarianza, equivarianza y grupo SE(3)** | Se definen formalmente equivarianza e invarianza con ejemplos de energía y fuerza, se menciona el grupo SE(3) y se contrasta con la simetría de permutación de los grafos. |
| [37:47](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=2267s) | **Diseñar GNNs que respetan simetrías** | Se compara la data augmentation, costosa, con diseñar arquitecturas que ya sean invariantes o equivariantes, lo que restringe el espacio de funciones aprendibles. |
| [45:15](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=2715s) | **SchNet, DimeNet y límites de la invarianza** | Se explican SchNet con filtros basados en distancias y DimeNet, que suma ángulos, y se muestra que dos moléculas con las mismas distancias y ángulos pueden distinguirse sólo con información direccional, con discusión sobre isomerización. |
| [52:48](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=3168s) | **GNNs equivariantes con features vectoriales (PaiNN)** | Se presenta PaiNN, que mantiene features escalares y vectoriales por nodo, actualiza ambos en cada capa y así conserva la equivarianza al rotar la molécula. |
| [1:00:19](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=3619s) | **Generación de estructuras 3D moleculares** | Se plantea que dado un grafo molecular hay una distribución de estructuras 3D estables, por lo que el problema es de generación y no de predicción, con preguntas sobre representaciones 2D y 3D. |
| [1:04:35](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=3875s) | **Diffusion models: ruido y denoising** | Se explica la idea de difusión: un proceso de ruido gaussiano predefinido sobre los datos y una red que aprende a revertirlo paso a paso para generar muestras. |
| [1:11:30](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=4290s) | **Diffusion geométrico con denoising equivariante** | Se presenta el trabajo del expositor que extiende diffusion a geometría parametrizando el denoising con una GNN equivariante, lo que hace invariante la likelihood ante rotaciones y traslaciones. |
| [1:15:09](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=4509s) | **Aplicaciones: proteínas y anticuerpos generados** | Se muestran ejemplos de diffusion aplicado a proteínas y anticuerpos que ya producen candidatos prometedores, aunque todavía requieren ensayos clínicos. |
| [1:16:19](https://www.youtube.com/watch?v=hDnlfTx4dZs&t=4579s) | **Trabajo futuro y cierre** | Se mencionan líneas en curso como diseño de fármacos para bolsillos de proteínas y mutaciones de anticuerpos, y se cierra con la lista de referencias y agradecimientos. |
