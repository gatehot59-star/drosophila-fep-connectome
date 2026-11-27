#!/usr/bin/env python3
"""Prueba de agregar_lifp_ext.py y lifp_ext.py: numeros plantados, controles que pueden dar rojo, punta a punta sintetico."""
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import agregar_lifp_ext as ae  # noqa: E402
import prueba_lifp as pl  # noqa: E402

malos = []


def rep(nombre, ok, extra=""):
    print("%-95s %s %s" % (nombre, "PASA" if ok else "FALLA", extra))
    if not ok:
        malos.append(nombre)


def azar(estados, rangos):
    return {s: {"estado": e, "rango_mn9": r} for s, e, r in zip(range(1000, 1020), estados, rangos)}


print("== A. veredicto AZAR con numeros plantados ==")
ok20 = ["OK"] * 20
v, n, a = ae.veredicto_azar(azar(ok20, [0] * 20)); rep("MN9 nunca arriba: SOSTENIDA", v == "SOSTENIDA", (n, a))
v, n, a = ae.veredicto_azar(azar(ok20, [1] + [0] * 19)); rep("1 arriba: SOSTENIDA (borde)", v == "SOSTENIDA", (n, a))
v, n, a = ae.veredicto_azar(azar(ok20, [1, 2] + [0] * 18)); rep("2 arriba: SIN_DECIDIR", v == "SIN_DECIDIR", (n, a))
v, n, a = ae.veredicto_azar(azar(ok20, [1, 2, 3, 4] + [0] * 16)); rep("4 arriba: SIN_DECIDIR (borde)", v == "SIN_DECIDIR", (n, a))
v, n, a = ae.veredicto_azar(azar(ok20, [1, 2, 3, 4, 10] + [0] * 15)); rep("5 arriba (rango 10 cuenta): REFUTADA", v == "REFUTADA", (n, a))
v, n, a = ae.veredicto_azar(azar(ok20, [11, 12, 50, 100, 270] + [0] * 15)); rep("rango 11 o mas NO cuenta como arriba", v == "SOSTENIDA", (n, a))
v, n, a = ae.veredicto_azar(azar(["OK"] * 14 + ["NO_ALCANZA"] * 6, [1] * 20)); rep("14 con calibracion OK: INCOMPLETO", v == "INCOMPLETO", (n, a))
v, n, a = ae.veredicto_azar(azar(["OK"] * 15 + ["NO_BAJA"] * 5, [1] * 5 + [0] * 15)); rep("las no calibradas no cuentan como arriba", v == "REFUTADA" and n == 15, (n, a))
rep("lectura R09 SOSTENIDA + AZAR SOSTENIDA = resultado fuerte", "resultado fuerte" in ae.lectura("SOSTENIDA", "SOSTENIDA"))
rep("lectura R09 SOSTENIDA + AZAR REFUTADA = sumidero generico", "sumidero" in ae.lectura("SOSTENIDA", "REFUTADA"))
rep("lectura R09 REFUTADA = ganancia concentrada en lazos", "ganancia concentrada" in ae.lectura("REFUTADA", "SOSTENIDA"))
rep("lectura con R09 NO_MEDIDO no inventa", "sin lectura" in ae.lectura("NO_MEDIDO", "NO_MEDIDO"))
rep("lectura R09 REFUTADA habla aunque AZAR sea NO_MEDIDO", "ganancia concentrada" in ae.lectura("REFUTADA", "NO_MEDIDO"))
rep("lectura R09 SOSTENIDA con AZAR NO_MEDIDO no afirma especificidad", "no se midio" in ae.lectura("SOSTENIDA", "NO_MEDIDO"))

print("\n== B. punta a punta sobre un conectoma sintetico ==")
tmp = tempfile.mkdtemp()
conn, comp, annot, lif = pl.sintetico(tmp)
C, E = os.path.join(tmp, "correr"), os.path.join(tmp, "ext")
os.makedirs(C); os.makedirs(E)
base = ["--conn", conn, "--comp", comp, "--annot", annot, "--lif", lif, "--sin-pin"]
r = subprocess.run([sys.executable, os.path.join(AQUI, "lifp_entera.py")] + base + ["--out", C, "--modo", "real"], capture_output=True, text=True)
rep("CORRER sintetico: el real corre", r.returncode == 0, r.stdout[-120:] if r.returncode else "")
for t in ("SHUF_W", "SHUF_G"):
    for k0 in (0, 20):
        subprocess.run([sys.executable, os.path.join(AQUI, "lifp_entera.py")] + base + ["--out", C, "--modo", "nulos", "--tipo", t, "--k0", str(k0), "--n", "20", "--real-json", os.path.join(C, "lifp_real.json")], capture_output=True, text=True)
    for k0 in (0, 20):
        r = subprocess.run([sys.executable, os.path.join(AQUI, "lifp_ext.py")] + base + ["--out", E, "--modo", "r09", "--tipo", t, "--k0", str(k0), "--n", "20", "--real-json", os.path.join(C, "lifp_real.json")], capture_output=True, text=True)
        rep("R09 %s k0=%d corre" % (t, k0), r.returncode == 0, r.stderr[-200:] if r.returncode else "")
