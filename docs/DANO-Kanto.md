# Daño de los ataques de Kanto

Documento vigente del daño de las cartas normales (001–123). Decisiones de Ayme, 12-12-2026. Todavía **no está volcado a las cartas publicadas ni al motor**.

## Fórmula

`Daño = redondear a decenas( k × √(ofensiva × potencia × golpes) )`, con **k = 1,1** (antes 1,2; cambiada el 13-12-2026).

- **Ofensiva:** Ataque + Ataque Esp. base de la especie (columna «Stats ofensivas» de `CARTAS-Kanto-tipos-PS.csv`).
- **Potencia:** la del juego en Ultrasol/Ultraluna (7.ª generación), no la de Rojo Fuego/Verde Hoja.
- **Golpes:** 2 en Doble Ataque, Doble Golpe, Doble Patada y Huesomerang; 3 (media de 2 a 5) en Ataque Furia, Bombardeo, Doblebofetón, Carámbano y Puño Cometa; 1 en el resto.
- **Sin «doblar» ni «la mitad» en el texto de las cartas (13-12-2026):** se escriben cantidades fijas («X puntos de daño más»). Desenrollar hace 60 más por cada uso consecutivo. Cuchillada de Sandslash: 110+, +60.
- **Varios golpes (13-12-2026):** cada golpe cuenta como un daño aparte, así que activa cada vez los efectos al recibir daño (p. ej. Punto Tóxico). Doble Patada: 40 + 40. La debilidad, la resistencia y los modificadores de ±10 se aplican en cada golpe (decidido por Ayme). Vale también para Ataque Furia: cada cara es un golpe.
- **Apresado** (Constricción, Bucle Arena, Giro Fuego): el Pokémon no puede usar «Cambiar» y en cada chequeo Pokémon recibe 10 puntos de daño. Al final de cada turno del rival de quien lo apresó se lanza una moneda: si sale cara, se libera. Al final de su tercer turno se libera siempre. La carta solo dice «El Pokémon Defensor pasa a estar Apresado.» (13-12-2026).
- **Varios golpes o daño variable (13-12-2026):** son cosas distintas. Varios golpes (Ataque Furia, Doblebofetón, Doble Patada…): daño fijo por golpe, las monedas deciden cuántos golpes y los modificadores se aplican en cada uno. Daño variable (Magnitud, Psicoonda): un solo golpe, las monedas deciden cuánto daño, con un mínimo, y los modificadores se aplican una vez. Baremo por decidir.
- **Sin mínimo por golpe:** Cada golpe de un ataque que hace daño aplica por separado la debilidad, la resistencia y los modificadores, y puede quedarse en 0: no hay mínimo. Si no llega el daño, toca cambiar de Pokémon o usar otro ataque (13-12-2026).
- **Ataque Furia (13-12-2026):** tres monedas; cada cara es un golpe (daño de la carta = un golpe × caras). Con cero caras, daño máximo: 5 golpes.
- **Ataques de estado:** 0 de daño, solo efecto.
- **Daño fijo:** Bomba Sónica hace 30 (Magnemite y Voltorb). En el juego son 20 PS; se propuso además no aplicarle debilidad ni resistencia (por confirmar).
- **Bola Voltio:** potencia base 40 (80 de daño en Electrode); +20 de potencia por cada punto de retirada que el rival supere a la del usuario (con Electrode, retirada 0: 80 / 100 / 110 / 130 de daño contra retirada 0 / 1 / 2 / 3). Coste 1.
- **Canto Helado:** solo daño (potencia 40). No hay prioridad de turnos.

El coste de energía es propio de cada ataque y no entra en la fórmula. La precisión, los turnos de carga y las desventajas del usuario tampoco.

Debilidad (×2), resistencia (−30) y PS (escala de 400): ver `RESISTENCIAS-Kanto.md` y `CARTAS-Kanto-tipos-PS.csv`.

## Coste de energía

Columna «Coste» de `ATAQUES-Kanto.csv`. Los ataques de daño cuestan **1 como mínimo**, según la potencia (contando todos los golpes):

| Coste | Potencia |
|---|---|
| 1 | hasta 45 |
| 2 | 50–75 |
| 3 | 80–95 |
| 4 | 100–125 |
| 5 | 130 o más |

**Coste 0** solo para los movimientos que suben la velocidad, que aquí recuperan energía (Agilidad, Pulimento). Excepción: Bomba Sónica 1. Los ataques que hacen daño **no suman energía por su efecto** (13-12-2026): el efecto ya va descontado en su potencia y el coste sale solo de la tabla.

## Movimientos que mejoran al propio Pokémon

Cuestan **1 energía por cada 10 puntos** que mejoran (más daño hecho o menos recibido). Cada nivel del juego vale 10; Ataque y Ataque Esp. cuentan como un único daño. Se acumulan sobre el Pokémon Activo con un **tope de 40 puntos**.

