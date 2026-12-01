"""EP01 · Buenos contra malos (torneo del dilema del prisionero repetido)."""
import numpy as np
from liga import JUGADORES

ID = 1
TITULO = "Buenos contra malos"
MODELO = "Dilema del prisionero repetido: torneo todos contra todos y torneo ecológico"
FUENTE = ("Axelrod, R. (1980). Effective Choice in the Prisoner's Dilemma. Journal of Conflict Resolution 24(1), 3-25; "
          "Axelrod, R. (1984). The Evolution of Cooperation. Basic Books.")
REGLAS = """Cada duelo son 200 rondas. En cada ronda los dos eligen a la vez: COOPERAR o TRAICIONAR.
Los dos cooperan: 3 monedas cada uno. Los dos traicionan: 1 cada uno. Uno traiciona y el otro coopera: 5 para el traidor, 0 para el otro.
Todos juegan contra todos, también contra una copia de sí mismos. El torneo se repite 5 veces. Gana quien suma más monedas.
Paluz: coopera siempre. Tibrón: traiciona siempre. Loreco: empieza cooperando y luego repite lo que el otro hizo en la ronda anterior.
Muroca: coopera hasta la primera traición y desde ahí traiciona siempre. Migú: solo responde si la traicionan dos veces seguidas.
Zorín: traiciona en la ronda 1, coopera en la 2 y la 3; si el otro no se defendió, lo traiciona siempre; si se defendió, juega como Loreco.
Sabúho: si la ronda anterior le fue bien (3 o 5 monedas) repite jugada; si le fue mal (0 o 1), cambia. Dazar: lanza una moneda en cada ronda.
SEGUNDA PARTE (torneo ecológico): 100 generaciones. Cada estrategia empieza con el 12,5 % de la población y crece o encoge según las monedas que gana contra la población de ese momento."""
REPLICAS = 200
RONDAS, TORNEOS = 200, 5
PERDON = 0.0          # la partida 11 lo cambia a 1/3 en su segunda parte
PAGO = {(1, 1): (3, 3), (1, 0): (0, 5), (0, 1): (5, 0), (0, 0): (1, 1)}   # 1 = cooperar, 0 = traicionar


def decide(j, yo, el, rng):
    n = len(yo)
    if j == "paloma":
        return 1
    if j == "tiburon":
        return 0
    if j == "eco":
        if n == 0 or el[-1] == 1:
            return 1
        return 1 if (PERDON and rng.random() < PERDON) else 0      # Loreco generoso: perdona una traición con probabilidad PERDON
    if j == "mula":
        return 0 if 0 in el else 1
    if j == "hormiga":
        return 0 if n >= 2 and el[-1] == 0 and el[-2] == 0 else 1
    if j == "zorro":
        if n == 0:
            return 0
        if n in (1, 2):
            return 1
        if el[1] == 1 and el[2] == 1:
            return 0
        return el[-1]
    if j == "buho":
        if n == 0:
            return 1
        return yo[-1] if PAGO[(yo[-1], el[-1])][0] >= 3 else 1 - yo[-1]
    if j == "dado":
        return int(rng.random() < 0.5)
    raise ValueError(j)


def duelo(a, b, rng, ruido=0.0):
    """ruido: probabilidad de que una jugada salga al revés de lo decidido (un error o un malentendido)."""
    ha, hb, sa, sb = [], [], 0, 0
    for _ in range(RONDAS):
        x, y = decide(a, ha, hb, rng), decide(b, hb, ha, rng)
        if ruido:
            if rng.random() < ruido: x = 1 - x
            if rng.random() < ruido: y = 1 - y
        pa, pb = PAGO[(x, y)]
        ha.append(x); hb.append(y); sa += pa; sb += pb
    return sa, sb, ha, hb


def jugar(seed, detalle=False, ruido=0.0, grabar=None):
    """grabar: si se pasa un diccionario, se guardan en él todas las jugadas de todos los duelos (para el montaje).
    No cambia ningún resultado ni consume números al azar."""
    rng = np.random.default_rng(seed)
    tot = {j: 0.0 for j in JUGADORES}
    M = {a: {b: 0.0 for b in JUGADORES} for a in JUGADORES}       # monedas medias por ronda de a contra b
    for nt in range(TORNEOS):
        for i, a in enumerate(JUGADORES):
            for b in JUGADORES[i:]:
                sa, sb, ha, hb = duelo(a, b, rng, ruido)
                if grabar is not None:
                    grabar.setdefault("duelos", []).append({"torneo": nt + 1, "a": a, "b": b, "jugadas_a": list(ha), "jugadas_b": list(hb),
                                                           "monedas_a": sa, "monedas_b": sb})
                if a == b:
                    tot[a] += sa; M[a][a] += sa / RONDAS / TORNEOS
                else:
                    tot[a] += sa; tot[b] += sb
                    M[a][b] += sa / RONDAS / TORNEOS; M[b][a] += sb / RONDAS / TORNEOS
    scores = {j: tot[j] / TORNEOS for j in JUGADORES}
    datos = {}
    if detalle:
        p = np.full(8, 1 / 8)
        A = np.array([[M[a][b] for b in JUGADORES] for a in JUGADORES])
        serie = [p.copy()]
        for _ in range(100):
            f = A @ p
            p = p * f / (p @ f)
            serie.append(p.copy())
        serie = np.array(serie)
        if grabar is not None:
            grabar["serie_ecologico"] = serie * 100
            grabar["monedas_por_ronda"] = A
        datos = {
            "media_por_ronda": {a: {b: round(M[a][b], 3) for b in JUGADORES} for a in JUGADORES},
            "ecologico_gen": {g: {j: round(float(serie[g, i]) * 100, 2) for i, j in enumerate(JUGADORES)} for g in (0, 5, 10, 20, 30, 50, 100)},
            "ecologico_pico_tiburon": {"gen": int(serie[:, 1].argmax()), "pct": round(float(serie[:, 1].max()) * 100, 2)},
            "ecologico_pico_zorro": {"gen": int(serie[:, 4].argmax()), "pct": round(float(serie[:, 4].max()) * 100, 2)},
            "ecologico_extinciones_gen(<0.1%)": {j: (int(np.argmax(serie[:, i] < 0.001)) if (serie[:, i] < 0.001).any() else None) for i, j in enumerate(JUGADORES)},
            "serie_ecologico": np.round(serie * 100, 2),
            "puntuacion_maxima_posible_todo_cooperar": 3 * RONDAS * 8,
        }
    return {"scores": scores, "datos": datos}
