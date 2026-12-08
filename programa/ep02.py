"""EP02 · La moneda del 60 % (criterio de Kelly y ruina del apostador)."""
import numpy as np
from liga import JUGADORES

ID = 2
TITULO = "La moneda del 60 %"
MODELO = "Apuestas repetidas con ventaja: fracción de Kelly frente a apostar de más o de menos"
FUENTE = ("Kelly, J. L. (1956). A New Interpretation of Information Rate. Bell System Technical Journal 35(4), 917-926; "
          "Haghani, V. y Dewey, R. (2016). Rational Decision-Making under Uncertainty: Observed Betting Patterns on a Biased Coin. SSRN 2856963.")
REGLAS = """Una moneda trucada: sale CARA el 60 % de las veces. Si aciertas, ganas lo apostado; si fallas, lo pierdes.
Cada jugador tiene 1.250 seguidores. Cada seguidor empieza con 100 monedas, lanza su propia moneda 200 veces y aplica la estrategia de su jugador.
Quien baja de 1 moneda queda arruinado y no vuelve a jugar. La puntuación del jugador es la fortuna MEDIANA de sus seguidores (la del seguidor que queda justo en el medio).
Tibrón: lo apuesta todo a cara en cada lanzamiento. Paluz: apuesta la mitad de lo que tiene. Sabúho: apuesta el 20 % (la fracción de Kelly: 2 x 0,60 - 1).
Migú: apuesta el 5 %. Muroca: apuesta siempre 10 monedas fijas. Zorín: martingala; empieza con 5 monedas y dobla la apuesta tras cada fallo; tras un acierto vuelve a 5.
Loreco: apuesta el 20 % a lo que salió en el lanzamiento anterior (el primero, a cara). Dazar: apuesta a cara una fracción al azar entre 0 y 100 % cada vez."""
REPLICAS = 300
N, T, P = 1250, 200, 0.6


def jugar(seed, detalle=False, grabar=None):
    """grabar: si se pasa un diccionario, se guarda la fortuna de cada seguidor en cada lanzamiento (para el montaje)."""
    rng = np.random.default_rng(seed)
    scores, datos = {}, {}
    ruina, serie, p10, p90, media = {}, {}, {}, {}, {}
    for j in JUGADORES:
        cara = rng.random((N, T)) < P
        w = np.full(N, 100.0)
        vivo = np.ones(N, bool)
        prox = np.full(N, 5.0)                 # zorro
        med = [100.0]
        hist = np.empty((T + 1, N), np.float32) if grabar is not None else None
        if hist is not None:
            hist[0] = w
        for t in range(T):
            c = cara[:, t]
            if j == "tiburon":
                ap, acierta = w.copy(), c
            elif j == "paloma":
                ap, acierta = 0.5 * w, c
            elif j == "buho":
                ap, acierta = 0.2 * w, c
            elif j == "hormiga":
                ap, acierta = 0.05 * w, c
            elif j == "mula":
                ap, acierta = np.minimum(10.0, w), c
            elif j == "zorro":
                ap, acierta = np.minimum(prox, w), c
            elif j == "eco":
                previo = cara[:, t - 1] if t > 0 else np.ones(N, bool)
                ap, acierta = 0.2 * w, (c == previo)
            elif j == "dado":
                ap, acierta = rng.random(N) * w, c
            ap = np.where(vivo, ap, 0.0)
            w = np.where(acierta, w + ap, w - ap)
            if j == "zorro":
                prox = np.where(acierta, 5.0, prox * 2)
            vivo &= w >= 1.0
            w = np.where(vivo, w, 0.0)
            if hist is not None:
                hist[t + 1] = w
            med.append(float(np.median(w)))
        scores[j] = float(np.median(w))
        if grabar is not None:
            grabar[j] = {"riqueza": hist, "final": w.copy(), "caras": cara.copy()}
        if detalle:
            ruina[j] = round(float((~vivo).mean() * 100), 2)
            serie[j] = [round(m, 1) for m in med[::10]]
            p10[j], p90[j], media[j] = float(np.percentile(w, 10)), float(np.percentile(w, 90)), float(w.mean())
            if j == "tiburon":
                datos["tiburon_ultimo_seguidor_vivo_lanzamiento"] = int(np.argmax(~cara, axis=1).max()) if (~cara).any(axis=1).all() else None
    if detalle:
        g = lambda f: 0.6 * np.log(1 + f) + 0.4 * np.log(1 - f)
        datos.update({
            "arruinados_pct": ruina, "p10": p10, "p90": p90, "media_aritmetica": media,
            "crecimiento_teorico_por_lanzamiento_pct": {"hormiga_5": round(float(np.expm1(g(0.05)) * 100), 3), "buho_20": round(float(np.expm1(g(0.2)) * 100), 3),
                                                        "paloma_50": round(float(np.expm1(g(0.5)) * 100), 3)},
            "fraccion_donde_el_crecimiento_se_vuelve_negativo": 0.389,
            "serie_mediana_cada_10": serie,
        })
    return {"scores": scores, "datos": datos}
