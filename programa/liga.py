"""Núcleo de la Liga del Tablero: jugadores, clasificación, réplicas y escritura de resultados.

Cada experimento vive en programa/epNN.py (en esta misma carpeta) y define:
    ID, TITULO, MODELO, FUENTE, REGLAS (texto de la tarjeta de reglas), REPLICAS (int)
    jugar(seed: int, detalle: bool = False) -> {"scores": {jugador: float}, "datos": {...}}
"scores": cuanto más alto, mejor. "datos" (solo con detalle=True): series e hitos para el guion y el montaje.

    cd programa
    python liga.py 1            # juega el experimento 01 y vuelve a escribir resultados/ep01.json
    python liga.py 2            # lo mismo con 2, 3 y 6: cada número juega su experimento y escribe su resultados/epNN.json
"""
from __future__ import annotations

import importlib
import json
import sys
import time
from pathlib import Path

import numpy as np

JUGADORES = ["hormiga", "tiburon", "eco", "paloma", "zorro", "dado", "buho", "mula"]
NOMBRE = {"hormiga": "Migú", "tiburon": "Tibrón", "eco": "Loreco", "paloma": "Paluz",
          "zorro": "Zorín", "dado": "Dazar", "buho": "Sabúho", "mula": "Muroca"}
PUNTOS = [10, 8, 6, 5, 4, 3, 2, 1]          # del 1.º al 8.º; las finales (10, 20, 30) valen doble
FINALES = {10, 20, 30}
RAIZ = Path(__file__).resolve().parents[1]
RES = RAIZ / "resultados"


def rangos(scores: dict) -> dict:
    """Puesto de cada jugador (1 = mejor). Los empates comparten el puesto medio."""
    v = np.array([scores[j] for j in JUGADORES], dtype=float)
    orden = (-v).argsort(kind="stable")
    r = np.empty(len(v))
    r[orden] = np.arange(1, len(v) + 1)
    for x in np.unique(v):
        m = np.isclose(v, x, rtol=1e-9, atol=1e-9)
        r[m] = r[m].mean()
    return {j: float(r[i]) for i, j in enumerate(JUGADORES)}


def limpiar(o):
    if isinstance(o, dict):
        return {str(k): limpiar(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [limpiar(v) for v in o]
    if isinstance(o, np.ndarray):
        return limpiar(o.tolist())
    if isinstance(o, (np.floating, float)):
        return round(float(o), 4)
    if isinstance(o, (np.integer,)):
        return int(o)
    return o


def correr(num: int) -> dict:
    mod = importlib.import_module(f"ep{num:02d}")
    t0 = time.time()
    oficial = mod.jugar(1000 + num, detalle=True)
    n = mod.REPLICAS
    rk = {j: [] for j in JUGADORES}
    sc = {j: [] for j in JUGADORES}
    for s in range(n):
        r = mod.jugar(s)
        rr = rangos(r["scores"])
        for j in JUGADORES:
            rk[j].append(rr[j])
            sc[j].append(r["scores"][j])
    rank_medio = {j: float(np.mean(rk[j])) for j in JUGADORES}
    # la liga puntúa por el puesto medio en las réplicas (menor = mejor); desempate: mediana de la puntuación
    orden = sorted(JUGADORES, key=lambda j: (round(rank_medio[j], 6), -float(np.median(sc[j]))))
    mult = 2 if num in FINALES else 1
    # empate exacto (mismo puesto medio y misma mediana): los empatados se reparten los puntos de sus puestos
    clave = [(round(rank_medio[j], 4), round(float(np.median(sc[j])), 6)) for j in orden]
    puntos, i = {}, 0
    while i < 8:
        k = i
        while k + 1 < 8 and clave[k + 1] == clave[i]:
            k += 1
        media_p = sum(PUNTOS[i:k + 1]) / (k - i + 1)
        for q in range(i, k + 1):
            puntos[orden[q]] = round(media_p * mult, 2)
        i = k + 1
    out = {
        "ep": num, "titulo": mod.TITULO, "modelo": mod.MODELO, "fuente": mod.FUENTE, "reglas": mod.REGLAS,
        "oficial": {"semilla": 1000 + num, "scores": oficial["scores"], "puestos": rangos(oficial["scores"]),
                    "datos": oficial.get("datos", {})},
        "replicas": {"n": n, "puesto_medio": rank_medio,
                     "gana_pct": {j: float(np.mean(np.array(rk[j]) <= 1.0001) * 100) for j in JUGADORES},
                     "mediana": {j: float(np.median(sc[j])) for j in JUGADORES},
                     "media": {j: float(np.mean(sc[j])) for j in JUGADORES},
                     "p10": {j: float(np.percentile(sc[j], 10)) for j in JUGADORES},
                     "p90": {j: float(np.percentile(sc[j], 90)) for j in JUGADORES}},
        "clasificacion": orden, "puntos": puntos,
    }
    RES.mkdir(exist_ok=True)
    # el archivo no guarda el tiempo de ejecución: así dos ejecuciones dan un archivo idéntico, byte a byte
    (RES / f"ep{num:02d}.json").write_text(json.dumps(limpiar(out), ensure_ascii=False, indent=1), encoding="utf-8")
    out["segundos"] = round(time.time() - t0, 1)
    return out


def resumen(o: dict) -> str:
    L = [f"=== EP{o['ep']:02d} · {o['titulo']}  ({o['replicas']['n']} réplicas, {o['segundos']} s)"]
    L.append("  LIGA (puesto medio en réplicas): " + " > ".join(f"{j}[{o['replicas']['puesto_medio'][j]:.2f}|{o['puntos'][j]}p]" for j in o["clasificacion"]))
    of = o["oficial"]
    L.append("  OFICIAL: " + " > ".join(f"{j}={of['scores'][j]:.4g}" for j in sorted(JUGADORES, key=lambda j: of["puestos"][j])))
    L.append("  gana%: " + ", ".join(f"{j} {o['replicas']['gana_pct'][j]:.1f}" for j in JUGADORES))
    L.append("  mediana: " + ", ".join(f"{j} {o['replicas']['mediana'][j]:.4g}" for j in JUGADORES))
    for k, v in of["datos"].items():
        if k.startswith("serie"):
            continue
        s = json.dumps(limpiar(v), ensure_ascii=False)
        L.append(f"  · {k}: {s[:600]}")
    return "\n".join(L)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for a in sys.argv[1:]:
        print(resumen(correr(int(a))))
