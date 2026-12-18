# Campaña · 00 · Orden de D-20 y D-21 tras el giro a «campaña de sobres»

Estado: **borrador del departamento de Campaña (producto y economía), 2026-12-18.** Documento de orden: **no cambia ninguna regla**. Solo dice qué parte de D-20 y D-21 sigue vigente con el giro del 18-12-2026 y cómo se reparte la documentación. Lo que Ayme ha decidido va marcado como **CERRADO**; lo demás es **propuesta** o **por decidir**.

## 1. El giro, en cinco líneas (CERRADO por Ayme, 18-12-2026)

1. La campaña es **un juego aparte**, de un jugador y digital. Las incursiones siguen como están y pasan a mantenimiento.
2. Se combate en **rutas y contra entrenadores, líderes y jefes**. No hay hierba alta, salvajes ni captura.
3. Ganar combates da **dinero**; con dinero se compran **sobres**; los sobres dan **cartas de Pokémon y objetos**.
4. Se mantiene la **evolución anterior** (XP, medallas mínimas y piedras), pero **la XP se consigue con cartas**: se canjean las repetidas. El dinero compra sobres, no XP. (Ayme, 18-12; sustituye a la «fusión de copias», propuesta del mismo día que no se cerró.)
5. Meta: **completar la Pokédex** (151 + ex; 235 cartas en `CARTAS-Kanto-tipos-PS.csv`). **Completar significa haber tenido una carta de cada Pokémon a lo largo de la partida** (Ayme, 18-12): una carta ya registrada no se pierde aunque luego se canjee.
6. La **XP de combate desaparece**; los nodos de salvaje se sustituyen por **combates contra entrenadores**; cada carta tendrá su valor de XP al canjearla (valores por definir) (Ayme, 18-12).

Leyenda de las tablas: **ANULADO** (deja de valer), **CAMBIA** (se reescribe en la serie nueva), **SE MANTIENE** (sigue en D-20 o D-21 tal cual).

## 2. D-20, sección por sección

