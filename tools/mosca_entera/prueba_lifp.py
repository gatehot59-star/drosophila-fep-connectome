#!/usr/bin/env python3
"""Prueba de lifp_entera.py (sello SELLO-LIFPROPIO-YAMADA.md, seccion 6, CTRL_CELDA y controles).

Principio: cada control tiene que poder dar ROJO. Por eso la prueba tiene tres partes:
  A. checks(paso): la celda hace lo que dice (sin espiga bajo theta, espiga y refractario sobre theta, suma de dos
     entradas subumbral seguidas pero no espaciadas, grafo de 3 neuronas con excitatoria e inhibitoria).
  B. mutantes: cada mutante rompe UNA propiedad y la parte A tiene que dar FALLA en al menos un check.
     Un mutante que la parte A no ve es un hallazgo (EQUIVALENTE) y se declara; no se esconde.
  C. de punta a punta sobre un conectoma SINTETICO (--sin-pin): el instrumento corre en modo real y en nulos, y los
     controles contra la 051 y la 049 tienen que dar FALLA (los numeros reales no pueden salir de un grafo inventado).
     Si dieran PASA, el control no discrimina.
Uso: python3 prueba_lifp.py   (exit 0 solo si todo lo esperado ocurre)
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
import pandas as pd
import scipy.sparse as sp

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import liq_entera as le  # noqa: E402
import lifp_entera as lf  # noqa: E402
import umb_entera as ue  # noqa: E402

FALLAS = []


def reporta(nombre, ok, detalle=""):
    print("%-58s %s %s" % (nombre, "PASA" if ok else "FALLA", detalle), flush=True)
    return ok


def espera(nombre, ok, detalle=""):
    if not reporta(nombre, ok, detalle):
        FALLAS.append(nombre)


def celda(paso, u_seq, theta, t0=0.2):
    """Una neurona suelta con la entrada u_seq. Devuelve (pasos con espiga, v por paso)."""
    v, c, ref = np.zeros(1), np.zeros(1), np.zeros(1, dtype=np.int64)
    esp, vs = [], []
    for t, u in enumerate(u_seq):
        v, c, ref, s = paso(v, c, ref, np.array([float(u)]), np.array([t0]), theta)
        vs.append(float(v[0]))
        if bool(s[0]):
            esp.append(t)
    return esp, vs


def grafo3(paso, w, theta, signo=1.0, T=le.T_PASOS):
    """0 = estimulada; 1 = excitatoria desde 0; 2 = inhibitoria desde 0. W[post, pre]."""
    W = sp.csr_matrix(np.array([[0, 0, 0], [signo * w, 0, 0], [-signo * w, 0, 0]], dtype=float))
    tau = np.full(3, 0.1)
    r, lat, _ = lf.simular_lifp(W, tau, np.array([0]), theta, T=T, paso=paso)
    return r, lat


def checks(paso, signo=1.0):
    """Todos los checks de la celda. Devuelve dict nombre -> bool."""
    th = 0.3
    out = {}
    esp, _ = celda(paso, [0.9 * th] * 200, th)
    out["bajo_theta_sin_espiga"] = len(esp) == 0
    esp, vs = celda(paso, [2 * th] * 60, th)
    out["sobre_theta_espiga_repetida"] = len(esp) >= 5
    out["espiga_primera_en_paso_3"] = len(esp) > 0 and esp[0] == 3          # 0.4, 0.72, 0.976, 1.18 (x th)
    out["periodo_5_con_refractario"] = len(esp) >= 3 and all(b - a == 5 for a, b in zip(esp, esp[1:]))
    out["sin_espigas_consecutivas"] = all(b - a >= 2 for a, b in zip(esp, esp[1:]))
    out["v_cero_tras_espiga"] = all(vs[t] == 0.0 for t in esp[:-1] if t + 1 < len(vs))
    seguidas = [1.0, 1.0] + [0.0] * 20
    esp, _ = celda(paso, seguidas, th)
    out["dos_subumbral_seguidas_suman"] = esp == [1]
    espaciadas = [1.0, 0, 0, 0, 0, 1.0] + [0.0] * 20
    esp, _ = celda(paso, espaciadas, th)
    out["dos_subumbral_espaciadas_no_suman"] = esp == []
    r, lat = grafo3(paso, 5.0, 0.5, signo)
    out["g3_excitatoria_espiga"] = bool(r[1] > 0 and lat[1] > lat[0] > 0)
    out["g3_inhibitoria_no_espiga"] = bool(r[2] == 0 and lat[2] == 0)
    r2, _ = grafo3(paso, 0.5, 0.5, signo)
    out["g3_peso_chico_no_espiga"] = bool(r2[1] == 0)
    r3, _ = grafo3(paso, 5.0, 10.0, signo)
    out["g3_theta_enorme_todo_cero"] = bool(np.all(r3 == 0))
    ra, _ = grafo3(paso, 5.0, 0.5, signo)
    rb, _ = grafo3(paso, 5.0, 0.5, signo)
    out["determinista"] = bool(np.array_equal(ra, rb))
    out["c_en_0_1"] = bool(ra.min() >= 0 and ra.max() <= 1.0)
    return out


def mut(nombre):
    """Mutantes: cada uno rompe una sola propiedad de paso_lif."""
    def base(v, c, ref, u, t0, theta, reinicio=True, refractario=lf.REFRACTARIO):
        return lf.paso_lif(v, c, ref, u, t0, theta, reinicio, refractario)

    def sin_refractario(v, c, ref, u, t0, theta):
        return base(v, c, ref, u, t0, theta, True, 0)

    def sin_reinicio_ni_refractario(v, c, ref, u, t0, theta):
        return base(v, c, ref, u, t0, theta, False, 0)

    def sin_reinicio(v, c, ref, u, t0, theta):
        return base(v, c, ref, u, t0, theta, False, lf.REFRACTARIO)

    def theta_ignorado(v, c, ref, u, t0, theta):
        return base(v, c, ref, u, t0, -1e9)

    def sin_fuga(v, c, ref, u, t0, theta):
        libre = ref == 0
        v = np.where(libre, v + t0 * u, 0.0)
        ref = np.maximum(ref - 1, 0)
        s = libre & (v >= theta)
        v = np.where(s, 0.0, v)
        ref = np.where(s, lf.REFRACTARIO, ref)
        c = (1.0 - t0) * c + t0 * s
        return v, c, ref, s

    def umbral_en_cero(v, c, ref, u, t0, theta):
        return base(v, c, ref, u, t0, 1e-12)

    return {"sin_refractario": sin_refractario, "sin_reinicio_ni_refractario": sin_reinicio_ni_refractario,
            "sin_reinicio": sin_reinicio, "theta_ignorado": theta_ignorado, "sin_fuga": sin_fuga,
            "umbral_en_cero": umbral_en_cero}[nombre]


def parte_a():
    print("\n== A. la celda ==")
    r = checks(lf.paso_lif)
    for k, v in r.items():
        espera("celda real: " + k, v)


def parte_b():
    print("\n== B. mutantes: la parte A tiene que ponerse roja ==")
    detectados = {}
    for nombre in ("sin_refractario", "sin_reinicio_ni_refractario", "theta_ignorado", "sin_fuga", "umbral_en_cero"):
        r = checks(mut(nombre))
        rojos = [k for k, v in r.items() if not v]
        detectados[nombre] = rojos
        espera("mutante %-28s detectado" % nombre, len(rojos) > 0, "rojos: %s" % ",".join(rojos[:4]))
    r = checks(lf.paso_lif, signo=-1.0)
    rojos = [k for k, v in r.items() if not v]
    espera("mutante signo_de_W_invertido detectado", len(rojos) > 0, "rojos: %s" % ",".join(rojos[:4]))
    # Hallazgo declarado: con refractario >= 1 la celda mantiene v = 0 durante el refractario, asi que quitar SOLO el
    # reinicio da el mismo comportamiento. El sello decia que ese mutante da distinto; es EQUIVALENTE.
    esp_a, _ = celda(lf.paso_lif, [0.6] * 80, 0.3)
    esp_b, _ = celda(mut("sin_reinicio"), [0.6] * 80, 0.3)
    ra, la = grafo3(lf.paso_lif, 5.0, 0.5)
    rb, lb = grafo3(mut("sin_reinicio"), 5.0, 0.5)
    equiv = esp_a == esp_b and np.array_equal(ra, rb) and np.array_equal(la, lb)
    reporta("HALLAZGO mutante sin_reinicio es EQUIVALENTE", equiv,
            "(mismas espigas y mismo r: con refractario de 1 paso v=0 durante el refractario, el reinicio es redundante; "
            "solo cambia el v registrado en el paso de la espiga)")
    espera("hallazgo sin_reinicio equivalente (si deja de serlo, revisar)", equiv)
    # el comparador de CTRL_DISTINTA tiene que poder decir 'iguales'
    rng = np.random.default_rng(5)
    n = 200
    A = sp.random(n, n, density=0.05, random_state=3, format="csr", data_rvs=lambda k: rng.normal(size=k))
    W = A.copy()
    W = W * (0.9 / abs(np.linalg.eigvals(W.toarray())).max())
    W = sp.csr_matrix(W)
    tau = le.tau_por_root(np.arange(n), 30)
    e = np.arange(5)
    r1 = ue.simular_umb(W, tau, e, 0.01)
    r2 = ue.simular_umb(W, tau, e, 0.01)
    j_same = ue.jaccard(le.top_positivos(r1, e)[:20], le.top_positivos(r2, e)[:20])
    espera("comparador: UMB contra si misma da J = 1 y dif = 0", j_same == 1.0 and float(np.abs(r1 - r2).max()) == 0.0)
    rl, _, _ = lf.simular_lifp(W, tau, e, 0.01)
    espera("LIFP != UMB en un grafo aleatorio (dif max > 0)", float(np.abs(rl - r1).max()) > 0.0,
           "dif=%.3g" % float(np.abs(rl - r1).max()))
    # calibracion sobre la celda real: monotona al menos en la grilla y respeta el objetivo
    cal = ue.calibrar(W, tau, e, objetivo=40, tol=8, sim=lf.sim_r)
    espera("calibrar con LIFP devuelve activas <= objetivo", cal["activas"] <= 40,
           "theta=%.4g activas=%d estado=%s" % (cal["theta"], cal["activas"], cal["estado"]))


def sintetico(carpeta, n=3000, e=60000, seed=7):
    rng = np.random.default_rng(seed)
    base = 720575940600000000
    ids = np.array(sorted(set((base + rng.integers(0, 10**7, n - 21)).tolist())), dtype=np.int64)
    ids = np.concatenate([ids, np.array([f for f in le.SUGAR if f != le.FALTA_V783] + [le.MN9], dtype=np.int64)])
    n = len(ids)
    pre = rng.integers(0, n, e)
    post = rng.integers(0, n, e)
    w = rng.choice([-1, 1], e) * rng.integers(1, 6, e).astype(float)
    i_mn9 = int(np.flatnonzero(ids == le.MN9)[0])
    az = np.flatnonzero(np.isin(ids, le.SUGAR))
    pre = np.concatenate([pre, az, az[:5]])
    post = np.concatenate([post, rng.integers(0, n, len(az)), np.full(5, i_mn9)])
    w = np.concatenate([w, np.full(len(az), 3.0), np.full(5, 2.0)])
    df = pd.DataFrame({"Presynaptic_ID": ids[pre], "Postsynaptic_ID": ids[post], "Presynaptic_Index": pre,
                       "Postsynaptic_Index": post, "Excitatory x Connectivity": w})
    conn = os.path.join(carpeta, "conn.parquet")
    df.to_parquet(conn)
    comp = os.path.join(carpeta, "comp.csv")
    pd.DataFrame({"x": np.zeros(n)}, index=pd.Index(ids, name="root_id")).to_csv(comp)
    annot = os.path.join(carpeta, "annot.tsv")
    sc = np.where(np.isin(np.arange(n), az), "sensory", "central")
    pd.DataFrame({"root_id": ids, "super_class": sc}).to_csv(annot, sep=chr(9), index=False)
    lif = os.path.join(carpeta, "lif_real.json")
    json.dump({"corridas": {"real": {"S_LIF_idx": [int(x) for x in rng.choice(n, 15, replace=False)]}}},
              open(lif, "w"))
    return conn, comp, annot, lif


def correr(args):
    p = subprocess.run([sys.executable, os.path.join(AQUI, "lifp_entera.py")] + args, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def parte_c():
    print("\n== C. de punta a punta sobre un conectoma sintetico (--sin-pin) ==")
    with tempfile.TemporaryDirectory() as d:
        conn, comp, annot, lif = sintetico(d)
        base = ["--conn", conn, "--comp", comp, "--annot", annot, "--lif", lif, "--sin-pin"]
        out = os.path.join(d, "out")
        rc, so, se = correr(base + ["--out", out, "--modo", "real"])
        espera("modo real corre (exit 0)", rc == 0, se[-300:] if rc else "")
        print(so)
        j = json.load(open(os.path.join(out, "lifp_real.json")))
        ctrl = j["controles"]
        espera("CTRL_UMB051 da FALLA en grafo inventado (el control discrimina)", ctrl["CTRL_UMB051"] is False)
        espera("CTRL_TASA049 da FALLA en grafo inventado (el control discrimina)", ctrl["CTRL_TASA049"] is False)
        espera("CTRL_DISTINTA da PASA (LIFP no es UMB)", ctrl["CTRL_DISTINTA"] is True,
               "J=%.4f dmax=%.3g" % (j["J_lifp_vs_umb"], j["dmax_lifp_umb"]))
        espera("calibracion llega a estado OK o FUERA con theta > 0", j["estado"] in ("OK", "FUERA") and j["theta"] > 0,
               "estado=%s theta=%.6g activas=%d" % (j["estado"], j["theta"], j["activas"]))
        for tipo in ("SHUF_W", "SHUF_G"):
            rc, so, se = correr(base + ["--out", out, "--modo", "nulos", "--tipo", tipo, "--k0", "0", "--n", "2",
                                        "--real-json", os.path.join(out, "lifp_real.json")])
            espera("modo nulos %s corre (exit 0)" % tipo, rc == 0, se[-300:] if rc else "")
            jn = json.load(open(os.path.join(out, "lifp_%s_k000.json" % tipo)))
            espera("nulos %s: theta fijo = theta del real" % tipo, jn["theta_real"] == j["theta"])
            espera("nulos %s: 2 nulos con mn9/activas/J" % tipo,
                   len(jn["nulos"]) == 2 and all({"mn9", "activas", "J", "n1"} <= set(v) for v in jn["nulos"].values()))
        # sin --sin-pin el pin tiene que abortar con exit 3 (control del pin)
        rc, so, se = correr(["--conn", conn, "--comp", comp, "--annot", annot, "--lif", lif, "--out", out,
                             "--modo", "real"])
        espera("sin --sin-pin el pin aborta (exit 3)", rc == 3, "exit=%d" % rc)
        # humo: otro estimulo; tiene que correr y marcarse
        rc, so, se = correr(base + ["--out", out + "h", "--modo", "real", "--humo"])
        espera("modo humo corre y se marca", rc == 0 and json.load(open(os.path.join(out + "h", "lifp_real.json")))["humo"])


def main():
    print("== prueba_lifp.py :: numpy=%s ==" % np.__version__)
    parte_a()
    parte_b()
    parte_c()
    print("\nRESUMEN: %s" % ("TODO COMO SE ESPERABA" if not FALLAS else "FALLAS: %s" % FALLAS))
    sys.exit(0 if not FALLAS else 1)


if __name__ == "__main__":
    main()
