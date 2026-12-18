# Kanto: tipos, debilidades, resistencias y PS

Decidido por Ayme el 12-12-2026. Los datos por carta (235: 151 normales y 84 ex) están en [`CARTAS-Kanto-tipos-PS.csv`](CARTAS-Kanto-tipos-PS.csv).

## Resistencias

- Valor: −30.
- Una sola resistencia por carta.
- Ninguna carta resiste su propio tipo.
- Ninguna carta resiste Dragón.
- El resto se decidió carta por carta, partiendo de las resistencias ×1/4 o x0 de los juegos.
- La línea de Dratini no tiene debilidad ni resistencia.

## PS

- `PS = suma defensiva × 400 / 453`, redondeado a la decena. Suma = PS + Defensa + Def. Esp. base; en los ex, +93.
- Máximo 400 (Chansey ex).
- Son los PS de la escala nueva: las cartas publicadas en PokeCardMaker no se han cambiado.

## Pendiente

- Implementar las resistencias en el motor y en `catalog/campana/`.
- Daño de los ataques y costes de energía con la nueva escala de PS.
- Revisar dar resistencia a Agua −30 a algunas cartas de tipo Planta, como en el TCG (propuesto por Ayme el 2026-12-18). Hoy ninguna carta resiste Agua, y las 14 cartas débiles a Agua son todas de tipo Fuego. Afecta a Anegar de Psyduck ex y a Piel Seca de Parasect ex.