- Coste 1: Desarrollo, Fortaleza, Refugio, Rizo Defensa y Rompecoraza (+20 de daño, recibe 10 más: mejora neta de 10).
- Coste 2: Danza Espada, Barrera, Danza Aleteo.
- Barrera (Mr. Mime): coste 2, recibe 20 menos mientras siga activo, se acumula hasta 40.
- Coste 0: Agilidad y Pulimento **recuperan 2 energías**.

## Coste de los estados

| Efecto | Con moneda | Asegurado |
|---|---|---|
| Dormido | 1 | 2 |
| Paralizado (2 turnos) | 2 | 3 |
| Confundido | 1 | 2 |
| Envenenado | 1 | 2 |
| Quemado | 1 | 2 |

Pesadilla 2 (50 por chequeo mientras esté Dormido), Drenadoras 2 (drena 10 por turno), Púas Tóxicas 3 (envenena al entrar en combate). El daño de los estados **no cambia** respecto al CORE.

Los costes de estado son de ataques que solo aplican el estado; los que además hacen daño se valoran en conjunto.

## Movimientos que bajan estadísticas al rival

Misma regla que las mejoras propias: **1 energía por cada 10 puntos**, con tope de 40.

- Coste 1: Gruñido (el Defensor hace 10 menos) y Látigo (el Defensor recibe 10 más).
- Coste 2: Danza Pluma y Onda Anómala (el Defensor hace 20 menos).

Cara Susto y Disparo Demora (bajan velocidad) cuestan 2 y el rival **pierde 2 energías**.

## Movimientos que bajan la precisión

Ataque Arena, Kinético y Pantallahumo: coste 2. En sus **2 próximos ataques**, el rival lanza una moneda y con cruz falla.

## Curación

Cantidades fijas, no la mitad de los PS máximos.

- Luz Lunar: cura 150 PS, coste 3. Amortiguador: cura 150 PS, coste 3.
- Acua Aro: cura 20 PS por turno mientras siga activo, coste 2.

## Protección y cambio

- Protección (3): anula el próximo ataque del rival sobre el Activo. No se puede usar dos turnos seguidos.
- Vasta Guardia (3): como Protección, cubriendo también la Banca.
- Pantalla Luz (3): todo el equipo recibe 20 menos durante 3 turnos.
- Remolino y Rugido (2): el rival cambia de Pokémon y elige cuál entra.
- Teletransporte (0): cambia de Pokémon sin pagar retirada. Excepción a la regla de que solo cuesta 0 lo que recupera energía.

## Otros

- Danza Lluvia (2): durante 3 turnos, los ataques de Agua hacen 20 más y los de Fuego 20 menos, en ambos equipos.
- Rencor (1): el rival pierde 1 energía.
- Trampa Rocas (3): permanente, como Púas Tóxicas; cada rival que entra en combate recibe 30 de daño.

## Ataques de daño con contrapartida

Bajan 1 energía respecto a su baremo (2 si el Pokémon se debilita).

| Ataque | Contrapartida | Coste |
|---|---|---|
| Explosión, Autodestrucción | El usuario se debilita | 3 |
| Rayo Solar | Carga un turno y pega al siguiente | 3 |
| Patada Salto Alta | Moneda: con cruz falla y el usuario recibe 50 | 3 (baja 2) |
| Machada | El usuario pierde 1 energía después | 3 |
| Sumisión | El usuario recibe 30 | 2 |

## Ataques de daño que curan

Curan una cantidad fija (en este TCG no se usa «la mitad»): Absorber 30, Megaagotar 50, Gigadrenado 70, Chupavidas y Puño Drenaje 60.

## Ataques de daño que causan estados

Según la probabilidad del juego:

- 10–20 % (Ascuas, Lanzallamas, Onda Ígnea, Rueda Fuego, Impactrueno, Rayo, Confusión, Hidropulso, Doble Ataque): solo daño, mismo coste.
- 30–40 % (Bomba Lodo, Puya Nociva, Picotazo Veneno, Polución): moneda, con cara aplica el estado. Chispa (parálisis): dos monedas, ambas cara; sin energía extra.
- 100 % con poca precisión (Infierno, Puño Dinámico): moneda, con cara daño y estado, con cruz falla; mismo coste.

## Resto de ataques de daño con efecto

