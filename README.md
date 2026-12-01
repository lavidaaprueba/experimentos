# La Vida a Prueba · los programas de los experimentos

Este es el programa que jugó cada experimento del canal de YouTube **La Vida a Prueba**. Nadie escribió los resultados: los jugó este programa, y aquí está para que cualquiera lo repita.

Cada vez que el canal publica un video, se añade aquí su experimento.

## Qué hay

| Carpeta | Qué es |
| --- | --- |
| `programa/ep01.py` | Experimento 01 · Buenos contra malos. Las reglas completas están escritas al principio del archivo, en español |
| `programa/liga.py` | Lo común a todos los experimentos: los ocho personajes, las repeticiones y cómo se guarda el resultado |
| `resultados/ep01.json` | El resultado tal como salió: las monedas de cada uno, sus enfrentamientos y el pueblo vivo, temporada a temporada |

## Los ocho personajes

En el programa cada personaje lleva un nombre corto:

| En el video | En el programa | Cómo actúa en el experimento 01 |
| --- | --- | --- |
| Paluz, la paloma | `paloma` | Cumple siempre |
| Tibrón, el tiburón | `tiburon` | Traiciona siempre |
| Loreco, el loro | `eco` | Empieza cumpliendo y después hace lo que le hicieron el día anterior |
| Muroca, la mula | `mula` | Cumple hasta la primera traición; desde ahí, traiciona siempre |
| Migú, la hormiga | `hormiga` | Solo responde si la traicionan dos veces seguidas |
| Zorín, el zorro | `zorro` | Traiciona el primer día y cumple los dos siguientes; si el otro no se defendió, lo traiciona siempre; si se defendió, hace lo que el otro haga |
| Sabúho, el búho | `buho` | Si ayer le fue bien, repite; si le fue mal, cambia |
| Dazar, el dado | `dado` | Lanza una moneda cada día |

En el programa, «cooperar» es lo que el video llama «cumplir», una «ronda» es un «día» y una «generación» es una «temporada».

## Cómo repetirlo

Hace falta Python 3.11 o posterior y la biblioteca NumPy (`pip install numpy`).

```
cd programa
python liga.py 1
```

Tarda unos segundos. Juega la partida que se ve en el video (número de partida, o semilla, 1001), la repite 200 veces con otras semillas y vuelve a escribir `resultados/ep01.json`. Con Python 3.11 y NumPy 2.4 el archivo sale idéntico al publicado, letra por letra.

Para probar otra cosa, cambia las reglas en `programa/ep01.py` (por ejemplo, las monedas de cada trato, en `PAGO`) y vuelve a ejecutarlo.

## De dónde sale el experimento

- Axelrod, R. (1980). Effective Choice in the Prisoner's Dilemma. *Journal of Conflict Resolution*, 24(1), 3-25.
- Axelrod, R. (1980). More Effective Choice in the Prisoner's Dilemma. *Journal of Conflict Resolution*, 24(3), 379-403.
- Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.

Es un tablero, no el mundo: no demuestra nada sobre personas reales.

## Permiso de uso

Puedes copiar, cambiar y usar estos programas para lo que quieras, citando al canal «La Vida a Prueba» (licencia MIT, en el archivo `LICENSE`).