for ch in (list(range(1000, 1010)), list(range(1010, 1020))):
    r = subprocess.run([sys.executable, os.path.join(AQUI, "lifp_ext.py")] + base + ["--out", E, "--modo", "azar", "--semillas", ",".join(map(str, ch)), "--real-json", os.path.join(C, "lifp_real.json")], capture_output=True, text=True)
    rep("AZAR %d..%d corre" % (ch[0], ch[-1]), r.returncode == 0, r.stderr[-200:] if r.returncode else "")
s = subprocess.run([sys.executable, os.path.join(AQUI, "agregar_lifp_ext.py"), "--dir", E, "--correr-dir", C], capture_output=True, text=True)
rep("el agregador corre (exit 0)", s.returncode == 0, s.stderr[-200:])
sal = json.load(open(os.path.join(E, "agregado_lifp_ext.json")))
rep("sobre un sintetico el PIN falla y todo queda NO_MEDIDO (control negativo)", sal["R09_MN9"] == "NO_MEDIDO" and not sal["controles"]["PIN"])
rep("R09_COMPLETO da PASA (40+40 nulos leidos)", sal["controles"]["R09_COMPLETO"])
rep("AZAR_LIMPIO da PASA (ningun estimulo con azucar ni MN9)", sal["controles"]["AZAR_LIMPIO"])
rep("R09_DISTINTO_G1 da PASA (no es la misma funcion que el CORRER)", sal["controles"]["R09_DISTINTO_G1"])
# pin y controles del real forzados en verde: ahora decide
for f in glob.glob(os.path.join(E, "ext_*.json")) + glob.glob(os.path.join(C, "lifp_*.json")):
    d = json.load(open(f))
    d["md5"] = dict(ae.MD5)
    if os.path.basename(f) == "lifp_real.json":
        d["controles"] = {k: True for k in ae.CTRLS_REAL}
    json.dump(d, open(f, "w"))
s = subprocess.run([sys.executable, os.path.join(AQUI, "agregar_lifp_ext.py"), "--dir", E, "--correr-dir", C], capture_output=True, text=True)
sal = json.load(open(os.path.join(E, "agregado_lifp_ext.json")))
rep("con pin y controles forzados en verde, decide", sal["R09_MN9"] != "NO_MEDIDO" and sal["AZAR"] != "NO_MEDIDO", "R09=%s AZAR=%s" % (sal["R09_MN9"], sal["AZAR"]))
# controles POR LECTURA: AZAR_CALIB en rojo (6 semillas FUERA) no apaga R09
for f in glob.glob(os.path.join(E, "ext_azar_*.json")):
    d = json.load(open(f))
    for k in sorted(d["semillas"])[:3]:
        d["semillas"][k]["estado"] = "FUERA"
    json.dump(d, open(f, "w"))
subprocess.run([sys.executable, os.path.join(AQUI, "agregar_lifp_ext.py"), "--dir", E, "--correr-dir", C], capture_output=True, text=True)
sal = json.load(open(os.path.join(E, "agregado_lifp_ext.json")))
rep("AZAR_CALIB en rojo: AZAR NO_MEDIDO pero R09 decide", (not sal["controles"]["AZAR_CALIB"]) and sal["AZAR"] == "NO_MEDIDO" and sal["R09_MN9"] != "NO_MEDIDO", "R09=%s AZAR=%s" % (sal["R09_MN9"], sal["AZAR"]))
# un estimulo con MN9 adentro apaga el control
f = sorted(glob.glob(os.path.join(E, "ext_azar_*.json")))[0]
d = json.load(open(f)); k = sorted(d["semillas"])[0]; d["semillas"][k]["limpio"] = False; json.dump(d, open(f, "w"))
subprocess.run([sys.executable, os.path.join(AQUI, "agregar_lifp_ext.py"), "--dir", E, "--correr-dir", C], capture_output=True, text=True)
sal = json.load(open(os.path.join(E, "agregado_lifp_ext.json")))
rep("un estimulo sucio apaga todo (AZAR_LIMPIO en rojo)", (not sal["controles"]["AZAR_LIMPIO"]) and sal["AZAR"] == "NO_MEDIDO")
shutil.rmtree(tmp)
print("\nRESUMEN: %s" % ("TODO COMO SE ESPERABA" if not malos else "FALLAN: %s" % malos))
sys.exit(1 if malos else 0)
