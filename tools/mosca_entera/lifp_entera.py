#!/usr/bin/env python3
"""H_LIFPROPIO, brazo LIFP en el cerebro entero (sello tools/mosca_entera/SELLO-LIFPROPIO-YAMADA.md, 2dc6359).

Celda (seccion 2 del sello). Estado por neurona: v (membrana), c (traza de espigas), ref (contador refractario).
En cada paso, con t0 = DT / tau:
  u = W c ; u[azucar] += A
  las neuronas con ref = 0 integran: v <- (1 - t0) v + t0 u ; las de ref > 0 sostienen v = 0 y bajan ref en 1
  espiga s = (ref = 0) y (v >= theta) ; en las que espigan: v <- 0, ref <- REFRACTARIO
  c <- (1 - t0) c + t0 s
Lectura r = media de c en la ventana (pasos 151 a 200). Activa = no estimulada con r > 0. Determinista.
Mismo W, tau, azucar, ventana y nulos que UMB (umb_entera.py, blob a2825421) y liq_entera.py (blob f75bed89).
theta se calibra UNA vez en el real (seccion 3 del sello; ue.calibrar con N* = 321, tolerancia 32) y se aplica fijo
a los 80 nulos. Brazo YAM: NO esta en este archivo (condicionado a ENMIENDA-YAM, seccion 7 del sello).
Uso:
  real:  python3 lifp_entera.py --conn C --comp K --annot A --lif L --out D --modo real [--humo]
  nulos: python3 lifp_entera.py --conn C --comp K --annot A --lif L --out D --modo nulos --tipo SHUF_W --k0 0 --n 10
         --real-json R [--humo]
--sin-pin existe SOLO para la prueba con grafos sinteticos (prueba_lifp.py): omite el pin de md5 y marca el JSON.
"""
import argparse
import json
import os
import platform
import sys
import time

import numpy as np
import scipy
import scipy.sparse as sp

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import liq_entera as le  # noqa: E402
import umb_entera as ue  # noqa: E402

REFRACTARIO = 1                              # pasos; fijo, no se calibra (seccion 2 del sello)
THETA_UMB_051 = 0.00041681528091430664       # umb_real.json de la 051 (blob 7c5eab62)
MN9_UMB_051 = 0.00014508600398914338
J_UMB_051 = 0.33195020746887965
J_TASA_049 = 0.3659574468085106
TOL_REL = 1e-9
DESBOCADO = 10                               # veces las N_OBJ activas


def pr(s):
    print(s, flush=True)


def paso_lif(v, c, ref, u, t0, theta, reinicio=True, refractario=REFRACTARIO):
    """Un paso de la celda. Devuelve (v, c, ref, espiga). `reinicio` y `refractario` existen para que la prueba pueda
    construir mutantes; en CORRER son siempre True y REFRACTARIO."""
    libre = ref == 0
    v = np.where(libre, (1.0 - t0) * v + t0 * u, 0.0)
    ref = np.maximum(ref - 1, 0)
    s = libre & (v >= theta)
    if reinicio:
        v = np.where(s, 0.0, v)
    ref = np.where(s, refractario, ref)
    c = (1.0 - t0) * c + t0 * s
    return v, c, ref, s


def simular_lifp(W, tau, estim, theta, T=le.T_PASOS, A=le.AMPLITUD, ventana=le.VENTANA, paso=paso_lif,
                 registrar=None):
    """Devuelve (r, lat, tray): r = media de c en la ventana; lat = primer paso (1 a T) con espiga, 0 si nunca."""
    N = W.shape[0]
    t0 = le.DT / tau
    v = np.zeros(N)
    c = np.zeros(N)
    ref = np.zeros(N, dtype=np.int64)
    acum = np.zeros(N)
    lat = np.zeros(N, dtype=np.int16)
    tray = np.zeros((T, len(registrar))) if registrar is not None else None
    for t in range(T):
        u = W @ c
        u[estim] += A
        v, c, ref, s = paso(v, c, ref, u, t0, theta)
        lat[s & (lat == 0)] = t + 1
        if ventana[0] <= t < ventana[1]:
            acum += c
        if tray is not None:
            tray[t] = v[registrar]
    return acum / (ventana[1] - ventana[0]), lat, tray


def sim_r(W, tau, estim, theta):
    """La firma que pide ue.calibrar(sim=...): devuelve solo r."""
    return simular_lifp(W, tau, estim, theta)[0]


