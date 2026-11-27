#!/usr/bin/env python3
"""H_LIFP_R09 y H_LIFP_AZAR (sello tools/mosca_entera/SELLO-LIFP-R09-AZAR.md, 1a4074b3). Lecturas posteriores al CORRER.

Importa el brazo LIFP de lifp_entera.py (blob c8b0f8ad) SIN modificarlo: misma celda, mismo W, tau, ventana y nulos.
  --modo r09   los nulos de --tipo (k0 .. k0+n-1), cada uno normalizado a su PROPIO radio 0,9 (le.matriz), con el theta
               fijo del real (--real-json = lifp_real.json del CORRER). Sin recalibrar.
  --modo azar  el grafo real con un estimulo al azar por semilla (--semillas 1000,1001,...): ue.estimulo_humo(ids, annot,
               semilla=s), que excluye azucar y MN9. Para cada semilla: theta RECALIBRADO (N* = 321, tolerancia 32) y rango
               de MN9; y, descriptivo, la misma simulacion con el theta fijo del real.
Rango de MN9: ue.rango devuelve 0 si r_MN9 <= 0 (MN9 apagado) y 1 = el mayor. "MN9 arriba" = 1 <= rango <= 10.
--sin-pin existe SOLO para la prueba con grafos sinteticos.
"""
import argparse
import json
import os
import platform
import sys
import time

import numpy as np
import scipy

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import liq_entera as le  # noqa: E402
import umb_entera as ue  # noqa: E402
import lifp_entera as L  # noqa: E402

pr = L.pr
TOP = 10


