#!/usr/bin/env python3
"""Prueba del agregador de H_LIFPROPIO: los veredictos con numeros plantados, los controles que pueden dar rojo y una pasada
de punta a punta sobre un conectoma sintetico (que tiene que dar NO_MEDIDO, porque no es el real). Si falla algo, sale con 1."""
import json
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import agregar_lifp as al  # noqa: E402

MALOS = []


def espera(nombre, cond, extra=""):
    print("%-70s %s %s" % (nombre, "PASA" if cond else "FALLA", extra))
    if not cond:
        MALOS.append(nombre)


def nulos(n=40, lo=0.0, hi=0.1):
    return list(np.linspace(lo, hi, n))


def main():
    print("prueba_agregar_lifp.py")
    print("\n== A. veredictos con numeros plantados ==")
    W, G = nulos(), nulos()
    v = al.veredictos(True, 0.5, {"SHUF_W": W, "SHUF_G": G}, 0.4, {"SHUF_W": W, "SHUF_G": G})
    espera("real por encima de los 80: MN9 SOSTENIDA", v["MN9"] == "SOSTENIDA")
    espera("J real 0.40 contra nulos <= 0.1: CONJUNTO SOSTENIDA", v["CONJUNTO"] == "SOSTENIDA")
    espera("GANA con J 0.40: d=+0.068 SOSTENIDA", v["GANA"] == "SOSTENIDA", "d=%+.4f" % v["GANA_d"])
    v = al.veredictos(True, 0.0, {"SHUF_W": W, "SHUF_G": G}, 0.4, {"SHUF_W": W, "SHUF_G": G})
    espera("r_MN9 real = 0: MN9 REFUTADA aunque los nulos sean bajos", v["MN9"] == "REFUTADA")
    G5 = [0.6] * 5 + [0.0] * 35
    v = al.veredictos(True, 0.5, {"SHUF_W": W, "SHUF_G": G5}, 0.4, {"SHUF_W": W, "SHUF_G": G})
    espera("5 SHUF_G iguales o mayores: MN9 REFUTADA", v["MN9"] == "REFUTADA", str(v["MN9_ge"]))
    G3 = [0.6] * 3 + [0.0] * 37
    v = al.veredictos(True, 0.5, {"SHUF_W": W, "SHUF_G": G3}, 0.4, {"SHUF_W": W, "SHUF_G": G})
    espera("3 SHUF_G mayores: MN9 SIN_DECIDIR", v["MN9"] == "SIN_DECIDIR", str(v["MN9_ge"]))
    v = al.veredictos(True, 0.5, {"SHUF_W": W[:39], "SHUF_G": G}, 0.4, {"SHUF_W": W, "SHUF_G": G})
    espera("39 nulos SHUF_W: MN9 INCOMPLETO", v["MN9"] == "INCOMPLETO")
    v = al.veredictos(False, 0.5, {"SHUF_W": W, "SHUF_G": G}, 0.4, {"SHUF_W": W, "SHUF_G": G})
    espera("controles en rojo: las tres NO_MEDIDO", v["MN9"] == v["CONJUNTO"] == v["GANA"] == "NO_MEDIDO")
    espera("GANA con J 0.35 (d=+0.018): SIN_DECIDIR", al.veredictos(True, 0.5, {"SHUF_W": W, "SHUF_G": G}, 0.35,
           {"SHUF_W": W, "SHUF_G": G})["GANA"] == "SIN_DECIDIR")
    espera("GANA con J 0.30: REFUTADA", al.veredictos(True, 0.5, {"SHUF_W": W, "SHUF_G": G}, 0.30,
           {"SHUF_W": W, "SHUF_G": G})["GANA"] == "REFUTADA")
    espera("GANA con J igual al de UMB (d=0): REFUTADA", al.veredictos(True, 0.5, {"SHUF_W": W, "SHUF_G": G}, al.J_UMB_051,
           {"SHUF_W": W, "SHUF_G": G})["GANA"] == "REFUTADA")
    l = al.lectura({"MN9": "REFUTADA", "GANA": "REFUTADA"}, 0.0)
    espera("lectura: MN9 REFUTADA con r=0 nombra que no se enciende", "no se enciende" in l and "riesgo 1" in l)

    print("\n== B. controles: cada uno puede dar rojo ==")
    md5s = dict(al.MD5)
    real = {"md5": dict(md5s), "controles": {k: True for k in al.CTRLS_REAL}}
    nj = [{"md5": dict(md5s)}]
    espera("todo en regla: ok", al.controles(real, nj, True)["ok"])
    for k in al.CTRLS_REAL:
        r2 = {"md5": dict(md5s), "controles": {**{x: True for x in al.CTRLS_REAL}, k: False}}
        espera("%s en rojo apaga todo" % k, not al.controles(r2, nj, True)["ok"])
    espera("J_COHERENTE en rojo apaga todo", not al.controles(real, nj, False)["ok"])
    malo = {"md5": {**md5s, "conn": "0" * 32}}
    espera("md5 del parquet distinto en un nulo: PIN FALLA", not al.controles(real, [malo], True)["PIN"])
    espera("md5 del parquet distinto en el real: PIN FALLA", not al.controles({**real, "md5": malo["md5"]}, nj, True)["PIN"])

    print("\n== C. punta a punta sobre un conectoma sintetico ==")
    import prueba_lifp as p
    tmp = tempfile.mkdtemp(prefix="agr_")
    conn, comp, annot, lif = p.sintetico(tmp)
    out = os.path.join(tmp, "out")
    os.makedirs(out)
    base = [sys.executable, os.path.join(AQUI, "lifp_entera.py"), "--conn", conn, "--comp", comp, "--annot", annot, "--lif", lif,
            "--out", out, "--sin-pin"]
    rc = subprocess.run(base + ["--modo", "real"], capture_output=True, text=True).returncode
    espera("el real corre", rc == 0)
    for tipo in ("SHUF_W", "SHUF_G"):
        rc = subprocess.run(base + ["--modo", "nulos", "--tipo", tipo, "--k0", "0", "--n", "40", "--real-json",
                                    os.path.join(out, "lifp_real.json")], capture_output=True, text=True).returncode
        espera("%s: 40 nulos corren" % tipo, rc == 0)
    agr = [sys.executable, os.path.join(AQUI, "agregar_lifp.py"), "--dir", out, "--lif", lif]
    r = subprocess.run(agr, capture_output=True, text=True)
    espera("el agregador corre (exit 0)", r.returncode == 0, r.stderr[-200:])
    ag_out = json.load(open(os.path.join(out, "agregado_lifp.json")))
    espera("sobre un sintetico los controles fallan y todo queda NO_MEDIDO (control negativo del agregador)",
           not ag_out["controles"]["ok"] and ag_out["veredictos"]["MN9"] == "NO_MEDIDO" == ag_out["veredictos"]["GANA"])
    espera("el sintetico tiene 40 + 40 nulos leidos", len(ag_out["mn9_nulos"]["SHUF_W"]) == 40 and len(ag_out["mn9_nulos"]["SHUF_G"]) == 40)
    espera("J_COHERENTE da PASA (el J del instrumento y el del agregador coinciden)", ag_out["controles"]["J_COHERENTE"])
    # ahora fingimos que el real y los nulos tienen el pin y los controles en verde, para ejercitar el camino de los veredictos
    jr = json.load(open(os.path.join(out, "lifp_real.json")))
    jr["md5"] = dict(al.MD5)
    jr["controles"] = {k: True for k in al.CTRLS_REAL}
    json.dump(jr, open(os.path.join(out, "lifp_real.json"), "w"))
    for f in os.listdir(out):
        if f.startswith("lifp_SHUF_") and f.endswith(".json"):
            d = json.load(open(os.path.join(out, f)))
            d["md5"] = dict(al.MD5)
            json.dump(d, open(os.path.join(out, f), "w"))
    r = subprocess.run(agr, capture_output=True, text=True)
    ag2 = json.load(open(os.path.join(out, "agregado_lifp.json")))
    espera("con pin y controles forzados en verde, decide (no NO_MEDIDO)", ag2["controles"]["ok"] and
           ag2["veredictos"]["MN9"] in ("SOSTENIDA", "REFUTADA", "SIN_DECIDIR"), str(ag2["veredictos"]["MN9"]))
    espera("el log lleva el veredicto y la lectura", "VEREDICTO H_LIFP_MN9" in r.stdout and "LECTURA" in r.stdout)
    shutil.rmtree(tmp, ignore_errors=True)
    print()
    if MALOS:
        print("RESUMEN: FALLAN %d: %s" % (len(MALOS), "; ".join(MALOS)))
        sys.exit(1)
    print("RESUMEN: TODO COMO SE ESPERABA")


if __name__ == "__main__":
    main()
