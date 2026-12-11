# Stanford Lecture: Don Knuth - "Pi and The Art of Computer Programming" (2019)

**AI Luminaries** · Clase 7 de 11 · 1 h 02 min · [Ver en YouTube](https://www.youtube.com/watch?v=3DKo219ZHMw)

## Resumen

Donald Knuth presenta una charla sobre el número pi en su libro The Art of Computer Programming: recorre curiosidades y récords de cálculo de dígitos, obras literarias construidas con pi y su uso como fuente de datos pseudoaleatorios. La mayor parte de la charla es una colección de puzzles combinatorios (sudoku, KenKen, kakuro, Masyu, Slitherlink) y cómo se resuelven con backtracking y dancing links.

**Temas:** [Búsqueda, planificación y lógica](../../temas/busqueda-planificacion-y-logica.md) · [Probabilidad, estadística y matemática](../../temas/probabilidad-estadistica-y-matematica.md)

**Conceptos:** Número pi y sus dígitos, Dancing links, Backtracking, Sudoku y variantes, Funciones booleanas, BDD (binary decision diagram), Satisfiability (SAT), Ternario balanceado, Poliominós, KenKen y kakuro, Masyu y Slitherlink, Pilish

## Separador por tema

| Inicio | Tema | De qué se habla |
|---|---|---|
| [00:00](https://www.youtube.com/watch?v=3DKo219ZHMw) | **Presentación del libro The Art of Computer Programming** | Knuth introduce el libro que empezó a escribir en 1962 y muestra un galley del volumen 4 fascículo 5. |
| [02:12](https://www.youtube.com/watch?v=3DKo219ZHMw&t=132s) | **Dr. Matrix y la numerología de pi** | Relata el libro de Martin Gardner sobre el supuesto numerólogo Dr. Matrix y sus curiosas observaciones sobre los dígitos de pi. |
| [04:18](https://www.youtube.com/watch?v=3DKo219ZHMw&t=258s) | **Récords de dígitos de pi a lo largo de los años** | Repasa ediciones con un millón y diez millones de decimales y el récord de 31 billones de dígitos logrado en 2019. |
| [07:02](https://www.youtube.com/watch?v=3DKo219ZHMw&t=422s) | **Anécdota de Caltech sobre la irracionalidad de pi** | Cuenta cómo intentó explicarle a un visitante que pi es irracional y que su expansión decimal no termina. |
| [08:04](https://www.youtube.com/watch?v=3DKo219ZHMw&t=484s) | **Cómo memorizar dígitos de pi con rimas y Pilish** | Explica trucos mnemotécnicos basados en contar letras de palabras y presenta el género Pilish, donde la longitud de cada palabra codifica un dígito. |
| [11:14](https://www.youtube.com/watch?v=3DKo219ZHMw&t=674s) | **Crucigramas y spoonerisms en la obra Pilish** | Describe cómo Mike Keith construyó en Pilish prosa, poesía, un crucigrama y juegos de palabras como los spoonerisms. |
| [14:28](https://www.youtube.com/watch?v=3DKo219ZHMw&t=868s) | **Pi en TAOCP y el soneto en Pilish** | Muestra un soneto perfecto en Pilish y ejemplos donde pi aparece en el libro, como la aproximación de Stirling para factoriales. |
| [18:10](https://www.youtube.com/watch?v=3DKo219ZHMw&t=1090s) | **Árboles orientados y errores de figuras en el libro** | Explica un ejercicio sobre árboles orientados que usa los dígitos de pi y reconoce un error de flechas corregido en la segunda edición. |
| [19:44](https://www.youtube.com/watch?v=3DKo219ZHMw&t=1184s) | **Pi como fuente de datos pseudoaleatorios** | Muestra que el índice del libro referencia pi como fuente de datos aleatorios en decenas de lugares, usados como ejemplos neutrales. |
| [22:00](https://www.youtube.com/watch?v=3DKo219ZHMw&t=1320s) | **Funciones booleanas, circuitos y BDD** | Usa los dígitos de pi para generar una función booleana de cuatro variables y la compara en dos niveles lógicos frente a circuitos con más compuertas, junto con su representación como BDD. |
| [26:24](https://www.youtube.com/watch?v=3DKo219ZHMw&t=1584s) | **Ternario balanceado y pi** | Presenta el sistema ternario balanceado con dígitos +, 0 y − y muestra la expansión de pi en esa base. |
| [27:31](https://www.youtube.com/watch?v=3DKo219ZHMw&t=1651s) | **Volumen 4B: satisfiability y puzzles** | Describe el fascículo 6 del volumen 4 sobre satisfiability y el avance del volumen 4B, que contiene muchos puzzles. |
| [31:39](https://www.youtube.com/watch?v=3DKo219ZHMw&t=1899s) | **Sudoku y dancing links** | Muestra un sudoku con los dígitos de pi como pistas y explica por qué dancing links resuelve estos puzzles tan rápido. |
| [35:24](https://www.youtube.com/watch?v=3DKo219ZHMw&t=2124s) | **Sudoku con pi: flechas japonesas y ediciones** | Presenta un puzzle de flechas japonesas basado en pi y un desafío abierto sobre cuántos dígitos se pueden usar como pistas. |
| [40:14](https://www.youtube.com/watch?v=3DKo219ZHMw&t=2414s) | **Jigsaw sudoku y sudoku de caballos y alfiles** | Explica sudokus con regiones de forma arbitraria y variantes con caballos y alfiles, con restricciones de ataque entre piezas. |
| [47:31](https://www.youtube.com/watch?v=3DKo219ZHMw&t=2851s) | **Poliominós pequeños y delgados** | Presenta el ejercicio sobre poliominós que son a la vez pequeños y delgados, y su uso para armar jigsaw sudokus. |
| [49:35](https://www.youtube.com/watch?v=3DKo219ZHMw&t=2975s) | **Furoshiki, KenKen y kakuro** | Describe tres puzzles de cuadrícula latina con restricciones de menor/mayor, operaciones en jaulas y sumas con dígitos distintos. |
| [56:10](https://www.youtube.com/watch?v=3DKo219ZHMw&t=3370s) | **Recorrido del rey con los dígitos de pi** | Explica el puzzle G.O.H.I., donde hay que recorrer el tablero con movimientos de rey siguiendo números que codifican pi. |
| [57:12](https://www.youtube.com/watch?v=3DKo219ZHMw&t=3432s) | **Partir pi en grupos únicos de uno y dos dígitos** | Plantea hasta dónde se puede partir pi en grupos de uno y dos dígitos sin repetir ninguno, llegando a 81 dígitos. |
| [59:18](https://www.youtube.com/watch?v=3DKo219ZHMw&t=3558s) | **Puzzles sin números: Masyu y Slitherlink** | Introduce puzzles basados en caminos y bucles, como Slitherlink, donde las pistas indican cuántas aristas usa el lazo. |
| [1:00:20](https://www.youtube.com/watch?v=3DKo219ZHMw&t=3620s) | **Cierre: Slitherlink, Masyu y recomendación del libro** | Muestra la solución de un Slitherlink, presenta Masyu como otro puzzle de piedras blancas y negras y cierra recomendando el libro. |
