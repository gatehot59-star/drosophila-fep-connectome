#!/usr/bin/env python3
"""H_LIFP_R09 y H_LIFP_AZAR, agregado y veredictos (sello SELLO-LIFP-R09-AZAR.md, 1a4074b3).

--dir        salida de lifp_ext.py: ext_r09_SHUF_{W,G}_k*.json y ext_azar_*.json
--correr-dir salida del CORRER del sello 2dc6359 (lifp_real.json y lifp_SHUF_*_k*.json con el factor del real)
Reusa banda_nulos de agregar_mosca_entera.py (blob 5c180275), la misma funcion que decidio la 049, la 051 y el CORRER.
Controles (si alguno de LA LECTURA falla, esa lectura queda NO_MEDIDO; la otra no se toca):
  PIN             md5 de datos de cada trabajo contra los pineados                        (las dos)
  CONTROLES_REAL  los cuatro controles del real del CORRER, todos True                     (las dos)
  R09_COMPLETO    40 nulos de cada familia, cada uno con su radio crudo propio              (R09)
  R09_DISTINTO_G1 el vector de activas de R09 no es identico al del CORRER (si lo fuera, seria la misma funcion)  (R09)
  AZAR_LIMPIO     ningun estimulo contiene azucar ni MN9                                    (AZAR)
  AZAR_CALIB      al menos 15 de las 20 semillas (1000 a 1019) con calibracion OK, y las 20 presentes   (AZAR)
Veredictos:
  R09_MN9   banda_nulos(r_MN9 real, 40+40 nulos R09, con signo): SOSTENIDA / REFUTADA / SIN_DECIDIR / INCOMPLETO
  AZAR      n_arriba = semillas OK con 1 <= rango_mn9 <= 10: <= 1 SOSTENIDA (especifico del azucar); >= 5 REFUTADA; resto SIN_DECIDIR
Uso: python3 agregar_lifp_ext.py --dir D --correr-dir C
"""
import argparse
import glob
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import agregar_mosca_entera as ag  # noqa: E402

MD5 = {"conn": "3d802fd542b5d18570ba1ba0bb0abed9", "annot": "719904abad876c68ace1b5690c9b9b63",
       "comp": "031a4b6eac490bda17c75b65ccaa7906", "lif": "f6383d18a0e05efb65696175949df9fa"}
CTRLS_REAL = ("CALIB_REAL", "CTRL_UMB051", "CTRL_TASA049", "CTRL_DISTINTA")
SEMILLAS = list(range(1000, 1020))
MIN_OK = 15
TOP = 10


def pr(s, f=None):
    print(s, flush=True)
    if f is not None:
        f.write(s + chr(10))


def leer_nulos(dirn, patron):
    out = {}
    pins = []
    for r in sorted(glob.glob(os.path.join(dirn, patron))):
        d = json.load(open(r))
        pins.append(d["md5"])
        for k, v in d["nulos"].items():
            out[int(k)] = v
    return out, pins


def veredicto_azar(sem):
    """sem: dict semilla -> {estado, rango_mn9}. Devuelve (veredicto, n_ok, n_arriba)."""
    ok = {s: d for s, d in sem.items() if d["estado"] == "OK"}
    n_arriba = sum(1 for d in ok.values() if 1 <= d["rango_mn9"] <= TOP)
    if len(ok) < MIN_OK:
        return "INCOMPLETO", len(ok), n_arriba
    if n_arriba <= 1:
        return "SOSTENIDA", len(ok), n_arriba
    if n_arriba >= 5:
        return "REFUTADA", len(ok), n_arriba
    return "SIN_DECIDIR", len(ok), n_arriba


