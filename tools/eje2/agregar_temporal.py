#!/usr/bin/env python3
"""agregar_temporal.py - BRAIN, 2026-11-29. Aplica las reglas de SELLO-EJE2-TEMPORAL.md a las 32 celdas.
Usa las funciones estadisticas del agregar.py del banco recurrente (welch, p_perm, p_normal, holm), sin tocarlas.
Uso: python3 agregar_temporal.py --celdas DIR --json SALIDA.json     |     python3 agregar_temporal.py --prueba"""
import argparse
import glob
import json
import os
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'brazo_s'))
import agregar as G  # noqa: E402

TAREAS = ["Rec4", "Rec10", "Xor14", "Xor28"]
BASE = {"Rec4": 1.0 / 3.0, "Rec10": 1.0 / 3.0, "Xor14": 1.0, "Xor28": 1.0}
BRAZOS = ["A", "F", "RB", "RW", "RS", "LB", "LW", "LS"]
SEMILLAS = 20
CONTRASTES = [
    ("T1", "RW", "RB", "piso: cableado congelado contra ruido congelado", "piso"),
    ("T2a", "RW", "RS", "cableado de la mosca contra su shuffle, tau fija", "cableado"),
    ("T2b", "LW", "LS", "cableado de la mosca contra su shuffle, tau liquida", "cableado"),
    ("T3", "LW", "RW", "tau liquida contra tau fija sobre el cableado de la mosca", "liquida_cableado"),
    ("T4", "A", "F", "memoria liquida contra la misma sin liquidez", "liquida_memoria"),
    ("I1", "LS", "RS", "tau liquida contra tau fija sobre el shuffle (informativo)", "info"),
]


def comparar(cel, b1, b2):
    """Devuelve (filas por tarea, p ajustados por Holm) para el contraste b1 contra b2."""
    filas, ps = [], []
    for t in TAREAS:
        if (t, b1) not in cel or (t, b2) not in cel:
            filas.append((t, None)); ps.append(1.0)
            continue
        x = np.array(cel[(t, b1)]["mse"]); y = np.array(cel[(t, b2)]["mse"])
        tw, df, pw = G.welch(x, y)
        _, pn = G.p_normal(x, y)
        pp = G.p_perm(x, y)
        filas.append((t, {"mean1": float(x.mean()), "mean2": float(y.mean()), "ratio": float(x.mean() / y.mean()),
                          "p_welch": pw, "p_perm": pp, "p_normal": pn, "n1": len(x), "n2": len(y)}))
        ps.append(pw)
    return filas, G.holm(ps)


def contar(filas, adj):
    """Cuenta gana, empata y pierde por p_welch <= 0,05 (la regla) y por Holm (informativo)."""
    c = {"gana": 0, "empata": 0, "pierde": 0, "medidas": 0, "holm_gana": 0, "holm_pierde": 0}
    res = {}
    for (t, f), ph in zip(filas, adj):
        if f is None:
            continue
        c["medidas"] += 1
        f["p_holm"] = ph
        sig = f["p_welch"] <= 0.05
        if sig and f["mean1"] < f["mean2"]:
            c["gana"] += 1; f["estado"] = "1 MEJOR"
        elif sig:
            c["pierde"] += 1; f["estado"] = "1 PEOR"
        else:
            c["empata"] += 1; f["estado"] = "indistinguibles"
        if ph <= 0.05 and f["mean1"] < f["mean2"]:
            c["holm_gana"] += 1
        elif ph <= 0.05:
            c["holm_pierde"] += 1
        res[t] = f
    return c, res


def texto(regla, c):
    """Texto del veredicto segun la regla sellada."""
    g, e, p, m = c["gana"], c["empata"], c["pierde"], c["medidas"]
    if m < 4:
        return "NO MEDIDO: faltan celdas, la regla pide las 4 tareas"
    if regla == "piso":
        return ("SOBREVIVE: el cableado congelado le gana al ruido en %d/4" % g if g >= 3 else
                "EL CABLEADO CONGELADO NO APORTA sobre el ruido en estas tareas: le gana solo en %d/4" % g)
    if regla == "cableado":
        if g >= 3:
            return "LA MOSCA PAGA en tareas temporales: le gana a su shuffle en %d/4" % g
        if e >= 3:
            return "PAGA LA SPARSITY, NO LA MOSCA: indistinguibles en %d/4" % e
        if p >= 3:
            return "EL CABLEADO REAL RINDE PEOR QUE SU SHUFFLE en %d/4" % p
        return "MIXTO: gana %d, empata %d, pierde %d" % (g, e, p)
    if regla == "liquida_cableado":
        return ("LA TAU LIQUIDA PAGA sobre el cableado de la mosca: gana en %d/4" % g if g >= 3 else
                "LA TAU LIQUIDA NO PAGA sobre el cableado de la mosca en estas tareas: gana %d, empata %d, pierde %d" % (g, e, p))
    if regla == "liquida_memoria":
        return ("la liquidez de la memoria paga: A le gana a F en %d/4" % g if g >= 3 else
                "la liquidez de la memoria no paga: A le gana a F en %d/4 (empata %d, pierde %d)" % (g, e, p))
    return "informativo: mejor %d, indistinguible %d, peor %d" % (g, e, p)


