# Lecture 15: 3D Vision

**CS231N — Deep Learning for Computer Vision (2025)** · Clase 15 de 18 · 1 h 11 min · [Ver en YouTube](https://www.youtube.com/watch?v=7lxrKDKtykM)

## Resumen

Jiajun Wu repasa cómo se representan los objetos 3D (point clouds, meshes, representaciones paramétricas, implícitas y voxels) y cómo el deep learning se fue adaptando a cada una. Recorre la evolución desde las CNN sobre voxels y PointNet hasta las funciones implícitas profundas, NeRF y Gaussian splats, junto con los datasets 3D y las tareas típicas. Cierra con la estructura de las formas (partes, jerarquías, programas) y el rol emergente de los LLMs.

**Temas:** [Visión por computadora y CNNs](../../temas/vision-por-computadora-y-cnns.md) · [Modelos generativos (difusión, VAE, GAN, flujos)](../../temas/modelos-generativos-difusion-vae-gan-flujos.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** point cloud, polygon mesh, representaciones explícitas vs implícitas, signed distance function, voxels y octrees, ShapeNet y Objaverse, PointNet (permutation invariance), Chamfer distance, AtlasNet, NeRF y volume rendering, 3D Gaussian splats, jerarquías y programas de formas

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=7lxrKDKtykM) | **Presentación del invitado y arranque** | Se presenta a Jiajun Wu y se plantea el panorama de la clase: representaciones 3D y su integración con deep learning. |
| [01:05](https://www.youtube.com/watch?v=7lxrKDKtykM&t=65s) | **Por qué representar 3D es difícil** | A diferencia de los píxeles, los objetos 3D tienen geometría, texturas y materiales, y hay representaciones explícitas e implícitas con distintos trade-offs en edición, rendering y animación. |
| [04:43](https://www.youtube.com/watch?v=7lxrKDKtykM&t=283s) | **Point clouds y surface normals** | Las nubes de puntos son una matriz 3 por n sin conectividad, salen de sensores y escáneres, pero no capturan topología ni son fáciles de muestrear de forma pareja. |
| [08:21](https://www.youtube.com/watch?v=7lxrKDKtykM&t=501s) | **Polygon meshes y sus operaciones** | Las meshes agregan conectividad entre puntos, son estándar en gráficos y juegos, y permiten subdivisión, simplificación y regularización, aunque cuesta integrarlas con redes neuronales. |
| [11:30](https://www.youtube.com/watch?v=7lxrKDKtykM&t=690s) | **Representaciones paramétricas y Bézier** | Curvas y superficies se describen con funciones de pocas variables (círculo, esfera, Bézier), lo que facilita muestrear puntos pero dificulta saber si un punto está adentro o afuera. |
| [17:17](https://www.youtube.com/watch?v=7lxrKDKtykM&t=1037s) | **Representaciones implícitas y composición** | Una forma se define como el conjunto donde f(x,y,z)=0, lo que simplifica el test de adentro/afuera, permite operaciones booleanas y blending con distance functions, pero complica el muestreo. |
| [24:02](https://www.youtube.com/watch?v=7lxrKDKtykM&t=1442s) | **Level sets y voxels** | Se precalcula la función implícita en una grilla para obtener level sets, y al binarizarla se llega a los voxels, el análogo 3D de los píxeles. |
| [27:41](https://www.youtube.com/watch?v=7lxrKDKtykM&t=1661s) | **Deep learning en 3D y datasets** | Se explica por qué se empezó con voxels y convoluciones 3D, y se repasan datasets como Princeton Shape Benchmark, ShapeNet, Objaverse, escaneos reales y de escenas, con la brecha de escala frente a 2D. |
| [35:32](https://www.youtube.com/watch?v=7lxrKDKtykM&t=2132s) | **Tareas de 3D vision y modelado conjunto 2D-3D** | Se listan tareas como generación, reconstrucción, completado y clasificación, y la importancia de aprovechar foundation models 2D mediante rendering diferenciable y multimodalidad. |
| [38:39](https://www.youtube.com/watch?v=7lxrKDKtykM&t=2319s) | **Multi-view CNNs y redes sobre voxels** | Primero se renderizan vistas 2D para usar CNNs preentrenadas, luego aparecen CNNs 3D, GANs sobre voxels y generación conjunta de forma y textura, además de octrees para más resolución. |
| [45:26](https://www.youtube.com/watch?v=7lxrKDKtykM&t=2726s) | **PointNet y distancias entre point clouds** | PointNet logra invarianza a permutaciones con embeddings por punto y una función simétrica (max o suma), y se presentan Chamfer y Earth Mover distance como losses para comparar nubes de puntos. |
| [51:13](https://www.youtube.com/watch?v=7lxrKDKtykM&t=3073s) | **AtlasNet y mapeos paramétricos aprendidos** | Una red neuronal aprende funciones que pliegan parches 2D al espacio 3D, produciendo superficies más suaves que voxels o puntos. |
| [54:30](https://www.youtube.com/watch?v=7lxrKDKtykM&t=3270s) | **Deep implicit functions** | Se argumenta que una red es una función implícita natural: dado un punto 3D, predice si está adentro, su signed distance, o su densidad, idea de 2019 aún vigente. |
| [58:42](https://www.youtube.com/watch?v=7lxrKDKtykM&t=3522s) | **NeRF y volume rendering diferenciable** | NeRF consulta densidad y color según posición y dirección de vista, y con volume rendering diferenciable aprende directamente desde imágenes 2D, lo que también habilita GANs 3D más realistas. |
| [1:03:58](https://www.youtube.com/watch?v=7lxrKDKtykM&t=3838s) | **3D Gaussian splats** | Al combinar blobs gaussianos explícitos con rendering implícito se evita muestrear espacio vacío, logrando calidad similar a NeRF pero a cientos de cuadros por segundo. |
| [1:07:11](https://www.youtube.com/watch?v=7lxrKDKtykM&t=4031s) | **Estructura, jerarquías, programas y LLMs** | Se discuten partes, simetrías, relaciones y jerarquías de formas, su generación con redes y programas, y la tendencia reciente de usar LLMs para producir esos programas. |