def lectura(r09, azar):
    if r09 == "NO_MEDIDO":
        return "sin lectura: un control de R09 fallo"
    if r09 != "SOSTENIDA":
        return ("el SOSTENIDA del CORRER era ganancia concentrada en lazos, no ruteo (R09 no lo sostiene): cae la lectura "
                "'cableado especifico'; queda el resultado J = 0,81 de la celda con espiga")
    if azar == "NO_MEDIDO":
        return "a igual ganancia el real gana; la especificidad al azucar no se midio"
    if azar == "SOSTENIDA":
        return "el cableado real lleva el azucar a MN9 con celda de espiga, a igual ganancia y especifico al estimulo: resultado fuerte"
    if azar == "REFUTADA":
        return "a igual ganancia el real gana, pero MN9 es un sumidero generico del real: ruteo si, especificidad al azucar no"
    return "a igual ganancia el real gana; la especificidad al azucar queda sin decidir"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--correr-dir", required=True)
    a = ap.parse_args()
    log = open(os.path.join(a.dir, "agregado_lifp_ext.log"), "w")
    pr("== agregar_lifp_ext.py :: H_LIFP_R09 y H_LIFP_AZAR (sello 1a4074b3) ==", log)
    real = json.load(open(os.path.join(a.correr_dir, "lifp_real.json")))
    mn9_real = real["mn9_lifp"]
    pr("REAL (CORRER) mn9=%.6g rango=%d theta=%.9g" % (mn9_real, real["rango_mn9"], real["theta"]), log)
    pins = [real["md5"]]
    nul = {}
    r09_act = {}
    g1_act = {}
    for t in ("SHUF_W", "SHUF_G"):
        d, p = leer_nulos(a.dir, "ext_r09_%s_k*.json" % t)
        nul[t] = d
        pins += p
        r09_act[t] = [d[k]["activas"] for k in sorted(d)]
        g, p2 = leer_nulos(a.correr_dir, "lifp_%s_k*.json" % t)
        pins += p2
        g1_act[t] = [g[k]["activas"] for k in sorted(g)]
        pr("R09 %s n=%d mn9_max=%.6g activas_mediana=%s J_max=%.4f desbocados=%d (CORRER G1 activas mediana=%s)" % (
            t, len(d), max([v["mn9"] for v in d.values()] or [float("nan")]),
            sorted(r09_act[t])[len(d) // 2] if d else None, max([v["J"] for v in d.values()] or [float("nan")]),
            sum(1 for v in d.values() if v["desbocado"]), sorted(g1_act[t])[len(g) // 2] if g else None), log)
    sem = {}
    limpio = True
    for r in sorted(glob.glob(os.path.join(a.dir, "ext_azar_*.json"))):
        d = json.load(open(r))
        pins.append(d["md5"])
        for s, v in d["semillas"].items():
            sem[int(s)] = v
            limpio = limpio and v["limpio"]
    for s in sorted(sem):
        v = sem[s]
        pr("AZAR semilla=%d estado=%s activas=%d mn9=%.6g rango=%d arriba=%s | fijo: mn9=%.6g rango=%d activas=%d" % (
            s, v["estado"], v["activas"], v["mn9"], v["rango_mn9"], v["arriba"], v["fijo"]["mn9"],
            v["fijo"]["rango_mn9"], v["fijo"]["activas"]), log)
    c = {"PIN": all(p.get(k) == v for p in pins for k, v in MD5.items()),
         "CONTROLES_REAL": all(real["controles"].get(k, False) for k in CTRLS_REAL),
         "R09_COMPLETO": all(len(nul[t]) == ag.N_NULOS and all(v.get("radio_crudo", 0) > 0 for v in nul[t].values())
                             for t in nul),
         "R09_DISTINTO_G1": any(r09_act[t] != g1_act[t] for t in nul),
         "AZAR_LIMPIO": bool(limpio and sem),
         "AZAR_CALIB": sorted(sem) == SEMILLAS and sum(1 for v in sem.values() if v["estado"] == "OK") >= MIN_OK}
    for k, v in c.items():
        pr("CONTROL %s %s" % (k, "PASA" if v else "FALLA"), log)
    # controles POR LECTURA (sello 1a4074b3: cada lectura lista los suyos); un control de AZAR no apaga R09 ni al reves
    base = ("PIN", "CONTROLES_REAL")
    ok_r09 = all(c[k] for k in base + ("R09_COMPLETO", "R09_DISTINTO_G1"))
    ok_az = all(c[k] for k in base + ("AZAR_LIMPIO", "AZAR_CALIB"))
    if ok_r09:
        r09, ge = ag.banda_nulos(mn9_real, {t: [v["mn9"] for v in nul[t].values()] for t in nul}, True)
        pr("VEREDICTO H_LIFP_R09_MN9 %s nulos_ge=%s" % (r09, ge), log)
    else:
        r09 = "NO_MEDIDO"
        pr("VEREDICTO H_LIFP_R09_MN9 NO_MEDIDO (un control de R09 fallo)", log)
    if ok_az:
        az, n_ok, n_arr = veredicto_azar(sem)
        pr("VEREDICTO H_LIFP_AZAR %s n_ok=%d n_arriba=%d (SOSTENIDA <= 1, REFUTADA >= 5)" % (az, n_ok, n_arr), log)
    else:
        az = "NO_MEDIDO"
        n_ok = sum(1 for v in sem.values() if v["estado"] == "OK")
        pr("VEREDICTO H_LIFP_AZAR NO_MEDIDO (un control de AZAR fallo; calibraciones OK: %d de %d)" % (n_ok, len(sem)), log)
    pr("LECTURA %s" % lectura(r09, az), log)
    json.dump({"controles": c, "R09_MN9": r09, "AZAR": az}, open(os.path.join(a.dir, "agregado_lifp_ext.json"), "w"),
              indent=1)


if __name__ == "__main__":
    main()
