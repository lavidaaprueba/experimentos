# La Vida a Prueba · los programas de los experimentos

Este es el programa que jugó cada experimento del canal de YouTube **La Vida a Prueba**. Nadie escribió los resultados: los jugó este programa, y aquí está para que cualquiera lo repita.

Cada vez que el canal publica un video, se añade aquí su experimento.

## Qué hay

| Carpeta | Qué es |
| --- | --- |
| `programa/ep01.py` | Experimento 01 · Buenos contra malos. Las reglas completas están escritas al principio del archivo, en español |
| `programa/ep02.py` | Experimento 02 · La moneda del 60 %. Las reglas completas están escritas al principio del archivo, en español |
| `programa/liga.py` | Lo común a todos los experimentos: los ocho personajes, las repeticiones y cómo se guarda el resultado |
| `resultados/ep01.json` | El resultado del 01 tal como salió: las monedas de cada uno, sus enfrentamientos y el pueblo vivo, temporada a temporada |
| `resultados/ep02.json` | El resultado del 02 tal como salió: el vecino del medio de cada uno, cuántos de su gente se arruinaron y cómo iba cada diez lanzamientos |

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

## Experimento 02 · La moneda del 60 %

Una moneda que sale cara seis de cada diez veces. Cada uno de los ocho tiene su gente: 1.250 vecinos que juegan exactamente como él, cada uno con sus propios lanzamientos. Cada vecino empieza con 100 monedas y lanza 200 veces. Si sale lo que pidió, gana lo que arriesgó; si no, lo pierde. Quien se queda con menos de una moneda está arruinado y no vuelve a jugar. Gana el que tenga el vecino del medio más rico (se pone a su gente en fila, del que más tiene al que menos, y se mira al que queda en el centro).

| En el video | En el programa | Cuánto arriesga en el experimento 02 |
| --- | --- | --- |
| Migú, la hormiga | `hormiga` | Cinco monedas de cada cien que tenga |
| Muroca, la mula | `mula` | Siempre diez monedas |
| Zorín, el zorro | `zorro` | Empieza con cinco; si pierde, el doble; si gana, vuelve a cinco. Si no le alcanza para doblar, pone lo que le queda |
| Sabúho, el búho | `buho` | Veinte de cada cien que tenga |
| Loreco, el loro | `eco` | Veinte de cada cien, y pide lo que salió en el lanzamiento anterior (el primero, cara) |
| Paluz, la paloma | `paloma` | La mitad de lo que tiene |
| Dazar, el dado | `dado` | Una parte al azar de lo que tiene, distinta cada vez |
| Tibrón, el tiburón | `tiburon` | Todo, en cada lanzamiento |

Todos menos Loreco piden siempre cara.

El programa usa palabras más técnicas que el video: lo que el video llama «arriesgar» está escrito como `apuesta`, la gente de cada personaje como `seguidores` y el vecino del medio como `MEDIANA` (en las cuentas, `median`).

## Cómo repetirlo

Hace falta Python 3.11 o posterior y la biblioteca NumPy (`pip install numpy`). Una biblioteca es un paquete de piezas ya hechas que el programa usa.

```
cd programa
python liga.py 1
python liga.py 2
```

Cada línea juega un experimento y vuelve a escribir su archivo en `resultados/`.

- `python liga.py 1` tarda unos segundos. Juega la partida que se ve en el video 01 (número de partida, o semilla, 1001), la repite 200 veces con otras semillas y vuelve a escribir `resultados/ep01.json`.
- `python liga.py 2` tarda menos de un minuto. Juega la partida que se ve en el video 02 (semilla 1002), la repite 300 veces con otros lanzamientos y vuelve a escribir `resultados/ep02.json`.

Con Python 3.11 y NumPy 2.4 los dos archivos de resultados salen idénticos a los publicados, letra por letra.

Para probar otra cosa, cambia las reglas y vuelve a ejecutarlo: en `programa/ep01.py`, las monedas de cada trato (`PAGO`); en `programa/ep02.py`, cuántas veces sale cara (`P = 0.6`) o cuánto arriesga cada personaje.

## De dónde sale cada experimento

**Experimento 01**

- Axelrod, R. (1980). Effective Choice in the Prisoner's Dilemma. *Journal of Conflict Resolution*, 24(1), 3-25.
- Axelrod, R. (1980). More Effective Choice in the Prisoner's Dilemma. *Journal of Conflict Resolution*, 24(3), 379-403.
- Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.

**Experimento 02**

- Kelly, J. L. (1956). A New Interpretation of Information Rate. *Bell System Technical Journal*, 35(4), 917-926.
- Haghani, V. y Dewey, R. (2016). Rational Decision-Making under Uncertainty: Observed Betting Patterns on a Biased Coin. Documento de trabajo, SSRN 2856963 (texto completo: arXiv 1701.01427).

Es un tablero, no el mundo: no demuestra nada sobre personas reales y no es un consejo de dinero.

## Permiso de uso

Puedes copiar, cambiar y usar estos programas para lo que quieras, citando al canal «La Vida a Prueba» (licencia MIT, en el archivo `LICENSE`).