def principal(celdas, salida):
    cel = {}
    for path in sorted(glob.glob(os.path.join(celdas, "celda_*.json"))):
        d = json.load(open(path))
        cel[(d["tarea"], d["brazo"])] = d
    faltan = [t + "/" + b for t in TAREAS for b in BRAZOS if (t, b) not in cel]
    print("celdas encontradas=%d de %d" % (len(cel), len(TAREAS) * len(BRAZOS)))
    print("NO MEDIDO (celdas que faltan): " + (", ".join(faltan) if faltan else "ninguna"))
    cortas = [k for k, d in cel.items() if len(d["mse"]) != SEMILLAS]
    print("celdas con semillas distintas de %d: %s" % (SEMILLAS, cortas if cortas else "ninguna"))
    out = {"faltan": faltan, "contrastes": {}, "veredictos": {}, "resoluble": {}}
    print("")
    print("TABLA: MSE medio (sd) por tarea y brazo, %d semillas; predictor trivial entre corchetes" % SEMILLAS)
    print("tarea     " + "".join(b.rjust(18) for b in BRAZOS))
    for t in TAREAS:
        fila = ("%s[%.3f]" % (t, BASE[t])).ljust(15)
        for b in BRAZOS:
            fila += ("%.5f(%.5f)" % (cel[(t, b)]["mean"], cel[(t, b)]["sd"])).rjust(18) if (t, b) in cel else "NO MEDIDO".rjust(18)
        print(fila)
    print("")
    resueltas = 0
    for t in TAREAS:
        if (t, "A") in cel:
            ok = cel[(t, "A")]["mean"] <= 0.5 * BASE[t]
            out["resoluble"][t] = {"A_mean": cel[(t, "A")]["mean"], "trivial": BASE[t], "ok": bool(ok)}
            resueltas += int(ok)
            print("RESOLUBLE %s: A=%.5f contra trivial=%.5f -> %s" % (t, cel[(t, "A")]["mean"], BASE[t], "si" if ok else "NO"))
    resoluble = resueltas >= 3
    out["resoluble_global"] = bool(resoluble)
    print("CONTROL DE RESOLUBILIDAD: %d/4 tareas resueltas por el techo -> %s" % (resueltas, "PASA" if resoluble else "FALLA"))
    for cid, b1, b2, desc, regla in CONTRASTES:
        filas, adj = comparar(cel, b1, b2)
        c, res = contar(filas, adj)
        print("")
        print("%s  %s contra %s: %s" % (cid, b1, b2, desc))
        for t, f in res.items():
            print("  %-6s %s=%.5f %s=%.5f ratio=%.3fx p_welch=%.4f p_holm=%.4f p_perm=%.4f -> %s" % (
                t, b1, f["mean1"], b2, f["mean2"], f["ratio"], f["p_welch"], f["p_holm"], f["p_perm"], f["estado"]))
        v = texto(regla, c)
        if not resoluble and regla != "info":
            v = "SIN VEREDICTO: TAREAS NO RESUELTAS POR EL TECHO (el texto habria sido: " + v + ")"
        print("  VEREDICTO %s: %s" % (cid, v))
        out["contrastes"][cid] = {"b1": b1, "b2": b2, "conteo": c, "tareas": res}
        out["veredictos"][cid] = v
    with open(salida, "w", encoding="utf-8") as f:
        json.dump(out, f, sort_keys=True)
    print("")
    print("RESUMEN_VEREDICTOS " + json.dumps(out["veredictos"], ensure_ascii=True, sort_keys=True))
    return out


def _celda(t, b, media, sd, rng):
    return {"tarea": t, "brazo": b, "mse": [float(x) for x in rng.normal(media, sd, SEMILLAS)],
            "mean": media, "sd": sd}


def prueba():
    """Tres escenarios sinteticos: el cableado paga, empate y techo que no resuelve. Cada uno tiene que dar su veredicto."""
    rng = np.random.default_rng(5)
    fallos = []
    for nombre, mw, ms, mrb, ma, esperado in (
            ("paga", 0.10, 0.20, 0.30, 0.02, "LA MOSCA PAGA"),
            ("empate", 0.20, 0.20, 0.30, 0.02, "PAGA LA SPARSITY"),
            ("no_resuelta", 0.20, 0.20, 0.30, 0.90, "SIN VEREDICTO")):
        d = tempfile.mkdtemp()
        for t in TAREAS:
            esc = BASE[t]
            for b in BRAZOS:
                m = {"RW": mw, "LW": mw, "RS": ms, "LS": ms, "RB": mrb, "LB": mrb, "A": ma, "F": 0.5}[b] * esc
                json.dump(_celda(t, b, m, 0.01 * esc, rng), open(os.path.join(d, "celda_%s_%s.json" % (t, b)), "w"))
        out = principal(d, os.path.join(d, "r.json"))
        v = out["veredictos"]["T2a"]
        ok = esperado in v
        print("PRUEBA %s: T2a -> %s [%s]" % (nombre, v[:60], "PASS" if ok else "FALLA"))
        if not ok:
            fallos.append(nombre)
    print("PRUEBA " + ("PASS" if not fallos else "FALLA " + str(fallos)))
    return 0 if not fallos else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--celdas")
    ap.add_argument("--json")
    ap.add_argument("--prueba", action="store_true")
    a = ap.parse_args()
    if a.prueba:
        sys.exit(prueba())
    principal(a.celdas, a.json)
