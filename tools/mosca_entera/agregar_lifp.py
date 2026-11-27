#!/usr/bin/env python3
"""H_LIFPROPIO, agregado y veredictos contra las bandas del sello (SELLO-LIFPROPIO-YAMADA.md, 2dc6359, secciones 5, 6 y 8).

Lee lifp_real.json (+ _top.npz) y lifp_SHUF_*_k*.json (+ _top.npz) de --dir, y la S_LIF de la 049 (--lif).
Reusa jaccard, banda_nulos y banda_diferencia de agregar_mosca_entera.py (las mismas funciones que decidieron la 049 y la 051).
  Controles   PIN (md5 de cada trabajo), CALIB_REAL, CTRL_UMB051, CTRL_TASA049 y CTRL_DISTINTA (los calcula el instrumento en el
              real), y J_COHERENTE (el J que guardo el instrumento coincide con el que recalcula este agregador desde los top).
              Si alguno falla, las tres hipotesis quedan NO_MEDIDO.
  H_LIFP_MN9       r_MN9 real > 0 y mayor que los 40 de cada familia: SOSTENIDA; r <= 0 o >= 5 nulos de alguna familia
                   iguales o mayores: REFUTADA; resto SIN_DECIDIR.
  H_LIFP_CONJUNTO  J real contra los 40 de cada familia, mismas bandas sin signo.
  H_LIFP_GANA      J(LIFP) - J(UMB real de la 051 = 0,33195020746887965): >= +0,05 SOSTENIDA; <= 0 REFUTADA; resto SIN_DECIDIR.
  H_LIFP_K32       descriptiva: r_MN9 y Activas de SHUF_G k32 contra el real, desbocados, latencia. No decide.
Con --humo todo sale marcado HUMO (numeros sin valor).
Uso: python3 agregar_lifp.py --dir D --lif L [--humo]
"""
import argparse
import glob
import hashlib
import json
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import agregar_mosca_entera as ag  # noqa: E402

J_UMB_051 = 0.33195020746887965
MD5 = {"conn": "3d802fd542b5d18570ba1ba0bb0abed9", "annot": "719904abad876c68ace1b5690c9b9b63",
       "comp": "031a4b6eac490bda17c75b65ccaa7906", "lif": "f6383d18a0e05efb65696175949df9fa"}
CTRLS_REAL = ("CALIB_REAL", "CTRL_UMB051", "CTRL_TASA049", "CTRL_DISTINTA")
TOL_J = 1e-12


def pr(s, f=None):
    print(s, flush=True)
    if f is not None:
        f.write(s + chr(10))


def md5(ruta):
    return hashlib.md5(open(ruta, "rb").read()).hexdigest()


def controles(real, nulos_json, j_coherente):
    """PIN + los cuatro controles del real + J_COHERENTE. Devuelve dict con cada uno y ok."""
    pins = [real["md5"]] + [d["md5"] for d in nulos_json]
    c = {"PIN": all(p.get(k) == v for p in pins for k, v in MD5.items())}
    for k in CTRLS_REAL:
        c[k] = bool(real["controles"].get(k, False))
    c["J_COHERENTE"] = bool(j_coherente)
    c["ok"] = all(c.values())
    return c


def veredictos(ok, mn9_real, mn9_nulos, j_real, j_nulos, j_umb=J_UMB_051):
    v = {}
    if not ok:
        v["MN9"] = v["CONJUNTO"] = v["GANA"] = "NO_MEDIDO"
        return v
    v["MN9"], v["MN9_ge"] = ag.banda_nulos(mn9_real, mn9_nulos, True)
    v["CONJUNTO"], v["CONJUNTO_ge"] = ag.banda_nulos(j_real, j_nulos, False)
    v["GANA_d"] = j_real - j_umb
    v["GANA"] = ag.banda_diferencia(v["GANA_d"], 0.05)
    return v


