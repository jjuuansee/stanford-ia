# Lecture 14

**CS330 — Deep Multi-Task and Meta Learning (Otoño 2022)** · Clase 14 de 17 · 1 h 12 min · [Ver en YouTube](https://www.youtube.com/watch?v=EK0sgHPLou8)

## Resumen

Clase de Huaxiu sobre domain generalization: entrenar un modelo con varios dominios fuente (por ejemplo, distintas condiciones de imagen o distintos hospitales) para que funcione en dominios no vistos, sin acceder a datos del dominio objetivo. Compara el enfoque con meta-learning y domain adaptation, y presenta dos familias de métodos: regularizadores que alinean representaciones (DANN, CORAL) y data augmentation (Mixup, LISA).

**Temas:** [Meta-learning, multitarea y transfer](../../temas/meta-learning-multitarea-y-transfer.md) · [Seguridad, interpretabilidad y robustez](../../temas/seguridad-interpretabilidad-y-robustez.md) · [Datos y evaluación](../../temas/datos-y-evaluacion.md)

**Conceptos:** domain generalization, domain adaptation, invariancia de dominio, spurious correlation, ERM, DANN (domain adversarial training), CORAL, Mixup, Manifold Mixup, LISA, regularizadores de alineación, data augmentation

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:05](https://www.youtube.com/watch?v=EK0sgHPLou8&t=5s) | **Logística y plan de la clase** | Se anuncian el milestone del proyecto, la homework 4 opcional y el esquema de la clase: DG, regularizadores y data augmentation. |
| [01:07](https://www.youtube.com/watch?v=EK0sgHPLou8&t=67s) | **Repaso de domain adaptation y tasks** | Se recuerdan los supuestos de domain adaptation (condicional p(y\|x) igual entre dominios) y que un dominio es un caso especial de task donde solo cambia p(x). |
| [02:41](https://www.youtube.com/watch?v=EK0sgHPLou8&t=161s) | **Motivación: despliegue en tiempo real y privacidad** | Se explica por qué no siempre se puede acceder a datos del dominio objetivo, con ejemplos de conducción autónoma de noche y de hospitales con restricciones de privacidad. |
| [04:44](https://www.youtube.com/watch?v=EK0sgHPLou8&t=284s) | **Formulación formal de domain generalization** | Se define el problema con varios dominios fuente p_i(x,y) y un dominio objetivo no visto, con los supuestos de p(y\|x) común y de un único hipótesis de bajo error en todos los dominios. |
| [06:52](https://www.youtube.com/watch?v=EK0sgHPLou8&t=412s) | **DG frente a meta-learning y domain adaptation** | Se comparan las diferencias: DG no adapta al dominio nuevo, a diferencia de domain adaptation es un setting inductivo y usa varios dominios fuente en lugar de uno. |
| [10:31](https://www.youtube.com/watch?v=EK0sgHPLou8&t=631s) | **Aplicaciones reales de domain generalization** | Se presentan ejemplos de reconocimiento de fauna en 245 ubicaciones, clasificación de tejido tumoral entre hospitales, predicción de toxicidad de moléculas y modelado de código con distintos repositorios. |
| [13:04](https://www.youtube.com/watch?v=EK0sgHPLou8&t=784s) | **Por qué fallan los modelos: correlaciones espurias** | Con el ejemplo perro/gato en agua y pasto se muestra cómo el modelo asocia el fondo con la clase, y se introduce la idea de features invariantes al dominio. |
| [16:17](https://www.youtube.com/watch?v=EK0sgHPLou8&t=977s) | **Regularización con DANN adaptado a DG** | Se repasa domain adversarial training y se adapta a DG usando todos los dominios fuente en el discriminador de dominio, con discusión sobre minimizar o maximizar su pérdida y cómo tratar datos sin etiqueta de dominio. |
| [32:22](https://www.youtube.com/watch?v=EK0sgHPLou8&t=1942s) | **CORAL y discusión sobre arquitecturas** | Se explica CORAL, que alinea las matrices de covarianza de las features entre dominios, se discute su extensión a más dominios y cómo influye la arquitectura frente al regularizador. |
| [39:20](https://www.youtube.com/watch?v=EK0sgHPLou8&t=2360s) | **Resultados y límites de los regularizadores** | Se comparan CORAL y ERM en OfficeHome, DomainNet e iWildCAM, y se muestra que los regularizadores pueden ser demasiado restrictivos y empeorar resultados en algunos datasets. |
| [42:29](https://www.youtube.com/watch?v=EK0sgHPLou8&t=2549s) | **Motivación del data augmentation para DG** | Se revisa la correlación espuria con más dominios y se plantea generar más datos cuando no es posible recolectarlos, con operadores clásicos como flips, rotaciones o back-translation. |
| [44:51](https://www.youtube.com/watch?v=EK0sgHPLou8&t=2691s) | **Mixup: interpolación de ejemplos y resultados** | Se explica Mixup como combinación convexa de pares de entradas y etiquetas, y se muestran resultados en Camelyon, FMoW y iWildCAM frente a ERM. |
| [49:30](https://www.youtube.com/watch?v=EK0sgHPLou8&t=2970s) | **Limitaciones de Mixup y ejemplo toy de LISA** | Se señala que Mixup no aprende invariancia de dominio y se introduce el toy de MNIST coloreado, donde el color está espuriamente asociado a la etiqueta. |
| [50:34](https://www.youtube.com/watch?v=EK0sgHPLou8&t=3034s) | **LISA: variantes intra-label e intra-domain** | Se describe LISA, que interpola ejemplos de la misma etiqueta en dominios distintos (intra-label) o de la misma domain con etiquetas distintas (intra-domain) para forzar invariancia. |
| [56:58](https://www.youtube.com/watch?v=EK0sgHPLou8&t=3418s) | **LISA: combinación de variantes y algoritmo** | Se explica cuándo usar cada variante según la correlación espuria, el algoritmo con muestreo Bernoulli y la respuesta a la pregunta sobre subespecificación con dos cabezas. |
| [1:03:37](https://www.youtube.com/watch?v=EK0sgHPLou8&t=3817s) | **Resultados comparativos: ERM, CORAL y LISA** | Se muestran resultados en Camelyon, FMoW, iWildCAM, Amazon y OGB, donde LISA gana en la mayoría de los datasets y ERM en algunos casos. |
| [1:05:16](https://www.youtube.com/watch?v=EK0sgHPLou8&t=3916s) | **Manifold Mixup para datos de texto** | Se explica que, en texto, Mixup se aplica sobre las representaciones intermedias del extractor de features en lugar de sobre el input. |
| [1:06:23](https://www.youtube.com/watch?v=EK0sgHPLou8&t=3983s) | **Medición de invariancia de dominio** | Se proponen dos métricas: la accuracy de predecir el dominio desde la representación y la divergencia de las predicciones entre dominios, donde LISA logra mayor invariancia. |
| [1:08:36](https://www.youtube.com/watch?v=EK0sgHPLou8&t=4116s) | **Regularizadores vs augmentation: resumen** | Se comparan pros y contras de ambos enfoques: los regularizadores generalizan a cualquier tipo de dato pero pueden ser muy restrictivos, y el augmentation es simple pero limitado sobre todo a clasificación. |
| [1:10:13](https://www.youtube.com/watch?v=EK0sgHPLou8&t=4213s) | **Preguntas finales y cierre de la clase** | Se responde sobre DG en modelos generativos (cambiar el fondo) e interpolación en texto, y se recuerdan los milestones del proyecto y la próxima clase sobre lifelong learning. |
