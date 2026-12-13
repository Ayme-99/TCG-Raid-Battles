# Simulación de combates de Kanto (primera pasada, 12-12-2026)

`python3 docs/sim-kanto.py`. Combates 6 contra 6 al azar, separados por fase (3000 por fase), con los PS de `CARTAS-Kanto-tipos-PS.csv`, el daño de `DANO-Kanto.csv` y los costes de `ATAQUES-Kanto.csv`. Reserva de 10 energías, +1 por turno. El % es la proporción de combates ganados por los equipos que llevan la carta (lo normal es 50 %).

## Resultados

| Fase | Turnos de media | Arriba | Abajo |
|---|---|---|---|
| Básico (59) | 29 | Tangela 72, Mr. Mime 70, Hitmonchan 69, Hitmonlee 69, Kangaskhan 66 | Abra 23, Weedle 26, Tentacool 31, Magnemite 36, Caterpie 38 |
| Fase 1 (49) | 55 | Seadra 66, Electrode 66, Raticate 64, Exeggutor 64 | Hypno 29, Kakuna 31, Pidgeotto 31, Parasect 34, Arbok 35, Golbat 35 |
| Fase 2 (15) | 64 | Poliwrath 62, Vileplume 62, Gengar 57 | Golem 33, Blastoise 40 |

## Incidencias

- Sin ningún ataque de daño: Abra, Hypno y Pidgeotto.
- Golem solo tiene Explosión: se debilita cada vez que ataca.
- En Básico la victoria depende sobre todo de PS + ofensiva (correlación 0,83); en Fase 2, casi nada (0,03).

## Límites

- La máquina juega con reglas simples; los ataques de estado están valorados a ojo. Acua Aro, Danza Lluvia, Drenadoras y otros casi nunca se usan, así que no están probados.
- No incluye habilidades ni cartas ex.
- El veneno, el sueño, la quemadura, la confusión y la parálisis son una versión simplificada del CORE.
- Sirve para detectar cartas muy desviadas, no para afinar puntos porcentuales.