- Críticos altos: conservan el efecto. «Lanza 2 monedas. Si ambas salen cara, este ataque hace X puntos de daño más», con X = la mitad del daño base, redondeada a decenas (×1,5). Aprobado en Cuchillada (130+, +70) el 13-12-2026; en Hoja Afilada, Golpe Kárate, Tajo Cruzado y Tajo Umbrío, por confirmar carta a carta.
- Día de Pago (Meowth, Persian): 50 de dinero (antes 10), una vez por combate. En la carta, la moneda se escribe 🪙 (icono de la app: `app/assets/campana/ui/icono_dinero.svg`).
- Triataque (Dugtrio, Magneton, Dodrio): conserva los estados (13-12-2026). Tres monedas: tres caras, Paralizado; tres cruces, Quemado.
- Hidropulso (Wartortle): conserva la confusión con dos monedas (13-12-2026).
- Doble Ataque (Beedrill): conserva el veneno con dos monedas (13-12-2026). Enjambre usa el mismo criterio que las habilidades de los iniciales (umbral: un tercio de los PS de la carta, redondeado a la decena): 60 PS o menos, +40.
- Ataques en área (13-12-2026): en los juegos, si alcanzan a varios rivales hacen el 75 % del daño. En Incursiones el Activo recibe ese 75 % y un Pokémon de la Banca, la mitad de esa cifra (redondeado a decenas; no se aplica Debilidad ni Resistencia en Banca). Son ataques en área: Hoja Afilada, Burbuja, Onda Ígnea, Ácido, Ciclón, Rapidez, Brillo Mágico, Hipervoz, Explosión, Autodestrucción. En Explosión y Autodestrucción no se daña al equipo propio.
- Solo daño, mismo coste: los que no fallan, bajadas de estadísticas del 10–20 %, Tornado, Velocidad Extrema y Día de Pago.
- Sin energía extra: Bofetón Lodo (el rival lanza moneda en su próximo ataque), Tumba Rocas (el rival pierde 1 energía), Constricción, Giro Fuego y Bucle Arena (dejan Apresado), Cargatóxica, Infortunio y Salmuera (doble daño si se cumple su condición).
- Monedas y porcentajes (13-12-2026): las monedas se acercan al porcentaje del juego. Solo en Envenenado y Quemado se redondea hacia arriba (30 %: una moneda).
- Retroceso (13-12-2026): el Defensor no puede atacar durante el próximo turno del rival, como una parálisis de un turno. Las monedas se acercan al porcentaje del juego, todas tienen que salir cara: 10 %, tres monedas (Hipercolmillo, Hueso Palo); 20–30 %, dos monedas (Ciclón, Cabezazo Zen, Mordisco, Tajo Aéreo, Pisotón, Patada Giro).
- Persecución (13-12-2026): si el rival cambió su Pokémon Activo en su último turno, el ataque dobla el daño contra el que acaba de entrar.
- Desenrollar, mismo coste: empieza en 60 y hace 60 más por cada vez consecutiva que se use.

Tipos de los ataques de Hada y Acero: Brillo Mágico y Luz Lunar son Psíquico; Garra Metal es Incoloro.

## Cómo se revisan las cartas (13-12-2026)

- Propuesta por línea evolutiva; no se guarda nada hasta que Ayme la apruebe.
- Ningún efecto se quita sin avisar antes.
- Se pueden proponer ataques nuevos, con la redacción de las plantillas de texto.

## Umbrales de PS

- Agallas (Machamp): +70 con una condición especial (en el juego, Ataque +50 %) (13-12-2026).

- Absorbe Agua (Poliwrath): cura 60, 1/4 de sus PS máximos como en el juego (13-12-2026).

- Habilidades de los iniciales (Espesura, Mar Llamas, Torrente): +40 de daño cuando a los PS les queda un tercio o menos, redondeado a la decena (decidido el 15-12-2026): Espesura 80 PS (Venusaur, 230), Mar Llamas 70 PS (Charizard, 210), Torrente 80 PS (Blastoise, 250) y Enjambre 60 PS (Beedrill, 160).
- Rivalidad (Nidoking): +50 contra Pokémon de Fase 2 y Pokémon ex (antes: +20 solo contra Fase 2).
- Salmuera: doble daño si al Defensor le quedan 100 PS o menos.

## Tablas

- `ATAQUES-Kanto.csv`: los 139 ataques con tipo, categoría, potencia, precisión, efecto en el juego (resumido) y cartas que los usan.
- `DANO-Kanto.csv`: el daño de cada ataque en cada carta (221 filas).

Las hojas de Claude desde las que salen calculan con fórmulas; estos CSV son una copia de los valores a 13-12-2026.

## Pendiente

- Vileplume ex: añadir Danza Pétalo (3) 170, «Este Pokémon pasa a estar Confundido.» La normal se queda con un solo ataque.
1. Excepciones de coste por efecto en ataques de daño: definidas; falta simularlas.
2. Adaptar el resto de efectos al juego de cartas.
3. Ataques de las cartas ex.
4. Simulaciones de combate.
5. Actualizar las cartas publicadas y el CORE.
