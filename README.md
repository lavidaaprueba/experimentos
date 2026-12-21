# La Vida a Prueba · los programas de los experimentos

Este es el programa que calculó cada experimento del canal de YouTube **La Vida a Prueba**. Nadie escribió los resultados: los calculó este programa, y aquí está para que cualquiera lo repita.

Cada vez que el canal publica un video, se añade aquí su experimento.

## Qué hay

| Carpeta | Qué es |
| --- | --- |
| `programa/ep01.py` | Experimento 01 · Buenos contra malos. Las reglas completas están escritas al principio del archivo, en español |
| `programa/ep02.py` | Experimento 02 · La moneda del 60 %. Las reglas completas están escritas al principio del archivo, en español |
| `programa/ep03.py` | Experimento 03 · Talento contra suerte. Las reglas completas están escritas al principio del archivo, en español |
| `programa/liga.py` | Lo común a todos los experimentos: los ocho personajes, las repeticiones y cómo se guarda el resultado |
| `resultados/ep01.json` | El resultado del 01 tal como salió: las monedas de cada uno, sus enfrentamientos y el pueblo vivo, temporada a temporada |
| `resultados/ep02.json` | El resultado del 02 tal como salió: el vecino del medio de cada uno, cuántos de su gente se arruinaron y cómo iba cada diez lanzamientos |
| `resultados/ep03.json` | El resultado del 03 tal como salió: las monedas con que acabó cada uno, cuántos golpes de suerte y de mala suerte le tocaron, su puesto entre los 1.000 vecinos, cómo iba cada cinco años y cómo le fue en las mil vidas |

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
| Dazar | `dado` | Lanza una moneda cada día |

En el programa, «cooperar» es lo que el video llama «cumplir», una «ronda» es un «día» y una «generación» es una «temporada».

## Experimento 02 · La moneda del 60 %

Una moneda que sale cara seis de cada diez veces. Cada uno de los ocho tiene su gente: 1.250 vecinos que arriesgan exactamente como él, cada uno con sus propios lanzamientos. Cada vecino empieza con 100 monedas y lanza 200 veces. Si sale lo que pidió, se lleva lo que arriesgó; si no, lo pierde. Quien se queda con menos de una moneda está arruinado y no vuelve a lanzar. Queda primero el que tenga el vecino del medio más rico (se pone a su gente en fila, del que más tiene al que menos, y se mira al que queda en el centro).

| En el video | En el programa | Cuánto arriesga en el experimento 02 |
| --- | --- | --- |
| Migú, la hormiga | `hormiga` | Cinco monedas de cada cien que tenga |
| Muroca, la mula | `mula` | Siempre diez monedas |
| Zorín, el zorro | `zorro` | Empieza con cinco; si falla, el doble; si acierta, vuelve a cinco. Si no le alcanza para doblar, pone lo que le queda |
| Sabúho, el búho | `buho` | Veinte de cada cien que tenga |
| Loreco, el loro | `eco` | Veinte de cada cien, y pide lo que salió en el lanzamiento anterior (el primero, cara) |
| Paluz, la paloma | `paloma` | La mitad de lo que tiene |
| Dazar | `dado` | Una parte al azar de lo que tiene, distinta cada vez |
| Tibrón, el tiburón | `tiburon` | Todo, en cada lanzamiento |

Todos menos Loreco piden siempre cara.

El programa usa palabras más técnicas que el video: lo que el video llama «arriesgar» está escrito como `apuesta`, la gente de cada personaje como `seguidores` y el vecino del medio como `MEDIANA` (en las cuentas, `median`).

## Experimento 03 · Talento contra suerte

Una cuadrícula de 201 por 201 casillas con 1.000 vecinos que no se mueven. Todos empiezan con 10 monedas. Cada vecino tiene un talento entre 0 y 1, repartido en campana: la mayoría cerca de 0,6 y pocos muy lejos (media 0,6 y desviación 0,1; la desviación dice cuánto se separan de la media). Por la cuadrícula andan 500 golpes: 250 golpes de suerte y 250 golpes de mala suerte. Cada medio año, cada golpe avanza 2 casillas hacia un lado elegido al azar; la cuadrícula no tiene bordes: lo que sale por un lado entra por el de enfrente. Una vida dura 40 años, es decir, 80 medios años.

Si un golpe de suerte pasa a una casilla o menos de un vecino, ese vecino puede doblar sus monedas: lo consigue con una probabilidad igual a su talento (con talento 0,9, aprovecha 90 de cada 100 golpes de suerte). Si le pasa un golpe de mala suerte, pierde la mitad de sus monedas, tenga el talento que tenga. Nadie puede hacer nada más: el talento solo sirve para aprovechar la suerte.

Los ocho personajes son ocho de esos 1.000 vecinos. Lo único que los distingue es su talento:

