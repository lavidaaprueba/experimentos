"""EP06 · La ciudad que se dividió sola (modelo de segregación de Schelling, ocho ciudades)."""
import numpy as np
from liga import JUGADORES

ID = 6
TITULO = "La ciudad que se dividió sola"
MODELO = "Modelo de segregación de Schelling: ocho ciudades de 50 x 50 con ocho formas de elegir vecinos"
FUENTE = ("Schelling, T. C. (1971). Dynamic Models of Segregation. Journal of Mathematical Sociology 1(2), 143-186; "
          "Schelling, T. C. (1978). Micromotives and Macrobehavior. Norton. Premio Nobel de Economía 2005.")
REGLAS = """Ocho ciudades idénticas de 50 x 50 casas. En cada una: 2.250 peones (la mitad REDONDOS y la mitad CUADRADOS) y 250 casas vacías, repartidos al azar.
Al empezar, cada peón tiene de media la mitad de sus vecinos de su misma forma: ciudad totalmente mezclada.
Cada peón mira a sus vecinos (las 8 casas de alrededor). Si no está contento, se muda a una casa vacía donde sí lo esté
(prueba hasta 30 casas vacías al azar; si ninguna le sirve, se queda en la última que probó). La partida dura 60 semanas.
En cada ciudad TODOS los peones siguen la regla de un jugador:
Paluz: le da igual la forma de sus vecinos. Migú: pide que al menos 1 de cada 5 vecinos sea de su forma. Loreco: pide 1 de cada 3.
Muroca: pide la mitad. Tibrón: pide 3 de cada 4. Zorín: pide 1 de cada 3 y, al mudarse, elige de las 30 casas la que tiene MÁS vecinos de su forma.
Sabúho: busca la mezcla; solo está contento si entre el 30 % y el 70 % de sus vecinos es de su forma.
Dazar: pide 1 de cada 3 pero, además, cada semana la mitad de los peones se muda al azar, esté contenta o no.
Puntuación de cada ciudad: MEZCLA final (100 menos el porcentaje medio de vecinos de la misma forma) menos el porcentaje de peones descontentos al final."""
REPLICAS = 20
L, VACIAS, SEMANAS = 50, 250, 60
VEC = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
MIN = {"paloma": 0.0, "hormiga": 0.2, "eco": 1 / 3, "mula": 0.5, "tiburon": 0.75, "zorro": 1 / 3, "buho": 0.30, "dado": 1 / 3}


def ciudad(j, rng, detalle=False, grabar=None):
    """grabar: si se pasa un diccionario, se guardan la ciudad completa al final de cada semana, la identidad de cada
    vecino y cada mudanza (semana, vecino, origen, destino, forma, vecinos iguales antes y después, si estaba contento)."""
    n = L * L - VACIAS
    celdas = rng.permutation(L * L)
    g = np.zeros(L * L, int)
    g[celdas[:n // 2]], g[celdas[n // 2:n]] = 1, 2
    g = g.reshape(L, L)
    if grabar is not None:
        ident = np.full(L * L, -1, np.int32)
        ident[celdas[:n]] = np.arange(n)
        ident = ident.reshape(L, L)
        grabar.update({"rejillas": [g.astype(np.int8)], "ids": [ident.copy()], "mudanzas": []})

    def afin(y, x, color):
        ig = ot = 0
        for dy, dx in VEC:
            v = g[(y + dy) % L, (x + dx) % L]
            if v == color: ig += 1
            elif v: ot += 1
        return ig / (ig + ot) if ig + ot else 1.0

    def contento(y, x, color):
        a = afin(y, x, color)
        if j == "buho":
            return 0.30 - 1e-9 <= a <= 0.70 + 1e-9
        return a >= MIN[j] - 1e-9

    def medir():
        ys, xs = np.nonzero(g)
        a = [afin(int(y), int(x), int(g[y, x])) for y, x in zip(ys, xs)]
        d = [not contento(int(y), int(x), int(g[y, x])) for y, x in zip(ys, xs)]
        return float(np.mean(a) * 100), float(np.mean(d) * 100)

    serie, mudanzas = [], 0
    if detalle:
        i0, d0 = medir()
        serie.append({"semana": 0, "misma_forma_pct": round(i0, 1), "descontentos_pct": round(d0, 1)})
    for s in range(1, SEMANAS + 1):
        ys, xs = np.nonzero(g)
        for o in rng.permutation(len(ys)):
            y, x = int(ys[o]), int(xs[o])
            color = int(g[y, x])
            if color == 0:
                continue
            ok = contento(y, x, color)
            if ok and not (j == "dado" and rng.random() < 0.5):
                continue
            vy, vx = np.nonzero(g == 0)
            cand = rng.permutation(len(vy))[:30]
            if grabar is not None:
                a_antes = afin(y, x, color)
            g[y, x] = 0
            dest, mejor = None, -1.0
            for c in cand:
                cy, cx = int(vy[c]), int(vx[c])
                if j == "zorro":
                    a = afin(cy, cx, color)
                    if a > mejor:
                        mejor, dest = a, (cy, cx)
                elif j == "dado" and ok:
                    dest = (cy, cx); break
                elif contento(cy, cx, color):
                    dest = (cy, cx); break
            if dest is None:
                dest = (int(vy[cand[-1]]), int(vx[cand[-1]]))
            g[dest] = color
            mudanzas += 1
            if grabar is not None:
                quien = int(ident[y, x]); ident[y, x] = -1; ident[dest] = quien
                grabar["mudanzas"].append((s, quien, y, x, dest[0], dest[1], color, round(a_antes, 4),
                                           round(afin(dest[0], dest[1], color), 4), int(ok)))
        if grabar is not None:
            grabar["rejillas"].append(g.astype(np.int8)); grabar["ids"].append(ident.copy())
        if detalle and s in (1, 2, 3, 5, 10, 20, 40, 60):
            i, d = medir()
            serie.append({"semana": s, "misma_forma_pct": round(i, 1), "descontentos_pct": round(d, 1)})
    i, d = medir()
    return i, d, mudanzas, serie


def jugar(seed, detalle=False, grabar=None):
    scores, datos = {}, {}
    for k, j in enumerate(JUGADORES):
        gk = {} if grabar is not None else None
        i, d, m, serie = ciudad(j, np.random.default_rng(seed * 100 + k), detalle, gk)
        if grabar is not None:
            grabar[j] = gk
        scores[j] = float(100 - i - d)
        if detalle:
            datos[j] = {"vecinos_de_la_misma_forma_al_final_pct": round(i, 1), "descontentos_al_final_pct": round(d, 1),
                        "mudanzas_totales": m, "por_semana": serie}
    return {"scores": scores, "datos": datos}
