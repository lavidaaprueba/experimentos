"""EP03 · Talento contra suerte (modelo de Pluchino, Biondo y Rapisarda)."""
import numpy as np
from scipy.spatial import cKDTree
from liga import JUGADORES

ID = 3
TITULO = "Talento contra suerte"
MODELO = "Modelo «Talent vs Luck»: 1.000 carreras de 40 años con golpes de suerte y de mala suerte"
FUENTE = ("Pluchino, A., Biondo, A. E. y Rapisarda, A. (2018). Talent versus Luck: The Role of Randomness in Success and Failure. "
          "Advances in Complex Systems 21(3-4), 1850014. Premio Ig Nobel de Economía 2022.")
REGLAS = """Un tablero de 201 x 201 casillas con 1.000 peones quietos. Todos empiezan con 10 monedas.
El talento de cada peón va de 0 a 1 y se reparte en campana: media 0,6 y desviación 0,1 (la mayoría, cerca de la media).
Por el tablero vagan 500 fichas: 250 verdes (suerte) y 250 rojas (mala suerte). Cada medio año se mueven 2 casillas en una dirección al azar.
La partida dura 40 años: 80 turnos. Si una ficha verde pasa a menos de 1 casilla de un peón, este DOBLA su dinero, pero solo con probabilidad igual a su talento.
Si le pasa una roja, pierde la MITAD. Nadie puede hacer nada más: el talento solo sirve para aprovechar la suerte.
Los ocho jugadores son ocho de esos 1.000 peones. Solo cambia su talento: Sabúho 0,90; Migú 0,80; Tibrón 0,70; Zorín 0,65; Loreco 0,60; Paluz 0,55; Muroca 0,50; Dazar 0,30."""
REPLICAS = 1000
TALENTO = {"buho": 0.90, "hormiga": 0.80, "tiburon": 0.70, "zorro": 0.65, "eco": 0.60, "paloma": 0.55, "mula": 0.50, "dado": 0.30}
N, EV, L, T = 1000, 500, 201.0, 80


def jugar(seed, detalle=False, grabar=None):
    """grabar: si se pasa un diccionario, se guardan las posiciones de las fichas, el capital de los 1.000 peones en
    cada turno y cada golpe (turno, peón, tipo, si lo aprovechó)."""
    rng = np.random.default_rng(seed)
    tal = np.clip(rng.normal(0.6, 0.1, N), 0, 1)
    for i, j in enumerate(JUGADORES):
        tal[i] = TALENTO[j]
    pos = rng.random((N, 2)) * L
    ev = rng.random((EV, 2)) * L
    buena = np.arange(EV) < EV // 2
    cap = np.full(N, 10.0)
    nb, nm = np.zeros(N, int), np.zeros(N, int)
    arbol = cKDTree(pos, boxsize=L)
    hist = np.zeros((T + 1, 8)); hist[0] = 10.0
    if grabar is not None:
        g_ev = np.empty((T + 1, EV, 2), np.float32); g_ev[0] = ev
        g_cap = np.empty((T + 1, N)); g_cap[0] = cap
        g_golpes = []
    for t in range(T):
        ang = rng.random(EV) * 2 * np.pi
        ev = (ev + 2 * np.c_[np.cos(ang), np.sin(ang)]) % L
        for k, cerca in enumerate(arbol.query_ball_point(ev, 1.0)):
            for i in cerca:
                if buena[k]:
                    nb[i] += 1
                    usa = rng.random() < tal[i]
                    if usa:
                        cap[i] *= 2
                else:
                    nm[i] += 1
                    usa = True
                    cap[i] /= 2
                if grabar is not None:
                    g_golpes.append((t + 1, int(i), int(buena[k]), int(usa), k))
        hist[t + 1] = cap[:8]
        if grabar is not None:
            g_ev[t + 1] = ev
            g_cap[t + 1] = cap
    scores = {j: float(cap[i]) for i, j in enumerate(JUGADORES)}
    if grabar is not None:
        grabar.update({"posiciones": pos, "talento": tal, "ficha_buena": buena, "fichas": g_ev, "capital": g_cap,
                       "golpes": np.array(g_golpes, dtype=np.int32).reshape(-1, 5), "suertes": nb, "malas": nm})
    datos = {}
    if detalle:
        o = np.argsort(-cap)
        top = int(o[0])
        datos = {
            "mas_rico": {"capital": float(cap[top]), "talento": float(tal[top]), "suertes": int(nb[top]), "malas": int(nm[top]),
                         "puesto_por_talento_entre_1000": int((tal > tal[top]).sum() + 1)},
            "mas_talentoso_de_los_1000": {"talento": float(tal.max()), "capital": float(cap[tal.argmax()]), "puesto_riqueza": int((cap > cap[tal.argmax()]).sum() + 1)},
            "los_20_mas_ricos_tienen_pct_del_total": round(float(cap[o[:20]].sum() / cap.sum() * 100), 1),
            "el_20pct_mas_rico_tiene_pct": round(float(cap[o[:200]].sum() / cap.sum() * 100), 1),
            "peones_con_menos_de_10_monedas_pct": round(float((cap < 10).mean() * 100), 1),
            "ocho": {j: {"talento": TALENTO[j], "capital": float(cap[i]), "suertes": int(nb[i]), "malas": int(nm[i]),
                         "puesto_entre_1000": int((cap > cap[i]).sum() + 1)} for i, j in enumerate(JUGADORES)},
            "serie_ocho_cada_5_anos": {j: [float(x) for x in hist[::10, i]] for i, j in enumerate(JUGADORES)},
        }
    return {"scores": scores, "datos": datos}