| En el video | En el programa | Cuánto talento tiene en el experimento 03 |
| --- | --- | --- |
| Sabúho, el búho | `buho` | Aprovecha 90 de cada 100 golpes de suerte |
| Migú, la hormiga | `hormiga` | Aprovecha 80 de cada 100 golpes de suerte |
| Tibrón, el tiburón | `tiburon` | Aprovecha 70 de cada 100 golpes de suerte |
| Zorín, el zorro | `zorro` | Aprovecha 65 de cada 100 golpes de suerte |
| Loreco, el loro | `eco` | Aprovecha 60 de cada 100 golpes de suerte |
| Paluz, la paloma | `paloma` | Aprovecha 55 de cada 100 golpes de suerte |
| Muroca, la mula | `mula` | Aprovecha 50 de cada 100 golpes de suerte |
| Dazar | `dado` | Aprovecha 30 de cada 100 golpes de suerte |

Además de la vida que se ve en el video, se calculan mil vidas más, cada una con otra cuadrícula y otros golpes (las mil vidas). Queda primero el que, en promedio, quede más arriba entre los ocho en esas mil vidas, según las monedas con que acaba cada uno; si dos quedan igual, se desempata por su vida del medio (se ponen sus mil vidas en fila, de la más rica a la más pobre, y se mira la que queda en el centro).

El programa usa palabras más técnicas que el video: los vecinos están escritos como «peones» (y sus monedas, como `cap`), los golpes de suerte y de mala suerte como «fichas» verdes y rojas (`ev`, `buena`), cada medio año como un «turno» y las mil vidas como `REPLICAS` (réplicas, es decir, repeticiones).

## Cómo repetirlo

Hace falta Python 3.11 o posterior y la biblioteca NumPy (`pip install numpy`). El experimento 03 necesita además la biblioteca SciPy (`pip install numpy scipy`). Una biblioteca es un paquete de piezas ya hechas que el programa usa.

```
cd programa
python liga.py 1
python liga.py 2
python liga.py 3
```

Cada línea calcula un experimento y vuelve a escribir su archivo en `resultados/`.

- `python liga.py 1` tarda unos segundos. Calcula la prueba que se ve en el video 01 (número de prueba, o semilla, 1001), la repite 200 veces con otras semillas y vuelve a escribir `resultados/ep01.json`.
- `python liga.py 2` tarda menos de un minuto. Calcula la prueba que se ve en el video 02 (semilla 1002), la repite 300 veces con otros lanzamientos y vuelve a escribir `resultados/ep02.json`.
- `python liga.py 3` tarda menos de un minuto. Calcula la vida que se ve en el video 03 (semilla 1003), la repite 1.000 veces con otras cuadrículas y otros golpes (las mil vidas) y vuelve a escribir `resultados/ep03.json`.

Con Python 3.11, NumPy 2.4 y SciPy 1.17 los tres archivos de resultados salen idénticos a los publicados, letra por letra.

Para probar otra cosa, cambia las reglas y vuelve a ejecutarlo: en `programa/ep01.py`, las monedas de cada trato (`PAGO`); en `programa/ep02.py`, cuántas veces sale cara (`P = 0.6`) o cuánto arriesga cada personaje; en `programa/ep03.py`, cuántos golpes hay en la cuadrícula (`EV = 500`: la mitad de suerte y la mitad de mala suerte), cuánto dura la vida (`T = 80`, contada en medios años: 80 son 40 años), cuántos vecinos hay (`N = 1000`) o el talento de cada personaje (`TALENTO`).

## De dónde sale cada experimento

**Experimento 01**

- Axelrod, R. (1980). Effective Choice in the Prisoner's Dilemma. *Journal of Conflict Resolution*, 24(1), 3-25.
- Axelrod, R. (1980). More Effective Choice in the Prisoner's Dilemma. *Journal of Conflict Resolution*, 24(3), 379-403.
- Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.

**Experimento 02**

- Kelly, J. L. (1956). A New Interpretation of Information Rate. *Bell System Technical Journal*, 35(4), 917-926.
- Haghani, V. y Dewey, R. (2016). Rational Decision-Making under Uncertainty: Observed Betting Patterns on a Biased Coin. Documento de trabajo, SSRN 2856963 (texto completo: arXiv 1701.01427).

**Experimento 03**

- Pluchino, A., Biondo, A. E. y Rapisarda, A. (2018). Talent versus Luck: The Role of Randomness in Success and Failure. *Advances in Complex Systems*, 21(3-4), 1850014 (texto completo: arXiv 1802.07068). Premio Ig Nobel de Economía 2022 (el Ig Nobel es un premio a investigaciones que primero hacen reír y después hacen pensar).

Es una simulación, no el mundo: no demuestra nada sobre personas reales y no es un consejo de dinero.

## Permiso de uso

Puedes copiar, cambiar y usar estos programas para lo que quieras, citando al canal «La Vida a Prueba» (licencia MIT, en el archivo `LICENSE`).