| § | Tema | Veredicto | Qué pasa |
|---|---|---|---|
| Cabecera y notas | Notas de Negocio, tabla de piezas | CAMBIA | La tabla de piezas se queda como histórico de lo construido; el estado de la campaña pasa a la serie nueva. |
| 1 | Idea | CAMBIA | «Eliges inicial, capturas Pokémon…» se reescribe: campaña de sobres, aparte de las incursiones. Lo de «comparte el catálogo de jefes y la moneda (los puntos)» sigue (los puntos no se tocan). |
| 2 | Pokémon de campaña (campos, equipo de 6) | SE MANTIENE | Equipo de 6 (1 activo + 5 banca) y ficha de carta siguen. El campo `categoriaCaptura` queda **ANULADO**. «PC» CAMBIA: pasa a ser la **colección** (con copias). |
| 2.1 | Progresión: XP y evolución | **SE MANTIENE / CAMBIA** | **SE MANTIENE:** reserva común de XP, `xpEvolucion`, evolución desde el menú del equipo, conservar el % de vida, medallas mínimas, piedras, piedra ex (con dinero) y medallas de los ex (2/3/4). **CAMBIA:** de dónde sale la XP: de **canjear cartas**, no de combatir (la XP de combate 10/20/30 queda **ANULADA**, CERRADO). |
| 3.1–3.4 | Energía, turno, tipos, IA | SE MANTIENE | Sin cambios hasta que Ayme conteste si el combate es el 1 contra 1 de D-20 §3 (duda a). |
| 3.5 | Baremo de PS y daños | **ANULADO** | Sustituido por la escala de 400 PS y k = 1,1 (`CARTAS-Kanto-tipos-PS.csv`, `DANO-Kanto.md`). Lo lleva Diseño de cartas. |
| 3.6 | Efectos de ataque | SE MANTIENE (con aviso) | Es de Diseño de cartas y Programación. Aviso: `DANO-Kanto.md` ya describe Apresado distinto (se libera siempre al tercer turno). |
| 4 · tabla de nodos | Combate contra salvaje o entrenador | CAMBIA | «Salvaje» desaparece: el nodo de combate es contra entrenador, líder o jefe. «Bifurcación» pierde el sentido de «elegir qué salvaje» (ver §4). |
| 4 · Modelo, tramos 1 y 2, Liga, líderes, rivales | Mapa | SE MANTIENE | Se queda en D-20. Hay que revisar los nodos de salvaje (ver §4). |
| 4 · Reglas del recorrido | Reglas | CAMBIA | Quedan sin efecto «capturar es opcional» y «derrotar Pokémon da XP». Dinero y puntos siguen. |
| 4 · Partida de campaña | Guardado, captura, XP, tienda | CAMBIA | **ANULADO:** captura, Pokéball con moneda, categorías, XP de combate, repetir salvajes. **SE MANTIENE:** derrota, dinero por entrenador, guardado, puntos (topes), piedras evolutivas, reserva común de XP y evolución desde el menú. |
| 4 · Jefes | Serie NN/20, llamada de aliado | SE MANTIENE / CAMBIA | Serie, lista A y llamada de aliado siguen. «Capturable la primera vez» **ANULADO**: qué reciben los jefes está por decidir (duda c). |
| 5 | Puntos y tienda | SE MANTIENE | La tienda de puntos no se toca. Las compras con dinero se reescriben en la serie nueva (sobres, objetos, piedras). |
| 6 | Cómo encaja | SE MANTIENE | Guardado y servidor igual; el motor necesitará sobres y canje de cartas (lo decide Programación). |
| 7 | Primera entrega | SE MANTIENE (histórico) | Describe el primer tramo ya construido. |
| 8 | Preguntas abiertas | CAMBIA | 4 (qué se vende), 5 (dinero), 6 (cifras de XP) y 7 (ex) pasan a la serie nueva. La 3 (captura) queda **ANULADA**. El resto sigue. |
| 9 | Tareas derivadas | CAMBIA | Anuladas o a rehacer: 6 (captura) y 18 (medir XP y número de ex, ahora con canje). La 16 (`xpEvolucion`) se mantiene. Siguen 17 (piedra ex), 29 (piedras) y 30. |
| 10.1 | Producto y alcance | SE MANTIENE | Puntos, sesión, cuenta y arte siguen. |
| 10.2 | Combate y energía | SE MANTIENE | Revisar la fila «PS se restauran entre combates» (ver §4). |
| 10.3–10.5 | Tipos, efectos, cartas y balance | SE MANTIENE | Lo de PS y números de 10.5 está sustituido por la escala de 400. |
| 10.6 | Equipo, captura y progresión | **CAMBIA** | **ANULADO:** captura, categorías, XP de combate, cuello de botella de XP (lo sustituye el canje), «12 ex en la Liga» (como objetivo de Liga). **SE MANTIENE:** reserva común de XP, `xpEvolucion`, evolución desde el menú y % de vida. **SE MANTIENE:** equipo de 6, precios, dinero por tramo (curva 1.000 + 2.060, +150 por tramo, 21.680), Poción, Cuerda Huida, piedra ex (2.000), piedras evolutivas (2.100 desde la 4.ª medalla). Piedra Luna: **CAMBIA** (ver §4). |
| 10.7 | Mapa y ruta | SE MANTIENE | Salvo «repetir solo los salvajes», que **CAMBIA** por lo que decida la economía de revanchas. |
| 10.8 | Jefes | SE MANTIENE | Salvo «capturable». |
| 10.9 | Sustituidas o corregidas | SE MANTIENE | Histórico. |
| 10.11 | Medallas mínimas y ex | SE MANTIENE | Medallas 2/3/4 de los ex se mantienen. La regla de medallas de las evoluciones normales se mantiene y se define de nuevo en la serie nueva. |
| 11 y 12 | Cómo se crea una carta; catálogo | SE MANTIENE | Son de Diseño de cartas y Arte. Las tablas de PS de §12 están desfasadas por la escala de 400. |

