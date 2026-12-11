# Balance de Kanto: PS y daño según estadísticas base (PROVISIONAL)

> Documento paralelo a `CORE-Kanto.html`, en la misma rama. **Nada de esto está aplicado en el CORE ni en las cartas.** Son propuestas de trabajo que decide Ayme. Fecha: 11-12-2026.

## 1. Idea

Los PS y el daño de cada carta deben reflejar las estadísticas base del Pokémon en los juegos, con la misma interpolación lineal entre el valor mínimo y el máximo de las 151 especies. Estadísticas actuales de pokemondb (no las de la 1.ª generación).

## 2. PS (vida)

- **Suma de vida** = PS + Defensa + Defensa Esp. base.
- Mínimo: Diglett, suma 80 → 30 PS. Máximo: Chansey, suma 360 → 160 PS.
- **PS = 30 + (suma − 80) / 280 × 130**, redondeado a decenas. (280 = 360 − 80, recorrido de las estadísticas; 130 = 160 − 30, recorrido de los PS de carta.)

## 3. Daño (ofensiva)

- **Suma ofensiva** = Ataque + Ataque Esp. base. La Velocidad no cuenta.
- Mínimo: Magikarp, suma 25 → 10 de daño. Máximo: Mewtwo, suma 264 → 160 de daño.
- **Daño de referencia = 10 + (suma − 25) / 239 × 150**, redondeado a decenas. (239 = 264 − 25; 150 = 160 − 10.)
- Es un daño máximo de referencia para la carta. Los efectos, los ataques de autoderrota (Autodestrucción, Explosión) y el coste en energías lo ajustan.

## 4. Observaciones (sobre 27 cartas comparadas)

- Con la fórmula de PS las Fase 2 finales bajan 20–40 PS (Venusaur 150 → 110, Nidoqueen 150 → 110) y quedan casi al nivel de Fase 1 finales como Arcanine; se pierde el escalón entre etapas. Las Fase 1 intermedias son las más castigadas (media 97 → 70).
- Chansey fija el máximo de la escala y la comprime para el resto.
- El orden por etapas se mantiene en la ofensiva (F2 66–69 %, F1 54–62 %, Básico 24–54 %), salvo que los Básicos sin evolución son más flojos.
- Falta decidir si se añade un tramo por etapa a los PS y cómo se compensa el daño de las cartas ya hechas.

## 5. Tabla de referencia (151 especies)

«PS carta» y «Daño máx. carta» valen «—» donde no hay carta con datos. La carta actual es la del CORE.

