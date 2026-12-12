# Balance de Kanto (PS y daño) · PROVISIONAL

> **Histórico.** Las fórmulas de PS y daño y la k de este documento quedaron sustituidas el 12-12-2026. Lo vigente está en `DANO-Kanto.md` (daño) y `CARTAS-Kanto-tipos-PS.csv` (PS).

Documento paralelo al `CORE-Kanto.html` (misma rama, `core/kanto-creacion-cartas`). Aquí se trabaja el balance de vida y de daño a partir de las estadísticas base. **Nada de esto está decidido ni se ha volcado al CORE**; las cartas publicadas no se tocan salvo orden de Ayme. Fecha: 11-12-2026.

Datos: estadísticas base actuales de [pokemondb](https://pokemondb.net/pokedex/all) (no son las de la 1.ª generación), 151 especies.

## 1. Vida (PS de carta)

Fórmula propuesta por Ayme (interpolación lineal):

- `suma = PS + Defensa + Defensa Esp.` (base del Pokémon).
- El valor más alto de las 151 especies se refleja en **160 PS** de carta y el más bajo en **30 PS**.
- `PS = 30 + (suma − 80) / (360 − 80) × 130`, redondeado a decenas.
- Mínimo: Diglett (80). Máximo: Chansey (360). Siguientes: Snorlax 335, Articuno 315, Lapras 305.

## 2. Daño de referencia

Ayme fija el rango de daño en **10–200**. Sin Velocidad.

- `ofensiva = Ataque + Ataque Esp.` (base).
- `daño ref. = 10 + (ofensiva − 25) / (264 − 25) × 190`, redondeado a decenas.
- Mínimo: Magikarp (25). Máximo: Mewtwo (264). Siguientes: Dragonite 234, Moltres 225.
- Es un daño máximo de referencia por carta. Los efectos, el coste y los ataques de sacrificio (Autodestrucción, Explosión) lo ajustan.

## 3. Lo observado (cartas 001–123)

- Media de PS de las cartas actuales: 92. Con la fórmula: 81.
- Las Fase 2 finales bajan 20–40 PS (Venusaur 150 → 110, Nidoqueen 150 → 110) y se acercan a las Fase 1 finales. Se pierde el escalón entre etapas.
- Las Fase 1 intermedias son las más castigadas (media 97 → 70). Kadabra y Haunter quedarían en 60.
- Chansey fija el máximo y comprime al resto; los Básicos sin evolución (Chansey, Kangaskhan) acabarían por encima de las Fase 2.
- Con la fórmula, ninguna línea evolutiva pierde PS al evolucionar (revisar empates tras redondear).
- La ofensiva (sin Velocidad) conserva el orden por etapas (Fase 2 ≈ 60–70 %, Fase 1 ≈ 44–62 %, Básicos ≈ 24–54 %), pero el daño actual de las cartas no sigue el índice (Venusaur 140 frente a Charizard 100 con índices parecidos).

## 4. Pendiente de decidir

- Si se añade un tramo por etapa a los PS para que Fase 2 > Fase 1 > Básico.
- Si Chansey se queda como máximo o se usa otra referencia.
- Cómo se ajusta el daño por coste de energía y efectos.
- Qué cartas publicadas se reajustan (incidencia abierta de PS en el CORE).

## 5. Tabla completa (provisional)

PS: suma, valor exacto, redondeado y carta actual. Daño: ofensiva, valor exacto y redondeado.

| Nº | Pokémon | Suma | PS exacto | PS fórmula | PS carta | Atq+AtE | Daño exacto | Daño ref. |
|---|---|---|---|---|---|---|---|---|
| 001 | Bulbasaur | 159 | 67 | 70 | 90 | 114 | 81 | 80 |
| 002 | Ivysaur | 203 | 87 | 90 | 110 | 142 | 103 | 100 |
| 003 | Venusaur | 263 | 115 | 110 | 150 | 182 | 135 | 130 |
| 004 | Charmander | 132 | 54 | 50 | 70 | 112 | 79 | 80 |
| 005 | Charmeleon | 181 | 77 | 80 | 100 | 144 | 105 | 100 |
| 006 | Charizard | 241 | 105 | 100 | 130 | 193 | 144 | 140 |
| 007 | Squirtle | 173 | 73 | 70 | 80 | 98 | 68 | 70 |
| 008 | Wartortle | 219 | 95 | 90 | 110 | 128 | 92 | 90 |
| 009 | Blastoise | 284 | 125 | 120 | 140 | 168 | 124 | 120 |
| 010 | Caterpie | 100 | 39 | 40 | 50 | 50 | 30 | 30 |
| 011 | Metapod | 130 | 53 | 50 | 80 | 45 | 26 | 30 |
| 012 | Butterfree | 190 | 81 | 80 | 100 | 135 | 97 | 100 |
| 013 | Weedle | 90 | 35 | 30 | 50 | 55 | 34 | 30 |
| 014 | Kakuna | 120 | 49 | 50 | 70 | 50 | 30 | 30 |
| 015 | Beedrill | 185 | 79 | 80 | 110 | 135 | 97 | 100 |
| 016 | Pidgey | 115 | 46 | 50 | 60 | 80 | 54 | 50 |
| 017 | Pidgeotto | 168 | 71 | 70 | 90 | 110 | 78 | 80 |
| 018 | Pidgeot | 228 | 99 | 100 | 130 | 150 | 109 | 110 |
| 019 | Rattata | 100 | 39 | 40 | 60 | 81 | 55 | 50 |
| 020 | Raticate | 185 | 79 | 80 | 100 | 131 | 94 | 90 |
| 021 | Spearow | 101 | 40 | 40 | 60 | 91 | 62 | 60 |
| 022 | Fearow | 191 | 82 | 80 | 110 | 151 | 110 | 110 |
| 023 | Ekans | 133 | 55 | 50 | 60 | 100 | 70 | 70 |
| 024 | Arbok | 208 | 89 | 90 | 110 | 160 | 117 | 120 |
| 025 | Pikachu | 125 | 51 | 50 | 60 | 105 | 74 | 70 |
| 026 | Raichu | 195 | 83 | 80 | 100 | 180 | 133 | 130 |
| 027 | Sandshrew | 165 | 69 | 70 | 70 | 95 | 66 | 70 |
| 028 | Sandslash | 240 | 104 | 100 | 120 | 145 | 105 | 110 |
| 029 | Nidoran ♀ | 147 | 61 | 60 | 60 | 87 | 59 | 60 |
| 030 | Nidorina | 192 | 82 | 80 | 110 | 117 | 83 | 80 |
| 031 | Nidoqueen | 262 | 114 | 110 | 150 | 167 | 123 | 120 |
| 032 | Nidoran ♂ | 126 | 51 | 50 | 60 | 97 | 67 | 70 |
| 033 | Nidorino | 173 | 73 | 70 | 100 | 127 | 91 | 90 |
| 034 | Nidoking | 233 | 101 | 100 | 130 | 187 | 139 | 140 |
| 035 | Clefairy | 183 | 78 | 80 | 60 | 105 | 74 | 70 |
| 036 | Clefable | 258 | 113 | 110 | 130 | 165 | 121 | 120 |
| 037 | Vulpix | 143 | 59 | 60 | 60 | 91 | 62 | 60 |
| 038 | Ninetales | 248 | 108 | 110 | 100 | 157 | 115 | 110 |
| 039 | Jigglypuff | 160 | 67 | 70 | 70 | 90 | 62 | 60 |
| 040 | Wigglytuff | 235 | 102 | 100 | 120 | 155 | 113 | 110 |
| 041 | Zubat | 115 | 46 | 50 | 60 | 75 | 50 | 50 |
| 042 | Golbat | 220 | 95 | 100 | 100 | 145 | 105 | 110 |
| 043 | Oddish | 165 | 69 | 70 | 60 | 125 | 89 | 90 |
| 044 | Gloom | 205 | 88 | 90 | 90 | 150 | 109 | 110 |
| 045 | Vileplume | 250 | 109 | 110 | 130 | 190 | 141 | 140 |
| 046 | Paras | 145 | 60 | 60 | 50 | 115 | 82 | 80 |
| 047 | Parasect | 220 | 95 | 100 | 100 | 155 | 113 | 110 |
| 048 | Venonat | 165 | 69 | 70 | 70 | 95 | 66 | 70 |
| 049 | Venomoth | 205 | 88 | 90 | 100 | 155 | 113 | 110 |
| 050 | Diglett | 80 | 30 | 30 | 50 | 90 | 62 | 60 |
| 051 | Dugtrio | 155 | 65 | 60 | 80 | 150 | 109 | 110 |
| 052 | Meowth | 115 | 46 | 50 | 60 | 85 | 58 | 60 |
| 053 | Persian | 190 | 81 | 80 | 90 | 135 | 97 | 100 |
| 054 | Psyduck | 148 | 62 | 60 | 80 | 117 | 83 | 80 |
| 055 | Golduck | 238 | 103 | 100 | 110 | 177 | 131 | 130 |
| 056 | Mankey | 120 | 49 | 50 | 70 | 115 | 82 | 80 |
| 057 | Primeape | 195 | 83 | 80 | 110 | 165 | 121 | 120 |
| 058 | Growlithe | 150 | 62 | 60 | 70 | 140 | 101 | 100 |
| 059 | Arcanine | 250 | 109 | 110 | 120 | 210 | 157 | 160 |
| 060 | Poliwag | 120 | 49 | 50 | 60 | 90 | 62 | 60 |
| 061 | Poliwhirl | 180 | 76 | 80 | 100 | 115 | 82 | 80 |
| 062 | Poliwrath | 275 | 121 | 120 | 140 | 165 | 121 | 120 |
| 063 | Abra | 95 | 37 | 40 | 50 | 125 | 89 | 90 |
| 064 | Kadabra | 140 | 58 | 60 | 90 | 155 | 113 | 110 |
| 065 | Alakazam | 195 | 83 | 80 | 120 | 185 | 137 | 140 |
| 066 | Machop | 155 | 65 | 60 | 70 | 115 | 82 | 80 |
| 067 | Machoke | 210 | 90 | 90 | 120 | 150 | 109 | 110 |
| 068 | Machamp | 255 | 111 | 110 | 150 | 195 | 145 | 150 |
| 069 | Bellsprout | 115 | 46 | 50 | 50 | 145 | 105 | 110 |
| 070 | Weepinbell | 160 | 67 | 70 | 100 | 175 | 129 | 130 |
| 071 | Victreebel | 215 | 93 | 90 | 130 | 205 | 153 | 150 |
| 072 | Tentacool | 175 | 74 | 70 | 50 | 90 | 62 | 60 |
| 073 | Tentacruel | 265 | 116 | 120 | 110 | 150 | 109 | 110 |
| 074 | Geodude | 170 | 72 | 70 | 80 | 110 | 78 | 80 |
| 075 | Graveler | 215 | 93 | 90 | 120 | 140 | 101 | 100 |
| 076 | Golem | 275 | 121 | 120 | 150 | 175 | 129 | 130 |
| 077 | Ponyta | 170 | 72 | 70 | 60 | 150 | 109 | 110 |
| 078 | Rapidash | 215 | 93 | 90 | 110 | 180 | 133 | 130 |
| 079 | Slowpoke | 195 | 83 | 80 | 80 | 105 | 74 | 70 |
| 080 | Slowbro | 285 | 125 | 130 | 120 | 175 | 129 | 130 |
| 081 | Magnemite | 150 | 62 | 60 | 60 | 130 | 93 | 90 |
| 082 | Magneton | 215 | 93 | 90 | 100 | 180 | 133 | 130 |
| 083 | Farfetch’d | 169 | 71 | 70 | 90 | 148 | 108 | 110 |
| 084 | Doduo | 115 | 46 | 50 | 60 | 120 | 86 | 90 |
| 085 | Dodrio | 190 | 81 | 80 | 110 | 170 | 125 | 130 |
| 086 | Seel | 190 | 81 | 80 | 80 | 90 | 62 | 60 |
| 087 | Dewgong | 265 | 116 | 120 | 120 | 140 | 101 | 100 |
| 088 | Grimer | 180 | 76 | 80 | 80 | 120 | 86 | 90 |
| 089 | Muk | 280 | 123 | 120 | 130 | 170 | 125 | 130 |
| 090 | Shellder | 155 | 65 | 60 | 60 | 110 | 78 | 80 |
| 091 | Cloyster | 275 | 121 | 120 | 120 | 180 | 133 | 130 |
| 092 | Gastly | 95 | 37 | 40 | 50 | 135 | 97 | 100 |
| 093 | Haunter | 145 | 60 | 60 | 80 | 165 | 121 | 120 |
| 094 | Gengar | 195 | 83 | 80 | 120 | 195 | 145 | 150 |
| 095 | Onix | 240 | 104 | 100 | 110 | 75 | 50 | 50 |
| 096 | Drowzee | 195 | 83 | 80 | 70 | 91 | 62 | 60 |
| 097 | Hypno | 270 | 118 | 120 | 100 | 146 | 106 | 110 |
| 098 | Krabby | 145 | 60 | 60 | 70 | 130 | 93 | 90 |
| 099 | Kingler | 220 | 95 | 100 | 120 | 180 | 133 | 130 |
| 100 | Voltorb | 145 | 60 | 60 | 60 | 85 | 58 | 60 |
| 101 | Electrode | 210 | 90 | 90 | 100 | 130 | 93 | 90 |
| 102 | Exeggcute | 185 | 79 | 80 | 60 | 100 | 70 | 70 |
| 103 | Exeggutor | 255 | 111 | 110 | 120 | 220 | 165 | 170 |
| 104 | Cubone | 195 | 83 | 80 | 60 | 90 | 62 | 60 |
| 105 | Marowak | 250 | 109 | 110 | 110 | 130 | 93 | 90 |
| 106 | Hitmonlee | 213 | 92 | 90 | 90 | 155 | 113 | 110 |
| 107 | Hitmonchan | 239 | 104 | 100 | 90 | 140 | 101 | 100 |
| 108 | Lickitung | 240 | 104 | 100 | 110 | 115 | 82 | 80 |
| 109 | Koffing | 180 | 76 | 80 | 70 | 125 | 89 | 90 |
| 110 | Weezing | 255 | 111 | 110 | 120 | 175 | 129 | 130 |
| 111 | Rhyhorn | 205 | 88 | 90 | 80 | 115 | 82 | 80 |
| 112 | Rhydon | 270 | 118 | 120 | 130 | 175 | 129 | 130 |
| 113 | Chansey | 360 | 160 | 160 | 120 | 40 | 22 | 20 |
| 114 | Tangela | 220 | 95 | 100 | 100 | 155 | 113 | 110 |
| 115 | Kangaskhan | 265 | 116 | 120 | 120 | 135 | 97 | 100 |
| 116 | Horsea | 125 | 51 | 50 | 50 | 110 | 78 | 80 |
| 117 | Seadra | 195 | 83 | 80 | 90 | 160 | 117 | 120 |
| 118 | Goldeen | 155 | 65 | 60 | 60 | 102 | 71 | 70 |
| 119 | Seaking | 225 | 97 | 100 | 100 | 157 | 115 | 110 |
| 120 | Staryu | 140 | 58 | 60 | 60 | 115 | 82 | 80 |
| 121 | Starmie | 230 | 100 | 100 | 110 | 175 | 129 | 130 |
| 122 | Mr. Mime | 225 | 97 | 100 | 90 | 145 | 105 | 110 |
| 123 | Scyther | 205 | 88 | 90 | 90 | 165 | 121 | 120 |
| 124 | Jynx | 195 | 83 | 80 | — | 165 | 121 | 120 |
| 125 | Electabuzz | 207 | 89 | 90 | — | 178 | 132 | 130 |
| 126 | Magmar | 207 | 89 | 90 | — | 195 | 145 | 150 |
| 127 | Pinsir | 235 | 102 | 100 | — | 180 | 133 | 130 |
| 128 | Tauros | 240 | 104 | 100 | — | 140 | 101 | 100 |
| 129 | Magikarp | 95 | 37 | 40 | — | 25 | 10 | 10 |
| 130 | Gyarados | 274 | 120 | 120 | — | 185 | 137 | 140 |
| 131 | Lapras | 305 | 134 | 130 | — | 170 | 125 | 130 |
| 132 | Ditto | 144 | 60 | 60 | — | 96 | 66 | 70 |
| 133 | Eevee | 170 | 72 | 70 | — | 100 | 70 | 70 |
| 134 | Vaporeon | 285 | 125 | 130 | — | 175 | 129 | 130 |
| 135 | Jolteon | 220 | 95 | 100 | — | 175 | 129 | 130 |
| 136 | Flareon | 235 | 102 | 100 | — | 225 | 169 | 170 |
| 137 | Porygon | 210 | 90 | 90 | — | 145 | 105 | 110 |
| 138 | Omanyte | 190 | 81 | 80 | — | 130 | 93 | 90 |
| 139 | Omastar | 265 | 116 | 120 | — | 175 | 129 | 130 |
| 140 | Kabuto | 165 | 69 | 70 | — | 135 | 97 | 100 |
| 141 | Kabutops | 235 | 102 | 100 | — | 180 | 133 | 130 |
| 142 | Aerodactyl | 220 | 95 | 100 | — | 165 | 121 | 120 |
| 143 | Snorlax | 335 | 148 | 150 | — | 175 | 129 | 130 |
| 144 | Articuno | 315 | 139 | 140 | — | 180 | 133 | 130 |
| 145 | Zapdos | 265 | 116 | 120 | — | 215 | 161 | 160 |
| 146 | Moltres | 265 | 116 | 120 | — | 225 | 169 | 170 |
| 147 | Dratini | 136 | 56 | 60 | — | 114 | 81 | 80 |
| 148 | Dragonair | 196 | 84 | 80 | — | 154 | 113 | 110 |
| 149 | Dragonite | 286 | 126 | 130 | — | 234 | 176 | 180 |
| 150 | Mewtwo | 286 | 126 | 130 | — | 264 | 200 | 200 |
| 151 | Mew | 300 | 132 | 130 | — | 200 | 149 | 150 |

## 6. Potencia de los ataques (movimientos del juego, hasta la 7.ª generación)

Cada ataque de carta se asocia al movimiento del juego del mismo nombre en castellano. Potencia = la del movimiento; «golpes» = veces que golpea (2–5 golpes se cuentan como 3 de media). F = físico (usa Ataque), E = especial (usa Ataque Esp.). «Verif.» = comprobada en pokemondb; «memoria» = de memoria, sin verificar. Pokémon-dependencia: el valor de pokemondb es el actual; hay que confirmar que coincide con la 7.ª generación.

| Ataque de carta | Movimiento | Cat. | Potencia | Golpes | Verif. |
|---|---|---|---|---|---|
| Absorber | Absorb | E | 20 | 1 | sí |
| Acua Cola | Aqua Tail | F | 90 | 1 | sí |
| Agarre | Vise Grip | F | 55 | 1 | sí |
| Arañazo | Scratch | F | 40 | 1 | memoria |
| Ascuas | Ember | E | 40 | 1 | sí |
| Ataque Furia | Fury Attack | F | 15 | 3 | sí |
| Autodestrucción | Self-Destruct | F | 200 | 1 | memoria |
| Bofetón Lodo | Mud-Slap | E | 20 | 1 | memoria |
| Bola Sombra | Shadow Ball | E | 80 | 1 | memoria |
| Bola Voltio | Electro Ball | E | 60 | 1 | memoria |
| Bomba Huevo | Egg Bomb | F | 100 | 1 | sí |
| Bomba Lodo | Sludge Bomb | E | 90 | 1 | memoria |
| Bomba Sónica | Sonic Boom | E | 20 | 1 | memoria |
| Bombardeo | Barrage | F | 15 | 3 | sí |
| Brillo Mágico | Dazzling Gleam | E | 80 | 1 | sí |
| Bucle Arena | Sand Tomb | F | 35 | 1 | memoria |
| Burbuja | Bubble | E | 40 | 1 | sí |
| Cabezazo Zen | Zen Headbutt | F | 80 | 1 | memoria |
| Canto Helado | Icy Wind | E | 55 | 1 | sí |
| Cargatóxica | Venoshock | E | 65 | 1 | memoria |
| Carámbano | Icicle Spear | F | 25 | 3 | sí |
| Chispa | Spark | F | 65 | 1 | memoria |
| Chupavidas | Leech Life | F | 80 | 1 | memoria |
| Ciclón | Twister | E | 40 | 1 | sí |
| Confusión | Confusion | E | 50 | 1 | sí |
| Constricción | Bind | F | 15 | 1 | sí |
| Cornada | Horn Attack | F | 65 | 1 | sí |
| Cuchillada | Slash | F | 70 | 1 | memoria |
| Desenrollar | Rollout | F | 30 | 1 | memoria |
| Destructor | Pound | F | 40 | 1 | memoria |
| Doble Ataque | Twineedle | F | 25 | 2 | sí |
| Doble Golpe | Double Hit | F | 35 | 2 | memoria |
| Doble Patada | Double Kick | F | 30 | 2 | sí |
| Doblebofetón | Double Slap | F | 15 | 3 | sí |
| Día de Pago | Pay Day | F | 40 | 1 | memoria |
| Explosión | Explosion | F | 250 | 1 | sí |
| Garra Metal | Metal Claw | F | 50 | 1 | memoria |
| Gigadrenado | Giga Drain | E | 75 | 1 | sí |
| Giro Fuego | Fire Spin | E | 35 | 1 | sí |
| Golpe Kárate | Karate Chop | F | 50 | 1 | memoria |
| Hidrobomba | Hydro Pump | E | 110 | 1 | sí |
| Hidropulso | Water Pulse | E | 60 | 1 | memoria |
| Hipercolmillo | Hyper Fang | F | 80 | 1 | sí |
| Hipervoz | Hyper Voice | E | 90 | 1 | sí |
| Hoja Afilada | Razor Leaf | F | 55 | 1 | memoria |
| Hueso Palo | Bone Club | F | 65 | 1 | sí |
| Huesomerang | Bonemerang | F | 50 | 2 | sí |
| Impactrueno | Thunder Shock | E | 40 | 1 | memoria |
| Infierno | Inferno | E | 100 | 1 | sí |
| Infortunio | Hex | E | 65 | 1 | sí |
| Lanzallamas | Flamethrower | E | 90 | 1 | sí |
| Lanzarrocas | Rock Throw | F | 50 | 1 | sí |
| Lenguetazo | Lick | F | 30 | 1 | sí |
| Látigo Cepa | Vine Whip | F | 45 | 1 | sí |
| Megaagotar | Mega Drain | E | 40 | 1 | sí |
| Megacuerno | Megahorn | F | 120 | 1 | sí |
| Megapuño | Mega Punch | F | 80 | 1 | sí |
| Mordisco | Bite | F | 60 | 1 | sí |
| Onda Ígnea | Heat Wave | E | 95 | 1 | memoria |
| Patada Giro | Rolling Kick | F | 60 | 1 | sí |
| Patada Salto Alta | High Jump Kick | F | 130 | 1 | memoria |
| Persecución | Pursuit | F | 40 | 1 | sí |
| Pico Taladro | Drill Peck | F | 80 | 1 | sí |
| Picotazo | Peck | F | 35 | 1 | sí |
| Picotazo Veneno | Poison Sting | F | 15 | 1 | sí |
| Pisotón | Stomp | F | 65 | 1 | memoria |
| Pistola Agua | Water Gun | E | 40 | 1 | sí |
| Placaje | Tackle | F | 40 | 1 | sí |
| Polución | Smog | E | 30 | 1 | sí |
| Psíquico | Psychic | E | 90 | 1 | sí |
| Puya Nociva | Poison Jab | F | 80 | 1 | sí |
| Puño Dinámico | Dynamic Punch | F | 100 | 1 | sí |
| Puño Drenaje | Drain Punch | F | 75 | 1 | sí |
| Puño Sombra | Shadow Punch | F | 60 | 1 | memoria |
| Rapidez | Swift | E | 60 | 1 | sí |
| Rayo | Thunderbolt | E | 90 | 1 | sí |
| Rayo Burbuja | Bubble Beam | E | 65 | 1 | sí |
| Rayo Solar | Solar Beam | E | 120 | 1 | memoria |
| Remolino | Gust | E | 40 | 1 | memoria |
| Repetición | Wrap | F | 15 | 1 | sí |
| Rueda Fuego | Flame Wheel | F | 60 | 1 | sí |
| Salmuera | Brine | E | 65 | 1 | memoria |
| Sumisión | Submission | F | 80 | 1 | sí |
| Tajo Aéreo | Air Slash | E | 75 | 1 | sí |
| Tajo Cruzado | Cross Chop | F | 100 | 1 | sí |
| Tajo Umbrío | Night Slash | F | 70 | 1 | sí |
| Tiro Vital | Vital Throw | F | 70 | 1 | sí |
| Tornado | Gust | E | 40 | 1 | memoria |
| Triataque | Tri Attack | E | 80 | 1 | sí |
| Tumba Rocas | Rock Tomb | F | 60 | 1 | sí |
| Velocidad Extrema | Extreme Speed | F | 80 | 1 | sí |
| Ácido | Acid | E | 40 | 1 | sí |

**Sin equivalente claro o sin daño en el juego (no entran en el cálculo):** Machada (nombre propio de Rhydon), Remolino (en el juego es Whirlwind, sin daño), Bola Voltio (potencia variable; aquí se toma 60), Bomba Sónica (daño fijo de 20, se mantiene), Carámbano y Bombardeo y Ataque Furia (multigolpe, sin cifra en la carta).

## 7. Daño con la fórmula (provisional)

`daño = k × potencia × golpes × factor`, con `factor = (estadística − 5) / (154 − 5)`, la estadística es Ataque (físico) o Ataque Esp. (especial) y `k = 2.22` (Mewtwo con Psíquico = 200). Redondeado a decenas. **No hay tope.** El coste implícito (1–5 energías) sale del daño: ≤30 → 1, ≤60 → 2, ≤100 → 3, ≤140 → 4, más → 5 (provisional).

Resumen (150 ataques con cifra en carta): diferencia ≤10 en 70, entre 20 y 30 en 41 y ≥40 en 39. Coste implícito igual al actual en 61 de 155.

| Nº | Pokémon | Ataque | Coste | Daño carta | Cat. | Potencia×golpes | Estad. | Factor | Daño fórmula | Dif. | Coste implícito |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 001 | Bulbasaur | Látigo Cepa | 2 | 20 | F | 45 | 49 | 0.3 | 30 | +10 | 1 |
| 002 | Ivysaur | Hoja Afilada | 2 | 50 | F | 55 | 62 | 0.38 | 50 | +0 | 2 |
| 003 | Venusaur | Gigadrenado | 2 | 60 | E | 75 | 100 | 0.64 | 110 | +50 | 4 |
| 003 | Venusaur | Rayo Solar | 3 | 140 | E | 120 | 100 | 0.64 | 170 | +30 | 5 |
| 004 | Charmander | Ascuas | 2 | 30 | E | 40 | 60 | 0.37 | 30 | +0 | 1 |
| 005 | Charmeleon | Lanzallamas | 3 | 80 | E | 90 | 80 | 0.5 | 100 | +20 | 3 |
| 006 | Charizard | Cuchillada | 2 | 40+ | F | 70 | 84 | 0.53 | 80 | +40 | 3 |
| 006 | Charizard | Onda Ígnea | 3 | 100 | E | 95 | 109 | 0.7 | 150 | +50 | 5 |
| 007 | Squirtle | Burbuja | 2 | 20 | E | 40 | 50 | 0.3 | 30 | +10 | 1 |
| 008 | Wartortle | Hidropulso | 2 | 40 | E | 60 | 65 | 0.4 | 50 | +10 | 2 |
| 009 | Blastoise | Hidrobomba | 3 | 110 | E | 110 | 85 | 0.54 | 130 | +20 | 4 |
| 010 | Caterpie | Placaje | 1 | 20 | F | 40 | 30 | 0.17 | 10 | -10 | 1 |
| 011 | Metapod | Placaje | 1 | 20 | F | 40 | 20 | 0.1 | 10 | -10 | 1 |
| 012 | Butterfree | Confusión | 2 | 30 | E | 50 | 90 | 0.57 | 60 | +30 | 2 |
| 013 | Weedle | Picotazo Veneno | 2 | 10 | F | 15 | 35 | 0.2 | 10 | +0 | 1 |
| 014 | Kakuna | Picotazo Veneno | 2 | 10 | F | 15 | 25 | 0.13 | 0 | -10 | 1 |
| 015 | Beedrill | Doble Ataque | 2 | 50 | F | 50 | 90 | 0.57 | 60 | +10 | 2 |
| 016 | Pidgey | Tornado | 2 | 30 | E | 40 | 35 | 0.2 | 20 | -10 | 1 |
| 017 | Pidgeotto | Remolino | 1 | 20 | E | 40 | 50 | 0.3 | 30 | +10 | 1 |
| 018 | Pidgeot | Tajo Aéreo | 3 | 80 | E | 75 | 70 | 0.44 | 70 | -10 | 3 |
| 019 | Rattata | Hipercolmillo | 2 | 20 | F | 80 | 56 | 0.34 | 60 | +40 | 2 |
| 020 | Raticate | Persecución | 2 | 40+ | F | 40 | 81 | 0.51 | 50 | +10 | 2 |
| 021 | Spearow | Picotazo | 1 | 10 | F | 35 | 60 | 0.37 | 30 | +20 | 1 |
| 021 | Spearow | Ataque Furia | 2 | — | F | 45 | 60 | 0.37 | 40 |  | 2 |
| 022 | Fearow | Ataque Furia | 2 | — | F | 45 | 90 | 0.57 | 60 |  | 2 |
| 022 | Fearow | Pico Taladro | 3 | 90 | F | 80 | 90 | 0.57 | 100 | +10 | 3 |
| 023 | Ekans | Repetición | 2 | 10 | F | 15 | 60 | 0.37 | 10 | +0 | 1 |
| 023 | Ekans | Mordisco | 2 | 30 | F | 60 | 60 | 0.37 | 50 | +20 | 2 |
| 024 | Arbok | Puya Nociva | 3 | 70 | F | 80 | 95 | 0.6 | 110 | +40 | 4 |
| 025 | Pikachu | Impactrueno | 2 | 30 | E | 40 | 50 | 0.3 | 30 | +0 | 1 |
| 026 | Raichu | Rayo | 3 | 90 | E | 90 | 90 | 0.57 | 110 | +20 | 4 |
| 027 | Sandshrew | Desenrollar | 2 | 20× | F | 30 | 75 | 0.47 | 30 | +10 | 1 |
| 028 | Sandslash | Bucle Arena | 2 | 20 | F | 35 | 100 | 0.64 | 50 | +30 | 2 |
| 028 | Sandslash | Cuchillada | 2 | 40+ | F | 70 | 100 | 0.64 | 100 | +60 | 3 |
| 029 | Nidoran ♀ | Arañazo | 1 | 20 | F | 40 | 47 | 0.28 | 30 | +10 | 1 |
| 029 | Nidoran ♀ | Doble Patada | 3 | 30 | F | 60 | 47 | 0.28 | 40 | +10 | 2 |
| 030 | Nidorina | Cargatóxica | 2 | 30+ | E | 65 | 55 | 0.34 | 50 | +20 | 2 |
| 031 | Nidoqueen | Cargatóxica | 2 | 30+ | E | 65 | 75 | 0.47 | 70 | +40 | 3 |
| 032 | Nidoran ♂ | Picotazo Veneno | 2 | 10 | F | 15 | 57 | 0.35 | 10 | +0 | 1 |
| 032 | Nidoran ♂ | Ataque Furia | 2 | — | F | 45 | 57 | 0.35 | 30 |  | 1 |
| 033 | Nidorino | Picotazo Veneno | 2 | 10 | F | 15 | 72 | 0.45 | 10 | +0 | 1 |
| 033 | Nidorino | Cornada | 2 | 50 | F | 65 | 72 | 0.45 | 60 | +10 | 2 |
| 034 | Nidoking | Megacuerno | 3 | 110 | F | 120 | 102 | 0.65 | 170 | +60 | 5 |
| 035 | Clefairy | Doblebofetón | 2 | 20+ | F | 45 | 45 | 0.27 | 30 | +10 | 1 |
| 036 | Clefable | Brillo Mágico | 3 | 80 | E | 80 | 95 | 0.6 | 110 | +30 | 4 |
| 037 | Vulpix | Ascuas | 2 | 30 | E | 40 | 50 | 0.3 | 30 | +0 | 1 |
| 038 | Ninetales | Giro Fuego | 2 | 10 | E | 35 | 81 | 0.51 | 40 | +30 | 2 |
| 038 | Ninetales | Lanzallamas | 3 | 80 | E | 90 | 81 | 0.51 | 100 | +20 | 3 |
| 039 | Jigglypuff | Doblebofetón | 2 | 20+ | F | 45 | 45 | 0.27 | 30 | +10 | 1 |
| 040 | Wigglytuff | Doblebofetón | 2 | 20+ | F | 45 | 70 | 0.44 | 40 | +20 | 2 |
| 040 | Wigglytuff | Hipervoz | 3 | 90 | E | 90 | 85 | 0.54 | 110 | +20 | 4 |
| 041 | Zubat | Mordisco | 2 | 30 | F | 60 | 45 | 0.27 | 40 | +10 | 2 |
| 042 | Golbat | Chupavidas | 2 | 50 | F | 80 | 80 | 0.5 | 90 | +40 | 3 |
| 043 | Oddish | Absorber | 1 | 20 | E | 20 | 75 | 0.47 | 20 | +0 | 1 |
| 044 | Gloom | Ácido | 2 | 50 | E | 40 | 85 | 0.54 | 50 | +0 | 2 |
| 045 | Vileplume | Megaagotar | 2 | 50 | E | 40 | 110 | 0.7 | 60 | +10 | 2 |
| 046 | Paras | Absorber | 1 | 20 | E | 20 | 45 | 0.27 | 10 | -10 | 1 |
| 047 | Parasect | Chupavidas | 2 | 50 | F | 80 | 95 | 0.6 | 110 | +60 | 4 |
| 048 | Venonat | Placaje | 1 | 20 | F | 40 | 55 | 0.34 | 30 | +10 | 1 |
| 048 | Venonat | Confusión | 2 | 30 | E | 50 | 40 | 0.23 | 30 | +0 | 1 |
| 049 | Venomoth | Tajo Aéreo | 3 | 80 | E | 75 | 90 | 0.57 | 90 | +10 | 3 |
| 050 | Diglett | Arañazo | 1 | 20 | F | 40 | 55 | 0.34 | 30 | +10 | 1 |
| 050 | Diglett | Bofetón Lodo | 2 | 30 | E | 20 | 35 | 0.2 | 10 | -20 | 1 |
| 051 | Dugtrio | Bucle Arena | 2 | 20 | F | 35 | 100 | 0.64 | 50 | +30 | 2 |
| 051 | Dugtrio | Triataque | 3 | 80 | E | 80 | 50 | 0.3 | 50 | -30 | 2 |
| 052 | Meowth | Arañazo | 1 | 20 | F | 40 | 45 | 0.27 | 20 | +0 | 1 |
| 052 | Meowth | Día de Pago | 2 | 30 | F | 40 | 45 | 0.27 | 20 | -10 | 1 |
| 053 | Persian | Día de Pago | 2 | 30 | F | 40 | 70 | 0.44 | 40 | +10 | 2 |
| 053 | Persian | Cuchillada | 2 | 40+ | F | 70 | 70 | 0.44 | 70 | +30 | 3 |
| 054 | Psyduck | Hidropulso | 2 | 40 | E | 60 | 65 | 0.4 | 50 | +10 | 2 |
| 055 | Golduck | Hidropulso | 2 | 40 | E | 60 | 95 | 0.6 | 80 | +40 | 3 |
| 055 | Golduck | Acua Cola | 3 | 90 | F | 90 | 82 | 0.52 | 100 | +10 | 3 |
| 056 | Mankey | Golpe Kárate | 2 | 30+ | F | 50 | 80 | 0.5 | 60 | +30 | 2 |
| 057 | Primeape | Golpe Kárate | 2 | 30+ | F | 50 | 105 | 0.67 | 70 | +40 | 3 |
| 057 | Primeape | Tajo Cruzado | 3 | 90 | F | 100 | 105 | 0.67 | 150 | +60 | 5 |
| 058 | Growlithe | Mordisco | 2 | 30 | F | 60 | 70 | 0.44 | 60 | +30 | 2 |
| 059 | Arcanine | Velocidad Extrema | 2 | 50 | F | 80 | 110 | 0.7 | 130 | +80 | 4 |
| 059 | Arcanine | Lanzallamas | 3 | 80 | E | 90 | 100 | 0.64 | 130 | +50 | 4 |
| 060 | Poliwag | Burbuja | 2 | 20 | E | 40 | 40 | 0.23 | 20 | +0 | 1 |
| 061 | Poliwhirl | Rayo Burbuja | 2 | 50 | E | 65 | 50 | 0.3 | 40 | -10 | 2 |
| 062 | Poliwrath | Sumisión | 3 | 120 | F | 80 | 95 | 0.6 | 110 | -10 | 4 |
| 064 | Kadabra | Confusión | 2 | 30 | E | 50 | 120 | 0.77 | 90 | +60 | 3 |
| 065 | Alakazam | Psíquico | 2 | 80 | E | 90 | 135 | 0.87 | 170 | +90 | 5 |
| 066 | Machop | Golpe Kárate | 2 | 30+ | F | 50 | 80 | 0.5 | 60 | +30 | 2 |
| 067 | Machoke | Golpe Kárate | 2 | 30+ | F | 50 | 100 | 0.64 | 70 | +40 | 3 |
| 067 | Machoke | Tiro Vital | 3 | 80 | F | 70 | 100 | 0.64 | 100 | +20 | 3 |
| 068 | Machamp | Puño Dinámico | 3 | 100 | F | 100 | 130 | 0.84 | 190 | +90 | 5 |
| 069 | Bellsprout | Látigo Cepa | 2 | 20 | F | 45 | 75 | 0.47 | 50 | +30 | 2 |
| 070 | Weepinbell | Constricción | 2 | 10 | F | 15 | 90 | 0.57 | 20 | +10 | 1 |
| 071 | Victreebel | Bomba Lodo | 3 | 90 | E | 90 | 100 | 0.64 | 130 | +40 | 4 |
| 072 | Tentacool | Picotazo Veneno | 2 | 10 | F | 15 | 40 | 0.23 | 10 | +0 | 1 |
| 072 | Tentacool | Constricción | 2 | 10 | F | 15 | 40 | 0.23 | 10 | +0 | 1 |
| 073 | Tentacruel | Picotazo Veneno | 2 | 10 | F | 15 | 70 | 0.44 | 10 | +0 | 1 |
| 073 | Tentacruel | Infortunio | 3 | 50+ | E | 65 | 80 | 0.5 | 70 | +20 | 3 |
| 074 | Geodude | Lanzarrocas | 3 | 50 | F | 50 | 80 | 0.5 | 60 | +10 | 2 |
| 075 | Graveler | Autodestrucción | 3 | 130 | F | 200 | 95 | 0.6 | 270 | +140 | 5 |
| 076 | Golem | Explosión | 3 | 160 | F | 250 | 120 | 0.77 | 430 | +270 | 5 |
| 077 | Ponyta | Ascuas | 2 | 30 | E | 40 | 65 | 0.4 | 40 | +10 | 2 |
| 077 | Ponyta | Giro Fuego | 2 | 10 | E | 35 | 65 | 0.4 | 30 | +20 | 1 |
| 078 | Rapidash | Rueda Fuego | 2 | 50 | F | 60 | 100 | 0.64 | 80 | +30 | 3 |
| 078 | Rapidash | Infierno | 3 | 90 | E | 100 | 80 | 0.5 | 110 | +20 | 4 |
| 079 | Slowpoke | Hidropulso | 2 | 40 | E | 60 | 40 | 0.23 | 30 | -10 | 1 |
| 080 | Slowbro | Cabezazo Zen | 3 | 80 | F | 80 | 75 | 0.47 | 80 | +0 | 3 |
| 081 | Magnemite | Bomba Sónica | 2 | 20 | E | 20 | 95 | 0.6 | 20 | +0 | 1 |
| 082 | Magneton | Chispa | 2 | 50 | F | 65 | 60 | 0.37 | 50 | +0 | 2 |
| 082 | Magneton | Triataque | 3 | 80 | E | 80 | 120 | 0.77 | 140 | +60 | 4 |
| 083 | Farfetch’d | Tajo Umbrío | 3 | 70+ | F | 70 | 90 | 0.57 | 90 | +20 | 3 |
| 084 | Doduo | Picotazo | 1 | 10 | F | 35 | 85 | 0.54 | 40 | +30 | 2 |
| 084 | Doduo | Doble Golpe | 2 | 20+ | F | 70 | 85 | 0.54 | 80 | +60 | 3 |
| 085 | Dodrio | Triataque | 3 | 80 | E | 80 | 60 | 0.37 | 70 | -10 | 3 |
| 086 | Seel | Canto Helado | 1 | 20 | E | 55 | 45 | 0.27 | 30 | +10 | 1 |
| 087 | Dewgong | Canto Helado | 1 | 20 | E | 55 | 70 | 0.44 | 50 | +30 | 2 |
| 087 | Dewgong | Acua Cola | 3 | 90 | F | 90 | 70 | 0.44 | 90 | +0 | 3 |
| 088 | Grimer | Bofetón Lodo | 2 | 30 | E | 20 | 40 | 0.23 | 10 | -20 | 1 |
| 089 | Muk | Bofetón Lodo | 2 | 30 | E | 20 | 65 | 0.4 | 20 | -10 | 1 |
| 089 | Muk | Bomba Lodo | 3 | 90 | E | 90 | 65 | 0.4 | 80 | -10 | 3 |
| 090 | Shellder | Lenguetazo | 2 | 20 | F | 30 | 65 | 0.4 | 30 | +10 | 1 |
| 091 | Cloyster | Carámbano | 3 | — | F | 75 | 95 | 0.6 | 100 |  | 3 |
| 092 | Gastly | Lenguetazo | 2 | 20 | F | 30 | 35 | 0.2 | 10 | -10 | 1 |
| 093 | Haunter | Puño Sombra | 2 | 50 | F | 60 | 50 | 0.3 | 40 | -10 | 2 |
| 094 | Gengar | Bola Sombra | 3 | 100 | E | 80 | 130 | 0.84 | 150 | +50 | 5 |
| 095 | Onix | Tumba Rocas | 3 | 50 | F | 60 | 45 | 0.27 | 40 | -10 | 2 |
| 096 | Drowzee | Destructor | 2 | 30 | F | 40 | 48 | 0.29 | 30 | +0 | 1 |
| 098 | Krabby | Agarre | 2 | 30 | F | 55 | 105 | 0.67 | 80 | +50 | 3 |
| 099 | Kingler | Garra Metal | 2 | 40 | F | 50 | 130 | 0.84 | 90 | +50 | 3 |
| 100 | Voltorb | Bomba Sónica | 2 | 20 | E | 20 | 55 | 0.34 | 20 | +0 | 1 |
| 101 | Electrode | Bola Voltio | 3 | 40+ | E | 60 | 80 | 0.5 | 70 | +30 | 3 |
| 102 | Exeggcute | Bombardeo | 2 | — | F | 45 | 40 | 0.23 | 20 |  | 1 |
| 103 | Exeggutor | Pisotón | 2 | 30 | F | 65 | 95 | 0.6 | 90 | +60 | 3 |
| 103 | Exeggutor | Bomba Huevo | 4 | 80 | F | 100 | 95 | 0.6 | 130 | +50 | 4 |
| 104 | Cubone | Hueso Palo | 2 | 30 | F | 65 | 50 | 0.3 | 40 | +10 | 2 |
| 105 | Marowak | Hueso Palo | 2 | 30 | F | 65 | 80 | 0.5 | 70 | +40 | 3 |
| 105 | Marowak | Huesomerang | 3 | 40× | F | 100 | 80 | 0.5 | 110 | +70 | 4 |
| 106 | Hitmonlee | Patada Giro | 2 | 30 | F | 60 | 120 | 0.77 | 100 | +70 | 3 |
| 106 | Hitmonlee | Patada Salto Alta | 3 | 90 | F | 130 | 120 | 0.77 | 220 | +130 | 5 |
| 107 | Hitmonchan | Puño Drenaje | 2 | 50 | F | 75 | 105 | 0.67 | 110 | +60 | 4 |
| 107 | Hitmonchan | Megapuño | 3 | 80 | F | 80 | 105 | 0.67 | 120 | +40 | 4 |
| 108 | Lickitung | Lenguetazo | 2 | 20 | F | 30 | 55 | 0.34 | 20 | +0 | 1 |
| 109 | Koffing | Polución | 2 | 20 | E | 30 | 60 | 0.37 | 20 | +0 | 1 |
| 110 | Weezing | Doble Golpe | 2 | 20+ | F | 70 | 90 | 0.57 | 90 | +70 | 3 |
| 110 | Weezing | Bomba Lodo | 3 | 90 | E | 90 | 85 | 0.54 | 110 | +20 | 4 |
| 111 | Rhyhorn | Cornada | 2 | 50 | F | 65 | 85 | 0.54 | 80 | +30 | 3 |
| 112 | Rhydon | Cornada | 2 | 50 | F | 65 | 130 | 0.84 | 120 | +70 | 4 |
| 113 | Chansey | Doblebofetón | 2 | 20+ | F | 45 | 5 | 0.0 | 0 | -20 | 1 |
| 114 | Tangela | Constricción | 2 | 10 | F | 15 | 55 | 0.34 | 10 | +0 | 1 |
| 114 | Tangela | Látigo Cepa | 2 | 20 | F | 45 | 55 | 0.34 | 30 | +10 | 1 |
| 116 | Horsea | Pistola Agua | 2 | 20 | E | 40 | 70 | 0.44 | 40 | +20 | 2 |
| 117 | Seadra | Ciclón | 2 | 30 | E | 40 | 95 | 0.6 | 50 | +20 | 2 |
| 117 | Seadra | Salmuera | 3 | 50+ | E | 65 | 95 | 0.6 | 90 | +40 | 3 |
| 118 | Goldeen | Picotazo | 1 | 10 | F | 35 | 67 | 0.42 | 30 | +20 | 1 |
| 119 | Seaking | Cornada | 2 | 50 | F | 65 | 92 | 0.58 | 80 | +30 | 3 |
| 120 | Staryu | Pistola Agua | 2 | 20 | E | 40 | 70 | 0.44 | 40 | +20 | 2 |
| 121 | Starmie | Rapidez | 2 | 50 | E | 60 | 100 | 0.64 | 80 | +30 | 3 |
| 122 | Mr. Mime | Doblebofetón | 2 | 20+ | F | 45 | 45 | 0.27 | 30 | +10 | 1 |
| 123 | Scyther | Cuchillada | 2 | 40+ | F | 70 | 110 | 0.7 | 110 | +70 | 4 |

## 8. PS de los ex y calibración de k (provisional)

Baremo vigente en el CORE (D-20, por confirmar): Básico ex y Fase 1 ex 200–260 PS, con ataques de 30–60 (coste 1), 80–110 (2), 130–160 (3) y 180–200 (4); Fase 2 ex 270–340 PS, con 40–60, 90–120, 150–190 y 220–300.

**Criterio fijado por Ayme (12-12-2026).** La cadena de PS continúa desde las cartas normales: el máximo normal es Chansey con 160 PS, y el ex con menos PS debe tener **170**. Se interpola con la misma suma (PS + Defensa + Def. Esp.) sobre las 84 especies que tienen ex: mínimo Meowth (115) → 170 PS, máximo Chansey (360) → 340 PS. `PS ex = 170 + (suma − 115) / (360 − 115) × 170`, redondeado a decenas.

Resultado: Básico ex 170–340 (mediana 250), Fase 1 ex 200–290 (mediana 249) y Fase 2 ex 220–290 (mediana 258). Los Fase 2 ex quedan por debajo del baremo de D-20 (270–340): pendiente decidir si se añade un tramo por etapa.

**Calibración de k.** Con las cartas actuales, la k que reproduce su daño tiene mediana 1,56 (coste 1: 1,57; coste 2: 1,42; coste 3: 1,78). Con k = 1,6, Mewtwo con Psíquico da 144, dentro de la banda de coste 3 de un ex (130–160), y Charizard con su mejor ataque da unos 100 (hoy: 100). Con k = 2,22 (Mewtwo = 200) Mewtwo llegaría al nivel de coste 4 de un ex. Propuesta: k ≈ 1,6 (pendiente de fijar).

| Nº | Pokémon ex | Etapa | Suma | PS ex |
|---|---|---|---|---|
| 003 | Venusaur | Fase 2 | 263 | 270 |
| 006 | Charizard | Fase 2 | 241 | 260 |
| 009 | Blastoise | Fase 2 | 284 | 290 |
| 012 | Butterfree | Fase 2 | 190 | 220 |
| 015 | Beedrill | Fase 2 | 185 | 220 |
| 018 | Pidgeot | Fase 2 | 228 | 250 |
| 020 | Raticate | Fase 1 | 185 | 220 |
| 022 | Fearow | Fase 1 | 191 | 220 |
| 024 | Arbok | Fase 1 | 208 | 230 |
| 025 | Pikachu | Básico | 125 | 180 |
| 026 | Raichu | Fase 1 | 195 | 230 |
| 028 | Sandslash | Fase 1 | 240 | 260 |
| 031 | Nidoqueen | Fase 2 | 262 | 270 |
| 034 | Nidoking | Fase 2 | 233 | 250 |
| 036 | Clefable | Fase 1 | 258 | 270 |
| 038 | Ninetales | Fase 1 | 248 | 260 |
| 040 | Wigglytuff | Fase 1 | 235 | 250 |
| 042 | Golbat | Fase 1 | 220 | 240 |
| 045 | Vileplume | Fase 2 | 250 | 260 |
| 047 | Parasect | Fase 1 | 220 | 240 |
| 049 | Venomoth | Fase 1 | 205 | 230 |
| 051 | Dugtrio | Fase 1 | 155 | 200 |
| 052 | Meowth | Básico | 115 | 170 |
| 053 | Persian | Fase 1 | 190 | 220 |
| 054 | Psyduck | Básico | 148 | 190 |
| 055 | Golduck | Fase 1 | 238 | 260 |
| 057 | Primeape | Fase 1 | 195 | 230 |
| 059 | Arcanine | Fase 1 | 250 | 260 |
| 062 | Poliwrath | Fase 2 | 275 | 280 |
| 065 | Alakazam | Fase 2 | 195 | 230 |
| 068 | Machamp | Fase 2 | 255 | 270 |
| 071 | Victreebel | Fase 2 | 215 | 240 |
| 073 | Tentacruel | Fase 1 | 265 | 270 |
| 076 | Golem | Fase 2 | 275 | 280 |
| 078 | Rapidash | Fase 1 | 215 | 240 |
| 080 | Slowbro | Fase 1 | 285 | 290 |
| 082 | Magneton | Fase 1 | 215 | 240 |
| 083 | Farfetch’d | Básico | 169 | 210 |
| 085 | Dodrio | Fase 1 | 190 | 220 |
| 087 | Dewgong | Fase 1 | 265 | 270 |
| 089 | Muk | Fase 1 | 280 | 280 |
| 091 | Cloyster | Fase 1 | 275 | 280 |
| 094 | Gengar | Fase 2 | 195 | 230 |
| 095 | Onix | Básico | 240 | 260 |
| 097 | Hypno | Fase 1 | 270 | 280 |
| 099 | Kingler | Fase 1 | 220 | 240 |
| 101 | Electrode | Fase 1 | 210 | 240 |
| 103 | Exeggutor | Fase 1 | 255 | 270 |
| 105 | Marowak | Fase 1 | 250 | 260 |
| 106 | Hitmonlee | Básico | 213 | 240 |
| 107 | Hitmonchan | Básico | 239 | 260 |
| 108 | Lickitung | Básico | 240 | 260 |
| 110 | Weezing | Fase 1 | 255 | 270 |
| 112 | Rhydon | Fase 1 | 270 | 280 |
| 113 | Chansey | Básico | 360 | 340 |
| 114 | Tangela | Básico | 220 | 240 |
| 115 | Kangaskhan | Básico | 265 | 270 |
| 117 | Seadra | Fase 1 | 195 | 230 |
| 119 | Seaking | Fase 1 | 225 | 250 |
| 121 | Starmie | Fase 1 | 230 | 250 |
| 122 | Mr. Mime | Básico | 225 | 250 |
| 123 | Scyther | Básico | 205 | 230 |
| 124 | Jynx | Fase 1 | 195 | 230 |
| 125 | Electabuzz | Fase 1 | 207 | 230 |
| 126 | Magmar | Fase 1 | 207 | 230 |
| 127 | Pinsir | Básico | 235 | 250 |
| 128 | Tauros | Básico | 240 | 260 |
| 130 | Gyarados | Fase 2 | 274 | 280 |
| 131 | Lapras | Básico | 305 | 300 |
| 132 | Ditto | Básico | 144 | 190 |
| 133 | Eevee | Básico | 170 | 210 |
| 134 | Vaporeon | Fase 1 | 285 | 290 |
| 135 | Jolteon | Fase 1 | 220 | 240 |
| 136 | Flareon | Fase 1 | 235 | 250 |
| 137 | Porygon | Básico | 210 | 240 |
| 139 | Omastar | Fase 2 | 265 | 270 |
| 141 | Kabutops | Fase 2 | 235 | 250 |
| 142 | Aerodactyl | Básico | 220 | 240 |
| 143 | Snorlax | Básico | 335 | 320 |
| 144 | Articuno | Básico | 315 | 310 |
| 145 | Zapdos | Básico | 265 | 270 |
| 146 | Moltres | Básico | 265 | 270 |
| 149 | Dragonite | Fase 2 | 286 | 290 |
| 150 | Mewtwo | Básico | 286 | 290 |
