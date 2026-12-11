# The Rational Speech Acts Model

**CS224U — Natural Language Understanding (Primavera 2021)** · Clase 31 de 63 · 9 min · [Ver en YouTube](https://www.youtube.com/watch?v=pkT0g7utr70)

## Resumen

Christopher Potts presenta el modelo Rational Speech Acts (RSA), que explica el uso pragmático del lenguaje mediante una recursión de razonamiento entre oyentes y hablantes. Muestra un ejemplo sencillo donde la ambigüedad se resuelve con esa recursión y cierra con las limitaciones del modelo para escalar a machine learning moderno.

**Temas:** [NLP y embeddings](../../temas/nlp-y-embeddings.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md) · [Interacción humano-IA](../../temas/interaccion-humano-ia.md)

**Conceptos:** Rational Speech Acts (RSA), Literal listener, Pragmatic speaker, Pragmatic listener, Lexicón semántico, Parámetro alpha (temperatura), Costo de los mensajes, Recursión pragmática, Decisión softmax, Sumatoria sobre todos los mensajes, Ambigüedad y eficiencia comunicativa

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=pkT0g7utr70) | **Introducción a la serie y origen del modelo RSA** | Potts ubica el video dentro de la serie sobre comprensión del lenguaje con grounding y presenta RSA como puente entre cognición, lingüística y machine learning. |
| [00:34](https://www.youtube.com/watch?v=pkT0g7utr70&t=34s) | **Recursos para profundizar en RSA** | Se recomiendan el paper de Goodman y Frank, un screencast técnico previo y una implementación de referencia en Python. |
| [01:37](https://www.youtube.com/watch?v=pkT0g7utr70&t=97s) | **Literal listener y su lexicón semántico** | El literal listener interpreta mensajes según sus condiciones de verdad y solo incorpora el prior como elemento pragmático. |
| [02:09](https://www.youtube.com/watch?v=pkT0g7utr70&t=129s) | **Pragmatic speaker y el parámetro alpha** | El hablante pragmático razona sobre el literal listener, descuenta el costo de los mensajes y usa una decisión softmax controlada por alpha. |
| [02:40](https://www.youtube.com/watch?v=pkT0g7utr70&t=160s) | **Pragmatic listener y recursión entre mentes** | El pragmatic listener razona sobre el hablante pragmático, lo que genera una recursión de razonamiento sobre otras mentes que da lugar al uso pragmático del lenguaje. |
| [04:14](https://www.youtube.com/watch?v=pkT0g7utr70&t=254s) | **Ejemplo con Lewis, Grice y Shannon** | Se define una gramática semántica mínima con tres mensajes (beard, glasses, tie) y tres referentes para ilustrar el modelo. |
| [04:45](https://www.youtube.com/watch?v=pkT0g7utr70&t=285s) | **Literal listener con priors planos** | Al normalizar por filas la matriz de verdad, glasses y tie quedan ambiguos entre dos referentes, mientras que beard es inequívoco. |
| [05:18](https://www.youtube.com/watch?v=pkT0g7utr70&t=318s) | **Pragmatic speaker con costo cero** | Con costo de mensaje nulo, el hablante elige beard para Lewis y tie para Shannon, aunque Grice sigue sin preferencia clara, y el sistema ya es más eficiente. |
| [05:50](https://www.youtube.com/watch?v=pkT0g7utr70&t=350s) | **Pragmatic listener y desambiguación completa** | Tras la recursión, cada mensaje apunta a un único referente y el sistema queda probabilísticamente sin ambigüedad. |
| [06:21](https://www.youtube.com/watch?v=pkT0g7utr70&t=381s) | **Perspectiva del hablante para generación** | Para tareas de generación conviene partir del hablante, que razona directamente sobre las condiciones de verdad del lenguaje. |
| [06:51](https://www.youtube.com/watch?v=pkT0g7utr70&t=411s) | **Modelo formulado desde el hablante y su recursión** | Se describe la cadena literal speaker, pragmatic listener y pragmatic speaker, con el mismo patrón de indirección hacia el lexicón. |
| [07:54](https://www.youtube.com/watch?v=pkT0g7utr70&t=474s) | **Limitación: lexicón escrito a mano** | Especificar el lexicón a mano sirve en experimentos controlados, pero es un obstáculo en dominios abiertos con corpus grandes. |
| [08:24](https://www.youtube.com/watch?v=pkT0g7utr70&t=504s) | **Sumatoria intratable sobre todos los mensajes** | El denominador del hablante requiere sumar sobre un conjunto de mensajes potencialmente infinito, lo que vuelve el cálculo intratable. |
| [08:55](https://www.youtube.com/watch?v=pkT0g7utr70&t=535s) | **Sesgo alto, racionalidad imperfecta y preferencias** | RSA tiene mucho sesgo inductivo y poca capacidad de aprender de datos, y los hablantes reales no son perfectamente racionales ni neutrales en sus elecciones. |
| [09:27](https://www.youtube.com/watch?v=pkT0g7utr70&t=567s) | **Falta de escalabilidad y próxima clase** | Potts concluye que RSA tal como está presentado no escala a los problemas de la materia y anuncia que el siguiente screencast lo integrará en modelos de machine learning a gran escala. |