def arriba(rango):
    return 1 <= rango <= TOP


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--conn", required=True)
    ap.add_argument("--comp", required=True)
    ap.add_argument("--annot", required=True)
    ap.add_argument("--lif", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--modo", choices=("r09", "azar"), required=True)
    ap.add_argument("--tipo", choices=tuple(le.CODIGO))
    ap.add_argument("--k0", type=int, default=0)
    ap.add_argument("--n", type=int, default=0)
    ap.add_argument("--semillas", default="")
    ap.add_argument("--real-json", required=True)
    ap.add_argument("--sin-pin", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    t_ini = time.time()
    pr("== lifp_ext.py :: H_LIFP_%s (sello 1a4074b3)%s ==" % (a.modo.upper(), " SIN-PIN" if a.sin_pin else ""))
    pr("ENTORNO python=%s numpy=%s scipy=%s maquina=%s" % (platform.python_version(), np.__version__,
                                                          scipy.__version__, platform.node()))
    m = {"conn": le.md5(a.conn), "annot": le.md5(a.annot), "comp": le.md5(a.comp)}
    slif, m["lif"] = ue.s_lif(a.lif)
    pin = m["conn"] == le.MD5["conn"] and m["annot"] == le.MD5["annot"] and m["lif"] == ue.MD5_LIF
    pr("PIN conn=%s annot=%s comp=%s lif=%s -> %s" % (m["conn"], m["annot"], m["comp"], m["lif"], pin))
    if not pin and not a.sin_pin:
        pr("ABORTA: pin de datos")
        raise SystemExit(3)
    pre, post, w, ids, ok = le.leer_grafo(a.conn, a.comp)
    n = len(ids)
    if not ok:
        pr("ABORTA: mapeo indice -> id")
        raise SystemExit(3)
    estim = le.indices(ids, le.SUGAR)
    i_mn9 = int(le.indices(ids, [le.MN9])[0])
    tau = le.tau_por_root(ids, ue.TAU_UMB)
    K = len(slif)
    real = json.load(open(a.real_json))
    theta_real = float(real["theta"])
    pr("GRAFO neuronas=%d aristas=%d | theta_real=%.9g mn9_real=%.6g K=%d" % (n, len(w), theta_real,
                                                                              real["mn9_lifp"], K))
    res = {"version": "2026-11-27-lifp-ext", "sin_pin": a.sin_pin, "modo": a.modo, "md5": m, "n": n,
           "aristas": len(w), "mn9": i_mn9, "K": K, "N_OBJ": ue.N_OBJ, "TOL": ue.TOL, "tau": ue.TAU_UMB,
           "refractario": L.REFRACTARIO, "theta_real": theta_real, "mn9_real": real["mn9_lifp"],
           "rango_real": real["rango_mn9"], "TOP": TOP}
    tops = {}
    if a.modo == "r09":
        res.update({"tipo": a.tipo, "k0": a.k0, "nulos": {}})
        for k in range(a.k0, a.k0 + a.n):
            t1 = time.time()
            p2, q2, w2 = le.nulo(pre, post, w, a.tipo, k)
            Wn, r_nulo = le.matriz(n, p2, q2, w2)          # normalizado a su propio radio RHO
            r, lat, _ = L.simular_lifp(Wn, tau, estim, theta_real)
            top = le.top_positivos(r, estim)
            tops["%s_%d" % (a.tipo, k)] = top
            act = ue.activas(r, estim)
            n1, d1 = L.atajo(p2, q2, w2, estim, i_mn9)
            res["nulos"][str(k)] = {"mn9": float(r[i_mn9]), "activas": act, "desbocado": act > L.DESBOCADO * ue.N_OBJ,
                                    "J": ue.jaccard(top[:K], slif), "lat_mn9": int(lat[i_mn9]),
                                    "rango_mn9": ue.rango(r, i_mn9, estim), "n1": n1, "D1p": d1,
                                    "radio_crudo": r_nulo}
            pr("R09 %s k=%d mn9=%.6g activas=%d J=%.4f lat_mn9=%d radio_crudo=%.3f | %.1f s" % (
                a.tipo, k, r[i_mn9], act, res["nulos"][str(k)]["J"], lat[i_mn9], r_nulo, time.time() - t1))
        nombre = "ext_r09_%s_k%03d" % (a.tipo, a.k0)
    else:
        W, radio = le.matriz(n, pre, post, w)
        sem = [int(s) for s in a.semillas.split(",") if s.strip()]
        res.update({"semillas": {}, "radio_crudo": radio})
        for s in sem:
            t1 = time.time()
            e = ue.estimulo_humo(ids, a.annot, semilla=s)
            limpio = (not np.isin(estim, e).any()) and (i_mn9 not in set(e.tolist()))
            cal = ue.calibrar(W, tau, e, sim=L.sim_r)
            r_c, lat_c, _ = L.simular_lifp(W, tau, e, cal["theta"])
            r_f, lat_f, _ = L.simular_lifp(W, tau, e, theta_real)
            rg_c = ue.rango(r_c, i_mn9, e)
            res["semillas"][str(s)] = {
                "estimulo": e.tolist(), "limpio": bool(limpio), "estado": cal["estado"], "theta": cal["theta"],
                "activas": cal["activas"], "mn9": float(r_c[i_mn9]), "rango_mn9": rg_c, "arriba": bool(arriba(rg_c)),
                "lat_mn9": int(lat_c[i_mn9]),
                "fijo": {"mn9": float(r_f[i_mn9]), "rango_mn9": ue.rango(r_f, i_mn9, e),
                         "activas": ue.activas(r_f, e)}}
            pr("AZAR semilla=%d estado=%s theta=%.6g activas=%d mn9=%.6g rango=%d arriba=%s limpio=%s | fijo: mn9=%.6g "
               "activas=%d | %.1f s" % (s, cal["estado"], cal["theta"], cal["activas"], r_c[i_mn9], rg_c, arriba(rg_c),
                                        limpio, r_f[i_mn9], ue.activas(r_f, e), time.time() - t1))
        nombre = "ext_azar_%s" % ("_".join(str(s) for s in sem[:1]) if sem else "x")
        nombre += "_n%d" % len(sem)
    np.savez_compressed(os.path.join(a.out, nombre + "_top.npz"), **{k: v.astype(np.int64) for k, v in tops.items()}) \
        if tops else None
    res["segundos"] = time.time() - t_ini
    with open(os.path.join(a.out, nombre + ".json"), "w") as f:
        json.dump(res, f, indent=1)
    pr("JSON %s md5=%s" % (nombre + ".json", le.md5(os.path.join(a.out, nombre + ".json"))))
    pr("FIN segundos=%.1f" % res["segundos"])


if __name__ == "__main__":
    main()