| N.º | Pokémon | Etapa | PS | Def | DefEsp | Suma vida | PS fórmula | PS carta | Atq+AtE | Daño ref. |
|---|---|---|---|---|---|---|---|---|---|---|
| 001 | Bulbasaur | Bás. | 45 | 49 | 65 | 159 | 70 | 90 | 114 | 70 |
| 002 | Ivysaur | F1 | 60 | 63 | 80 | 203 | 90 | 110 | 142 | 80 |
| 003 | Venusaur | F2 | 80 | 83 | 100 | 263 | 110 | 150 | 182 | 110 |
| 004 | Charmander | Bás. | 39 | 43 | 50 | 132 | 50 | 70 | 112 | 60 |
| 005 | Charmeleon | F1 | 58 | 58 | 65 | 181 | 80 | 100 | 144 | 80 |
| 006 | Charizard | F2 | 78 | 78 | 85 | 241 | 100 | 130 | 193 | 120 |
| 007 | Squirtle | Bás. | 44 | 65 | 64 | 173 | 70 | 80 | 98 | 60 |
| 008 | Wartortle | F1 | 59 | 80 | 80 | 219 | 90 | 110 | 128 | 70 |
| 009 | Blastoise | F2 | 79 | 100 | 105 | 284 | 120 | 140 | 168 | 100 |
| 010 | Caterpie | Bás. | 45 | 35 | 20 | 100 | 40 | 50 | 50 | 30 |
| 011 | Metapod | F1 | 50 | 55 | 25 | 130 | 50 | 80 | 45 | 20 |
| 012 | Butterfree | F2 | 60 | 50 | 80 | 190 | 80 | 100 | 135 | 80 |
| 013 | Weedle | Bás. | 40 | 30 | 20 | 90 | 30 | 50 | 55 | 30 |
| 014 | Kakuna | F1 | 45 | 50 | 25 | 120 | 50 | 70 | 50 | 30 |
| 015 | Beedrill | F2 | 65 | 40 | 80 | 185 | 80 | 110 | 135 | 80 |
| 016 | Pidgey | Bás. | 40 | 40 | 35 | 115 | 50 | 60 | 80 | 40 |
| 017 | Pidgeotto | F1 | 63 | 55 | 50 | 168 | 70 | 90 | 110 | 60 |
| 018 | Pidgeot | F2 | 83 | 75 | 70 | 228 | 100 | 130 | 150 | 90 |
| 019 | Rattata | Bás. | 30 | 35 | 35 | 100 | 40 | 60 | 81 | 50 |
| 020 | Raticate | F1 | 55 | 60 | 70 | 185 | 80 | 100 | 131 | 80 |
| 021 | Spearow | Bás. | 40 | 30 | 31 | 101 | 40 | 60 | 91 | 50 |
| 022 | Fearow | F1 | 65 | 65 | 61 | 191 | 80 | 110 | 151 | 90 |
| 023 | Ekans | Bás. | 35 | 44 | 54 | 133 | 50 | 60 | 100 | 60 |
| 024 | Arbok | F1 | 60 | 69 | 79 | 208 | 90 | 110 | 160 | 90 |
| 025 | Pikachu | Bás. | 35 | 40 | 50 | 125 | 50 | 60 | 105 | 60 |
| 026 | Raichu | F1 | 60 | 55 | 80 | 195 | 80 | 100 | 180 | 110 |
| 027 | Sandshrew | Bás. | 50 | 85 | 30 | 165 | 70 | 70 | 95 | 50 |
| 028 | Sandslash | F1 | 75 | 110 | 55 | 240 | 100 | 120 | 145 | 90 |
| 029 | Nidoran ♀ | Bás. | 55 | 52 | 40 | 147 | 60 | 60 | 87 | 50 |
| 030 | Nidorina | F1 | 70 | 67 | 55 | 192 | 80 | 110 | 117 | 70 |
| 031 | Nidoqueen | F2 | 90 | 87 | 85 | 262 | 110 | 150 | 167 | 100 |
| 032 | Nidoran ♂ | Bás. | 46 | 40 | 40 | 126 | 50 | 60 | 97 | 60 |
| 033 | Nidorino | F1 | 61 | 57 | 55 | 173 | 70 | 100 | 127 | 70 |
| 034 | Nidoking | F2 | 81 | 77 | 75 | 233 | 100 | 130 | 187 | 110 |
| 035 | Clefairy | Bás. | 70 | 48 | 65 | 183 | 80 | 60 | 105 | 60 |
| 036 | Clefable | F1 | 95 | 73 | 90 | 258 | 110 | 130 | 165 | 100 |
| 037 | Vulpix | Bás. | 38 | 40 | 65 | 143 | 60 | 60 | 91 | 50 |
| 038 | Ninetales | F1 | 73 | 75 | 100 | 248 | 110 | 100 | 157 | 90 |
| 039 | Jigglypuff | Bás. | 115 | 20 | 25 | 160 | 70 | 70 | 90 | 50 |
| 040 | Wigglytuff | F1 | 140 | 45 | 50 | 235 | 100 | 120 | 155 | 90 |
| 041 | Zubat | Bás. | 40 | 35 | 40 | 115 | 50 | 60 | 75 | 40 |
| 042 | Golbat | F1 | 75 | 70 | 75 | 220 | 100 | 100 | 145 | 90 |
| 043 | Oddish | Bás. | 45 | 55 | 65 | 165 | 70 | 60 | 125 | 70 |
| 044 | Gloom | F1 | 60 | 70 | 75 | 205 | 90 | 90 | 150 | 90 |
| 045 | Vileplume | F2 | 75 | 85 | 90 | 250 | 110 | 130 | 190 | 110 |
| 046 | Paras | Bás. | 35 | 55 | 55 | 145 | 60 | 50 | 115 | 70 |
| 047 | Parasect | F1 | 60 | 80 | 80 | 220 | 100 | 100 | 155 | 90 |
| 048 | Venonat | Bás. | 60 | 50 | 55 | 165 | 70 | 70 | 95 | 50 |
| 049 | Venomoth | F1 | 70 | 60 | 75 | 205 | 90 | 100 | 155 | 90 |
| 050 | Diglett | Bás. | 10 | 25 | 45 | 80 | 30 | 50 | 90 | 50 |
| 051 | Dugtrio | F1 | 35 | 50 | 70 | 155 | 60 | 80 | 150 | 90 |
| 052 | Meowth | Bás. | 40 | 35 | 40 | 115 | 50 | 60 | 85 | 50 |
| 053 | Persian | F1 | 65 | 60 | 65 | 190 | 80 | 90 | 135 | 80 |
| 054 | Psyduck | Bás. | 50 | 48 | 50 | 148 | 60 | 80 | 117 | 70 |
| 055 | Golduck | F1 | 80 | 78 | 80 | 238 | 100 | 110 | 177 | 110 |
| 056 | Mankey | Bás. | 40 | 35 | 45 | 120 | 50 | 70 | 115 | 70 |
| 057 | Primeape | F1 | 65 | 60 | 70 | 195 | 80 | 110 | 165 | 100 |
| 058 | Growlithe | Bás. | 55 | 45 | 50 | 150 | 60 | 70 | 140 | 80 |
| 059 | Arcanine | F1 | 90 | 80 | 80 | 250 | 110 | 120 | 210 | 130 |
| 060 | Poliwag | Bás. | 40 | 40 | 40 | 120 | 50 | 60 | 90 | 50 |
| 061 | Poliwhirl | F1 | 65 | 65 | 50 | 180 | 80 | 100 | 115 | 70 |
| 062 | Poliwrath | F2 | 90 | 95 | 90 | 275 | 120 | 140 | 165 | 100 |
| 063 | Abra | Bás. | 25 | 15 | 55 | 95 | 40 | 50 | 125 | 70 |
| 064 | Kadabra | F1 | 40 | 30 | 70 | 140 | 60 | 90 | 155 | 90 |
| 065 | Alakazam | F2 | 55 | 45 | 95 | 195 | 80 | 120 | 185 | 110 |
| 066 | Machop | Bás. | 70 | 50 | 35 | 155 | 60 | 70 | 115 | 70 |
| 067 | Machoke | F1 | 80 | 70 | 60 | 210 | 90 | 120 | 150 | 90 |
| 068 | Machamp | F2 | 90 | 80 | 85 | 255 | 110 | 150 | 195 | 120 |
| 069 | Bellsprout | Bás. | 50 | 35 | 30 | 115 | 50 | 50 | 145 | 90 |
| 070 | Weepinbell | F1 | 65 | 50 | 45 | 160 | 70 | 100 | 175 | 100 |
| 071 | Victreebel | F2 | 80 | 65 | 70 | 215 | 90 | 130 | 205 | 120 |
| 072 | Tentacool | Bás. | 40 | 35 | 100 | 175 | 70 | 50 | 90 | 50 |
| 073 | Tentacruel | F1 | 80 | 65 | 120 | 265 | 120 | 110 | 150 | 90 |
| 074 | Geodude | Bás. | 40 | 100 | 30 | 170 | 70 | 80 | 110 | 60 |
| 075 | Graveler | F1 | 55 | 115 | 45 | 215 | 90 | 120 | 140 | 80 |
| 076 | Golem | F2 | 80 | 130 | 65 | 275 | 120 | 150 | 175 | 100 |
| 077 | Ponyta | Bás. | 50 | 55 | 65 | 170 | 70 | 60 | 150 | 90 |
| 078 | Rapidash | F1 | 65 | 70 | 80 | 215 | 90 | 110 | 180 | 110 |
| 079 | Slowpoke | Bás. | 90 | 65 | 40 | 195 | 80 | 80 | 105 | 60 |
| 080 | Slowbro | F1 | 95 | 110 | 80 | 285 | 130 | 120 | 175 | 100 |
| 081 | Magnemite | Bás. | 25 | 70 | 55 | 150 | 60 | 60 | 130 | 80 |
| 082 | Magneton | F1 | 50 | 95 | 70 | 215 | 90 | 100 | 180 | 110 |
| 083 | Farfetch’d | Bás. | 52 | 55 | 62 | 169 | 70 | 90 | 148 | 90 |
| 084 | Doduo | Bás. | 35 | 45 | 35 | 115 | 50 | 60 | 120 | 70 |
| 085 | Dodrio | F1 | 60 | 70 | 60 | 190 | 80 | 110 | 170 | 100 |
| 086 | Seel | Bás. | 65 | 55 | 70 | 190 | 80 | 80 | 90 | 50 |
| 087 | Dewgong | F1 | 90 | 80 | 95 | 265 | 120 | 120 | 140 | 80 |
| 088 | Grimer | Bás. | 80 | 50 | 50 | 180 | 80 | 80 | 120 | 70 |
| 089 | Muk | F1 | 105 | 75 | 100 | 280 | 120 | 130 | 170 | 100 |
| 090 | Shellder | Bás. | 30 | 100 | 25 | 155 | 60 | 60 | 110 | 60 |
| 091 | Cloyster | F1 | 50 | 180 | 45 | 275 | 120 | 120 | 180 | 110 |
| 092 | Gastly | Bás. | 30 | 30 | 35 | 95 | 40 | 50 | 135 | 80 |
| 093 | Haunter | F1 | 45 | 45 | 55 | 145 | 60 | 80 | 165 | 100 |
| 094 | Gengar | F2 | 60 | 60 | 75 | 195 | 80 | 120 | 195 | 120 |
| 095 | Onix | Bás. | 35 | 160 | 45 | 240 | 100 | 110 | 75 | 40 |
| 096 | Drowzee | Bás. | 60 | 45 | 90 | 195 | 80 | 70 | 91 | 50 |
| 097 | Hypno | F1 | 85 | 70 | 115 | 270 | 120 | 100 | 146 | 90 |
| 098 | Krabby | Bás. | 30 | 90 | 25 | 145 | 60 | 70 | 130 | 80 |
| 099 | Kingler | F1 | 55 | 115 | 50 | 220 | 100 | 120 | 180 | 110 |
| 100 | Voltorb | Bás. | 40 | 50 | 55 | 145 | 60 | 60 | 85 | 50 |
| 101 | Electrode | F1 | 60 | 70 | 80 | 210 | 90 | 100 | 130 | 80 |
| 102 | Exeggcute | Bás. | 60 | 80 | 45 | 185 | 80 | 60 | 100 | 60 |
| 103 | Exeggutor | F1 | 95 | 85 | 75 | 255 | 110 | 120 | 220 | 130 |
| 104 | Cubone | Bás. | 50 | 95 | 50 | 195 | 80 | 60 | 90 | 50 |
| 105 | Marowak | F1 | 60 | 110 | 80 | 250 | 110 | 110 | 130 | 80 |
| 106 | Hitmonlee | Bás. | 50 | 53 | 110 | 213 | 90 | 90 | 155 | 90 |
| 107 | Hitmonchan | Bás. | 50 | 79 | 110 | 239 | 100 | 90 | 140 | 80 |
| 108 | Lickitung | Bás. | 90 | 75 | 75 | 240 | 100 | 110 | 115 | 70 |
| 109 | Koffing | Bás. | 40 | 95 | 45 | 180 | 80 | 70 | 125 | 70 |
| 110 | Weezing | F1 | 65 | 120 | 70 | 255 | 110 | 120 | 175 | 100 |
| 111 | Rhyhorn | Bás. | 80 | 95 | 30 | 205 | 90 | 80 | 115 | 70 |
| 112 | Rhydon | F1 | 105 | 120 | 45 | 270 | 120 | 130 | 175 | 100 |
| 113 | Chansey | Bás. | 250 | 5 | 105 | 360 | 160 | 120 | 40 | 20 |
| 114 | Tangela | Bás. | 65 | 115 | 40 | 220 | 100 | 100 | 155 | 90 |
| 115 | Kangaskhan | Bás. | 105 | 80 | 80 | 265 | 120 | 120 | 135 | 80 |
| 116 | Horsea | Bás. | 30 | 70 | 25 | 125 | 50 | 50 | 110 | 60 |
| 117 | Seadra | F1 | 55 | 95 | 45 | 195 | 80 | 90 | 160 | 90 |
| 118 | Goldeen | Bás. | 45 | 60 | 50 | 155 | 60 | 60 | 102 | 60 |
| 119 | Seaking | F1 | 80 | 65 | 80 | 225 | 100 | 100 | 157 | 90 |
| 120 | Staryu | Bás. | 30 | 55 | 55 | 140 | 60 | 60 | 115 | 70 |
| 121 | Starmie | F1 | 60 | 85 | 85 | 230 | 100 | 110 | 175 | 100 |
| 122 | Mr. Mime | Bás. | 40 | 65 | 120 | 225 | 100 | 90 | 145 | 90 |
| 123 | Scyther | Bás. | 70 | 80 | 55 | 205 | 90 | 90 | 165 | 100 |
| 124 | Jynx | — | 65 | 35 | 95 | 195 | 80 | — | 165 | 100 |
| 125 | Electabuzz | — | 65 | 57 | 85 | 207 | 90 | — | 178 | 110 |
| 126 | Magmar | — | 65 | 57 | 85 | 207 | 90 | — | 195 | 120 |
| 127 | Pinsir | — | 65 | 100 | 70 | 235 | 100 | — | 180 | 110 |
| 128 | Tauros | — | 75 | 95 | 70 | 240 | 100 | — | 140 | 80 |
| 129 | Magikarp | — | 20 | 55 | 20 | 95 | 40 | — | 25 | 10 |
| 130 | Gyarados | — | 95 | 79 | 100 | 274 | 120 | — | 185 | 110 |
| 131 | Lapras | — | 130 | 80 | 95 | 305 | 130 | — | 170 | 100 |
| 132 | Ditto | — | 48 | 48 | 48 | 144 | 60 | — | 96 | 50 |
| 133 | Eevee | — | 55 | 50 | 65 | 170 | 70 | — | 100 | 60 |
| 134 | Vaporeon | — | 130 | 60 | 95 | 285 | 130 | — | 175 | 100 |
| 135 | Jolteon | — | 65 | 60 | 95 | 220 | 100 | — | 175 | 100 |
| 136 | Flareon | — | 65 | 60 | 110 | 235 | 100 | — | 225 | 140 |
| 137 | Porygon | — | 65 | 70 | 75 | 210 | 90 | — | 145 | 90 |
| 138 | Omanyte | — | 35 | 100 | 55 | 190 | 80 | — | 130 | 80 |
| 139 | Omastar | — | 70 | 125 | 70 | 265 | 120 | — | 175 | 100 |
| 140 | Kabuto | — | 30 | 90 | 45 | 165 | 70 | — | 135 | 80 |
| 141 | Kabutops | — | 60 | 105 | 70 | 235 | 100 | — | 180 | 110 |
| 142 | Aerodactyl | — | 80 | 65 | 75 | 220 | 100 | — | 165 | 100 |
| 143 | Snorlax | — | 160 | 65 | 110 | 335 | 150 | — | 175 | 100 |
| 144 | Articuno | — | 90 | 100 | 125 | 315 | 140 | — | 180 | 110 |
| 145 | Zapdos | — | 90 | 85 | 90 | 265 | 120 | — | 215 | 130 |
| 146 | Moltres | — | 90 | 90 | 85 | 265 | 120 | — | 225 | 140 |
| 147 | Dratini | — | 41 | 45 | 50 | 136 | 60 | — | 114 | 70 |
| 148 | Dragonair | — | 61 | 65 | 70 | 196 | 80 | — | 154 | 90 |
| 149 | Dragonite | — | 91 | 95 | 100 | 286 | 130 | — | 234 | 140 |
| 150 | Mewtwo | — | 106 | 90 | 90 | 286 | 130 | — | 264 | 160 |
| 151 | Mew | — | 100 | 100 | 100 | 300 | 130 | — | 200 | 120 |

Fuente: pokemondb.net/pokedex/all (estadísticas base).