## 3. D-21, donde afecta

| § | Tema | Veredicto | Qué pasa |
|---|---|---|---|
| 0, 1.1 | Vocabulario | CAMBIA | La XP **se mantiene** en el vocabulario, pero se gana canjeando cartas, no combatiendo. Hay que añadir **sobre de campaña** y distinguirlo del **sobre de la tienda de puntos**. |
| 1.2, 1.3, 2.1–2.3 | Puntos, topes, tienda de puntos | SE MANTIENE | No se tocan. Aviso a Negocio: el hito «salvaje 100» de los topes ya no tiene combate al que aplicarse. |
| 2.4 | Sobres (de la tienda de puntos) | SE MANTIENE | Es otro producto (formato digital, 1.000 puntos). Riesgo de confusión de nombre con el sobre de campaña. |
| 2.5 | Piedra ex y cuenta de dinero | CAMBIA | Piedra ex a 2.000 y medallas de los ex siguen. «12 ex» y «cuello de botella de capturas y XP» **ANULADOS**; la cuenta de dinero se rehace con sobres, y la XP sale del canje. |
| 3 | «Mis cartas» (Pokédex) | CAMBIA | Una carta se registra al **obtenerla** (sobre o compra), no al capturar, y **sigue registrada aunque luego se canjee** (Ayme, 18-12); la Pokédex pasa a ser la meta del juego. «Un jefe capturado registra la carta normal» queda por decidir con (c). |
| 4 | Tutorial y comunicación | CAMBIA | El primer combate ya no es un salvaje con captura y la mochila ya no gira en torno a Pokéballs. Se reescribe cuando se cierren inicio y primeros sobres (duda b). |
| 5, 6 | Cambios en otros documentos y preguntas | CAMBIA | Quedan desfasados; se sustituyen por las listas de la serie nueva. |

## 4. Choques y avisos (sin resolver aquí)

- **Mapa y salvajes (Programación y Arte).** Hay nodos pensados para salvajes: bifurcaciones Pidgey/Rattata, Weedle/Caterpie y Spearow/Nidoran♂, salvajes opcionales de las Rutas 2 norte, 3 y 4, la galería del Monte Moon (Paras) y el nodo opcional de Zubat/Geodude. Hay que decidir qué los sustituye. No lo toco. **CERRADO (Ayme, 18-12):** los nodos de salvaje se sustituyen por combates contra entrenadores; la recompensa podrá ser dinero o sobres. Falta definir cuántos, dónde y qué paga cada uno, cuando estén hechas las cartas.
- **PS entre combates.** D-20 se contradice: §4 «Reglas del recorrido» y §10.2 dicen que los PS **se restauran** entre combates; §4 «Partida de campaña» dice que el daño **se arrastra** (22-11). Es la duda (d) de Ayme. **18-12:** no queda definido y se volverá a valorar.
- **Conservar el % de vida al evolucionar.** Con la XP se evoluciona la misma carta, así que la regla se mantiene y no hay choque.
- **Piedra Luna.** D-20 dice una sola, que se coge sola en el Monte Moon y no se repone. Una piedra se gasta por evolución, y una sola no basta (Ayme ya lo dijo el 28-11). **CERRADO (Ayme, 18-12):** la Piedra Luna se podrá comprar en la tienda u obtener en sobres. Falta el precio y en qué sobres.
- **Escala de PS.** Con la escala de 400 (Bulbasaur 140, Venusaur ex 310), la Poción de 20 PS y los −10 de Gruñido de D-20 se quedan cortos. Lo de las cartas es de Diseño de cartas; la Poción y los objetos, de Campaña. **Ayme (18-12):** hay que definir valores nuevos para las pociones (punto 5).
- **Puntos (aviso a Negocio, sin tocar).** Los topes por hito incluyen «salvaje 100» y la tienda de puntos sigue; ninguna idea de la campaña de sobres roza la monetización por ahora.
- **Fuente de verdad.** `flujo-de-trabajo.md` y `contexto-para-nuevos.md` dicen que «D-20 §10 es la fuente de verdad del modo campaña». Con la serie nueva eso deja de ser cierto para economía, sobres y evolución. Lo cambia Dirección.