def lectura(v, mn9_real):
    """Seccion 8 del sello."""
    h = v.get("MN9")
    if h == "SOSTENIDA":
        s = "con un LIF propio y theta fijo, el cableado real lleva el azucar a MN9 mejor que 80 barajados"
        if v.get("CONJUNTO") == "SOSTENIDA":
            s += "; con CONJUNTO SOSTENIDA se puede sellar la destilacion"
    elif h == "REFUTADA" and not mn9_real > 0:
        s = "MN9 no se enciende ni con espiga y reinicio; el reflejo del LIF de Shiu depende de algo que la tasa y esta espiga no tienen"
    elif h == "REFUTADA":
        s = ("theta fijo deja a nulos mas excitables prender MN9 sin el cableado real: no es especifico "
             "(la 051 ya mostro que SHUF_G prende una mediana de 924 contra 134 con theta del real fijo)")
    elif h == "SIN_DECIDIR":
        s = "80 nulos no lo resuelven; no se agregan nulos despues de ver"
    else:
        return "sin lectura (%s)" % h
    if v.get("GANA") == "REFUTADA":
        s += ". GANA REFUTADA: la espiga y el reinicio no agregan nada medible sobre el umbral con esta lectura (ver riesgo 1 del sello)"
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--lif", required=True)
    ap.add_argument("--humo", action="store_true")
    a = ap.parse_args()
    log = open(os.path.join(a.dir, "agregado_lifp.log"), "w")
    tag = "_HUMO" if a.humo else ""
    pr("== agregar_lifp.py :: H_LIFPROPIO (sello 2dc6359)%s ==" % (" HUMO, NUMEROS SIN VALOR" if a.humo else ""), log)
    m_lif = md5(a.lif)
    s_lif = json.load(open(a.lif))["corridas"]["real"]["S_LIF_idx"]
    K = len(s_lif)
    pr("LIF %s md5=%s K=%d" % (a.lif, m_lif, K), log)
    real = json.load(open(os.path.join(a.dir, "lifp_real.json")))
    tr = np.load(os.path.join(a.dir, "lifp_real_top.npz"))
    j_lifp = ag.jaccard(tr["LIFP"][:K], s_lif)
    coh = abs(j_lifp - real["J_lifp"]) <= TOL_J
    pr("REAL theta=%.9g activas=%d estado=%s mn9=%.6g rango_mn9=%d J_lifp=%.6f (instrumento %.6f) lat_mn9=%s" % (
        real["theta"], real["activas"], real["estado"], real["mn9_lifp"], real["rango_mn9"], j_lifp, real["J_lifp"],
        real["lat_mn9"]), log)
    mn9_n, j_n, act_n, desb_n = ({"SHUF_W": [], "SHUF_G": []} for _ in range(4))
    k32 = None
    nulos_json = []
    for p in sorted(glob.glob(os.path.join(a.dir, "lifp_SHUF_*_k*.json"))):
        d = json.load(open(p))
        nulos_json.append(d)
        tn = np.load(p.replace(".json", "_top.npz"))
        for kk, vv in sorted(d["nulos"].items(), key=lambda x: int(x[0])):
            t = d["tipo"]
            j = ag.jaccard(tn["%s_%s" % (t, kk)][:K], s_lif)
            if abs(j - vv["J"]) > TOL_J:
                coh = False
            mn9_n[t].append(vv["mn9"])
            j_n[t].append(j)
            act_n[t].append(vv["activas"])
            desb_n[t].append(bool(vv["desbocado"]))
            if t == "SHUF_G" and int(kk) == 32:
                k32 = vv
    for t in ("SHUF_W", "SHUF_G"):
        pr("NULOS %s n=%d mn9_max=%s J_max=%s activas_mediana=%s desbocados=%d" % (
            t, len(mn9_n[t]), "%.6g" % max(mn9_n[t]) if mn9_n[t] else "-", "%.4f" % max(j_n[t]) if j_n[t] else "-",
            "%.0f" % float(np.median(act_n[t])) if act_n[t] else "-", sum(desb_n[t])), log)
    if k32 is not None:
        pr("K32 SHUF_G k=32 mn9=%.6g (real %.6g) activas=%d lat_mn9=%s n1=%s D1p=%s" % (
            k32["mn9"], real["mn9_lifp"], k32["activas"], k32["lat_mn9"], k32.get("n1"), k32.get("D1p")), log)
    c = controles(real, nulos_json, coh)
    for k in ("PIN",) + CTRLS_REAL + ("J_COHERENTE",):
        pr("CONTROL%s %s %s" % (tag, k, "PASA" if c[k] else "FALLA"), log)
    v = veredictos(c["ok"], real["mn9_lifp"], mn9_n, j_lifp, j_n)
    pr("VEREDICTO%s H_LIFP_MN9 %s%s" % (tag, v["MN9"], " nulos_ge=%s" % v["MN9_ge"] if "MN9_ge" in v else ""), log)
    pr("VEREDICTO%s H_LIFP_CONJUNTO %s%s" % (tag, v["CONJUNTO"], " nulos_ge=%s" % v["CONJUNTO_ge"] if "CONJUNTO_ge" in v else ""), log)
    pr("VEREDICTO%s H_LIFP_GANA %s%s" % (tag, v["GANA"], " d=%+.4f" % v["GANA_d"] if "GANA_d" in v else ""), log)
    lect = lectura(v, real["mn9_lifp"])
    pr("LECTURA%s %s" % (tag, lect), log)
    out = {"humo": a.humo, "K": K, "lif_md5": m_lif, "real": {k: real[k] for k in ("theta", "activas", "estado", "mn9_lifp",
           "rango_mn9", "lat_mn9")}, "J_lifp": j_lifp, "J_umb_051": J_UMB_051, "mn9_nulos": mn9_n, "j_nulos": j_n,
           "activas_nulos": act_n, "desbocados": desb_n, "k32": k32, "controles": c, "veredictos": v, "lectura": lect}
    with open(os.path.join(a.dir, "agregado_lifp.json"), "w") as f:
        json.dump(out, f, indent=1, default=float)
    log.close()
    print("MD5 agregado_lifp.json=%s agregado_lifp.log=%s" % (md5(os.path.join(a.dir, "agregado_lifp.json")),
                                                             md5(os.path.join(a.dir, "agregado_lifp.log"))))


if __name__ == "__main__":
    main()