def atajo(pre, post, w, estim, i_mn9):
    """n1 y D1+ del 054: aristas directas de azucar a MN9 y su peso excitatorio (crudo)."""
    m = (post == i_mn9) & np.isin(pre, estim)
    return int(m.sum()), float(w[m][w[m] > 0].sum())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--conn", required=True)
    ap.add_argument("--comp", required=True)
    ap.add_argument("--annot", required=True)
    ap.add_argument("--lif", required=True, help="lif_real.json de CORRER de la 049")
    ap.add_argument("--out", required=True)
    ap.add_argument("--modo", choices=("real", "nulos"), required=True)
    ap.add_argument("--tipo", choices=tuple(le.CODIGO))
    ap.add_argument("--k0", type=int, default=0)
    ap.add_argument("--n", type=int, default=0)
    ap.add_argument("--real-json", default="")
    ap.add_argument("--humo", action="store_true", help="numeros sin valor")
    ap.add_argument("--sin-pin", action="store_true", help="solo para la prueba sintetica")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    t_ini = time.time()
    pr("== lifp_entera.py :: H_LIFPROPIO, brazo LIFP (sello 2dc6359)%s%s ==" % (" HUMO" if a.humo else "",
                                                                            " SIN-PIN" if a.sin_pin else ""))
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
    pr("GRAFO neuronas=%d aristas=%d mapeo_ok=%s | %.1f s" % (n, len(w), ok, time.time() - t_ini))
    if not ok:
        pr("ABORTA: mapeo indice -> id")
        raise SystemExit(3)
    estim = le.indices(ids, le.SUGAR)
    i_mn9 = int(le.indices(ids, [le.MN9])[0])
    tau = le.tau_por_root(ids, ue.TAU_UMB)
    K = len(slif)
    pr("ESTIMULO azucar=%d mn9_indice=%d K=%d N_OBJ=%d" % (len(estim), i_mn9, K, ue.N_OBJ))
    res = {"version": "2026-11-26-lifp", "humo": a.humo, "sin_pin": a.sin_pin, "modo": a.modo, "md5": m, "n": n,
           "aristas": len(w), "mn9": i_mn9, "K": K, "N_OBJ": ue.N_OBJ, "TOL": ue.TOL, "tau": ue.TAU_UMB,
           "refractario": REFRACTARIO}
    tops = {}
    if a.modo == "real":
        t1 = time.time()
        W, radio = le.matriz(n, pre, post, w)
        pr("RADIO crudo=%.6f -> %.2f | %.1f s" % (radio, le.RHO, time.time() - t1))
        e_lif = ue.estimulo_humo(ids, a.annot) if a.humo else estim
        t1 = time.time()
        cal = ue.calibrar(W, tau, e_lif, sim=sim_r)
        theta = cal["theta"]
        r, lat, _ = simular_lifp(W, tau, e_lif, theta)
        tops["LIFP"] = le.top_positivos(r, e_lif)
        j_lifp = ue.jaccard(tops["LIFP"][:K], slif)
        pr("CALIB theta=%.9g activas=%d estado=%s probados=%d | %.1f s" % (theta, cal["activas"], cal["estado"],
                                                                       len(cal["probados"]), time.time() - t1))
        pr("LIFP mn9=%.6g rango_mn9=%d J=%.6f lat_mn9=%d" % (r[i_mn9], ue.rango(r, i_mn9, e_lif), j_lifp,
                                                            lat[i_mn9]))
        # controles de la seccion 6 del sello: siempre con el azucar, tambien en el humo
        t1 = time.time()
        r_u = ue.simular_umb(W, tau, estim, THETA_UMB_051)
        tops["UMB"] = le.top_positivos(r_u, estim)
        j_u = ue.jaccard(tops["UMB"][:K], slif)
        c_umb = (abs(r_u[i_mn9] - MN9_UMB_051) <= TOL_REL * MN9_UMB_051) and abs(j_u - J_UMB_051) <= TOL_REL
        pr("CTRL_UMB051 mn9=%.17g (esperado %.17g) J=%.17g (esperado %.17g) -> %s | %.1f s" % (
            r_u[i_mn9], MN9_UMB_051, j_u, J_UMB_051, "PASA" if c_umb else "FALLA", time.time() - t1))
        r_t, _ = le.simular(W, tau, estim, False)
        tops["TASA"] = le.top_positivos(r_t, estim)
        j_t = ue.jaccard(tops["TASA"][:K], slif)
        c_tasa = abs(j_t - J_TASA_049) <= TOL_REL
        pr("CTRL_TASA049 J=%.10f (esperado %.10f) -> %s" % (j_t, J_TASA_049, "PASA" if c_tasa else "FALLA"))
        # CTRL_DISTINTA: LIFP no es UMB con otro nombre (en el real, con el azucar)
        r_l_az, _, _ = simular_lifp(W, tau, estim, theta) if a.humo else (r, None, None)
        top_l_az = le.top_positivos(r_l_az, estim)
        j_ld = ue.jaccard(top_l_az[:K], tops["UMB"][:K])
        dmax = float(np.abs(r_l_az - r_u).max())
        c_dist = j_ld < 1.0 and dmax > 0.0
        pr("CTRL_DISTINTA J(LIFP,UMB)=%.6f max|r_LIFP - r_UMB|=%.6g -> %s" % (j_ld, dmax,
                                                                           "PASA" if c_dist else "FALLA"))
        c_cal = cal["estado"] == "OK"
        pr("CALIB_REAL estado=%s -> %s" % (cal["estado"], "PASA" if c_cal else "FALLA"))
        ctrl = {"CALIB_REAL": c_cal, "CTRL_UMB051": bool(c_umb), "CTRL_TASA049": bool(c_tasa),
                "CTRL_DISTINTA": bool(c_dist)}
        pr("CONTROLES %s" % ("PASAN" if all(ctrl.values()) else "ALGUNO FALLA: todo queda NO_MEDIDO"))
        res.update({"radio_crudo": radio, "estim_lifp": e_lif.tolist(), "theta": theta, "activas": cal["activas"],
                    "estado": cal["estado"], "probados": cal["probados"], "mn9_lifp": float(r[i_mn9]),
                    "rango_mn9": ue.rango(r, i_mn9, e_lif), "J_lifp": j_lifp, "lat_mn9": int(lat[i_mn9]),
                    "mn9_umb_ctrl": float(r_u[i_mn9]), "J_umb_ctrl": j_u, "J_tasa_ctrl": j_t,
                    "J_lifp_vs_umb": j_ld, "dmax_lifp_umb": dmax, "controles": ctrl})
        nombre = "lifp_real"
    else:
        real = json.load(open(a.real_json))
        theta_real = float(real["theta"])
        t1 = time.time()
        Wr = sp.coo_matrix((w, (post, pre)), shape=(n, n)).tocsr()
        radio_real = le.radio_crudo(Wr)
        c = le.RHO / radio_real
        del Wr
        pr("G1 radio_crudo_real=%.6f factor=%.6g theta_real=%.9g | %.1f s" % (radio_real, c, theta_real,
                                                                           time.time() - t1))
        res.update({"tipo": a.tipo, "k0": a.k0, "nulos": {}, "radio_crudo_real": radio_real, "factor": c,
                    "theta_real": theta_real, "real_humo": real.get("humo")})
        for k in range(a.k0, a.k0 + a.n):
            t1 = time.time()
            p2, q2, w2 = le.nulo(pre, post, w, a.tipo, k)
            Wn, r_nulo = le.matriz_g1(n, p2, q2, w2, c)
            r, lat, _ = simular_lifp(Wn, tau, estim, theta_real)
            top = le.top_positivos(r, estim)
            tops["%s_%d" % (a.tipo, k)] = top
            act = ue.activas(r, estim)
            n1, d1 = atajo(p2, q2, w2, estim, i_mn9)
            res["nulos"][str(k)] = {"mn9": float(r[i_mn9]), "activas": act, "desbocado": act > DESBOCADO * ue.N_OBJ,
                                    "J": ue.jaccard(top[:K], slif), "lat_mn9": int(lat[i_mn9]),
                                    "n1": n1, "D1p": d1, "radio_crudo": r_nulo, "radio_g1": c * r_nulo}
            pr("NULO %s k=%d mn9=%.6g activas=%d J=%.4f lat_mn9=%d n1=%d | %.1f s" % (
                a.tipo, k, r[i_mn9], act, res["nulos"][str(k)]["J"], lat[i_mn9], n1, time.time() - t1))
        nombre = "lifp_%s_k%03d" % (a.tipo, a.k0)
    np.savez_compressed(os.path.join(a.out, nombre + "_top.npz"), **{k: v.astype(np.int64) for k, v in tops.items()})
    res["segundos"] = time.time() - t_ini
    with open(os.path.join(a.out, nombre + ".json"), "w") as f:
        json.dump(res, f, indent=1)
    pr("JSON %s md5=%s" % (nombre + ".json", le.md5(os.path.join(a.out, nombre + ".json"))))
    pr("FIN segundos=%.1f" % res["segundos"])


if __name__ == "__main__":
    main()