## 5. Estructura propuesta de `docs/campana/`

Un documento por tema. Cada uno lleva su registro de decisiones al final (CERRADO con fecha) para que Dirección lo vuelque.

| Archivo | Contenido | Sale de |
|---|---|---|
| `00-orden-de-D-20-y-D-21.md` | Este documento. | — |
| `01-vision-general.md` | Qué es la campaña, bucle de juego, meta (Pokédex) y qué la separa de las incursiones. | D-20 §1, §7 |
| `02-economia.md` | Dinero, curva por tramo, precios, revanchas, reparto del gasto. | D-20 §5, §10.6; D-21 §1.1, §2.5 |
| `03-sobres.md` | Sobres por ruta, tamaño, probabilidades, garantía cada X sobres, fuentes automáticas. | nuevo |
| `04-xp-y-evolucion.md` | Canje de cartas por XP, costes de evolución, líneas especiales, piedras, medallas mínimas. | D-20 §2.1, §10.6, §10.11 |
| `05-objetos.md` | Lista de objetos, efectos (revisados en el juego real), Pokéballs, bolsa de combate. | D-20 §3.2, §10.6 |
| `06-ex.md` | 84 ex: precio y obtención de la piedra, medallas, 28 Básicos, 40 Fase 1 y 16 Fase 2. | D-20 §2.1, §10.11; D-21 §2.5 |
| `07-progresion.md` | Sobres y combates hasta cada medalla; simulación de ritmo. | nuevo |
| `08-pokedex.md` | «Mis cartas» como meta: cuándo se registra una carta, estados. | D-21 §3 |

**Se queda en D-20** (con una nota de cabecera que remita a la serie): combate (§3), interfaz, mapa y jefes (§4), registro 10.2, 10.3, 10.4, 10.5, 10.7, 10.8, §11 y §12. **Pasa a la serie nueva** lo de economía, captura y XP (§2.1, §4 «Partida de campaña», 10.6 y 10.11) y lo de D-21 que toca a la campaña.

## 6. Cerrado / Por decidir

**Cerrado (Ayme, 18-12-2026):** el giro de §1 completo; se mantiene la evolución anterior (XP, medallas, piedras) y la XP se consigue con cartas, no con dinero; la XP de combate desaparece; los salvajes se sustituyen por entrenadores; completar la Pokédex es haber tenido una carta de cada Pokémon; la curva de dinero (1.000 de salida, 2.060 en el tramo 1, +150 por tramo, 21.680); la piedra ex se compra con dinero; la Piedra Luna se compra en la tienda o sale de sobres; se mantienen las medallas mínimas; la monetización no se toca; cantidades fijas, sin «doblar» ni «la mitad».

**Por decidir (Ayme):**

1. Si este orden es correcto, y quién pasa a Dirección el cambio de «fuente de verdad».
2. Cuántos entrenadores hay por ruta, qué pagan y cuándo el premio es un sobre (tras crear las cartas).
3. Las dudas (a) combate, (b) inicio, (c) qué reciben los jefes y (e) combates por ruta.
4. Los PS entre combates (arrastrar o restaurar).
5. Los valores de XP de cada carta al canjearla, los precios (sobres, copia suelta, piedras, Piedra Lunar), los valores de las pociones y las revanchas.
6. Si se puede canjear la única copia que se tiene de una carta (propuesta: sí, con aviso).
