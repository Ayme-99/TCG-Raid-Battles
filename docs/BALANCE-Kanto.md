# Balance de Kanto (PS y daño) · PROVISIONAL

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
