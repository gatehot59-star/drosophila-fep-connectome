#!/usr/bin/env python3
"""Humo de LIFP en Kaggle (sello tools/mosca_entera/SELLO-LIFPROPIO-YAMADA.md, 2dc6359, seccion 12).

Hace lo que hacen umb-humo.yml y lif-shufg-humo.yml en Actions, pero en un kernel de Kaggle (cuenta fabiomurillohot):
  0. entorno: venv con las versiones de la 049 (numpy 2.5.3, pandas 3.0.5, scipy 1.18.1, pyarrow 25.0.1); si no se
     pueden instalar, sigue con las del kernel y lo DECLARA (ENTORNO_DISTINTO), porque CTRL_UMB051 depende del radio.
  1. baja del repo, fijado al commit PIN, los .py del instrumento y verifica el blob de git de cada uno.
  2. baja los datos publicos (Shiu @91bdd1e7, flywire_annotations @17fc5772) y lif_real.json (md5 pineado).
  3. corre prueba_lifp.py (el instrumento tiene que poder dar rojo tambien aca).
  4. humo: real con otro estimulo (20 no sensoriales, semilla 99) + un nulo k99 SHUF_W y uno SHUF_G con azucar.
  5. guarda todo en /kaggle/working/out con MD5SUMS y, si existe el secreto GH_TOKEN, lo commitea a la rama.
Los numeros del humo NO valen como resultado: miden tiempo, memoria y si calibra. No corre ninguno de los 80 nulos.
Prueba local (sin red): LOCAL_TOOLS=dir LOCAL_DATA=dir python3 kernel.py   (agrega --sin-pin, solo para sinteticos).
"""
import base64
import hashlib
import json
import os
import platform
import resource
import shutil
import subprocess
import sys
import time
import urllib.request

PIN = "966e7755bff18f92366d1973e546ec99c87bff58"          # commit que contiene instrumento y prueba
REPO = "gatehot59-star/drosophila-fep-connectome"
RAMA = "titan/mosca-entera-2026-10-15"
RAW = "https://raw.githubusercontent.com/%s/%s/" % (REPO, PIN)
BLOBS = {"liq_entera.py": "f75bed890c5c0a50055607c376d2e786ac1431b3",
         "umb_entera.py": "a2825421a41ee6fc7dfaadb424e5d8f23e434942",
         "lifp_entera.py": "c8b0f8ada2783563fee2e9af3f378eec34cc2b12",
         "prueba_lifp.py": "186356e30c4a0bf0142f0d01b7aa2568c7c30521"}
DATOS = {"connectivity.parquet": "https://raw.githubusercontent.com/philshiu/Drosophila_brain_model/91bdd1e7dcf193f3e7ca5a8933497fcef63b7960/Connectivity_783.parquet",
         "completeness.csv": "https://raw.githubusercontent.com/philshiu/Drosophila_brain_model/91bdd1e7dcf193f3e7ca5a8933497fcef63b7960/Completeness_783.csv",
         "annotations.tsv": "https://raw.githubusercontent.com/flyconnectome/flywire_annotations/17fc57722002e1a7d38cdd0c89ac382bf92718da/supplemental_files/Supplemental_file1_neuron_annotations.tsv"}
LIF_RUTA = "results/mosca_entera_2026-10-15/actions_correr/lif_real.json"
LIF_MD5 = "f6383d18a0e05efb65696175949df9fa"
DEPS = ["numpy==2.5.3", "pandas==3.0.5", "scipy==1.18.1", "pyarrow==25.0.1"]
OUT = "/kaggle/working/out" if os.path.isdir("/kaggle/working") else os.path.abspath("out_local")
W = "/tmp/lifp"
LOCAL_TOOLS = os.environ.get("LOCAL_TOOLS", "")
LOCAL_DATA = os.environ.get("LOCAL_DATA", "")
ESTADO = {"pasos": {}, "entorno_distinto": False}


def pr(s):
    print(s, flush=True)


def blob_sha(path):
    d = open(path, "rb").read()
    return hashlib.sha1(b"blob %d\0" % len(d) + d).hexdigest()


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def bajar(url, dest):
    for intento in range(3):
        try:
            with urllib.request.urlopen(url, timeout=300) as r, open(dest, "wb") as f:
                shutil.copyfileobj(r, f)
            return
        except Exception as e:  # noqa: BLE001
            pr("  reintento %d de %s: %s" % (intento + 1, url.split("/")[-1], e))
            time.sleep(5 * (intento + 1))
    raise SystemExit("NO SE PUDO BAJAR " + url)


def paso(nombre, cmd, log, env=None):
    """Corre un comando, lo tee a OUT/log y guarda el exit code."""
    t = time.time()
    pr("\n>>> %s\n    %s" % (nombre, " ".join(cmd)))
    with open(os.path.join(OUT, log), "w") as f:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
        for linea in p.stdout:
            sys.stdout.write(linea)
            f.write(linea)
        p.wait()
    mem = round(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024.0)   # maximo ACUMULADO de los hijos, MB
    ESTADO["pasos"][nombre] = {"exit": p.returncode, "segundos": round(time.time() - t, 1), "log": log,
                               "maxrss_hijos_acumulado_mb": mem}
    pr("<<< %s exit=%d (%.0f s, maxrss hijos acumulado %d MB)" % (nombre, p.returncode, time.time() - t, mem))
    return p.returncode


def entorno():
    pr("== entorno ==")
    pr("python=%s plataforma=%s cpus=%s" % (platform.python_version(), platform.platform(), os.cpu_count()))
    if LOCAL_TOOLS:
        return sys.executable
    v = os.path.join(W, "venv")
    rc = subprocess.call([sys.executable, "-m", "venv", v])
    py = os.path.join(v, "bin", "python")
    if rc == 0:
        rc = subprocess.call([py, "-m", "pip", "install", "--quiet", "--no-input"] + DEPS)
    if rc != 0:
        pr("ENTORNO_DISTINTO: no se pudieron instalar las versiones de la 049; sigo con las del kernel")
        ESTADO["entorno_distinto"] = True
        return sys.executable
    return py


def main():
    t_ini = time.time()
    shutil.rmtree(W, ignore_errors=True)
    os.makedirs(W, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    pr("== kernel.py :: humo LIFP (sello 2dc6359, commit pin %s) ==" % PIN[:8])
    py = entorno()
    ver = subprocess.run([py, "-c", "import numpy,pandas,scipy,pyarrow,sys;print('python',sys.version.split()[0],"
                          "'numpy',numpy.__version__,'pandas',pandas.__version__,'scipy',scipy.__version__,"
                          "'pyarrow',pyarrow.__version__)"], capture_output=True, text=True)
    pr(ver.stdout.strip() or ver.stderr[-300:])
    open(os.path.join(OUT, "versiones.txt"), "w").write(ver.stdout)
    # 1. instrumento
    tools = os.path.join(W, "tools")
    os.makedirs(tools, exist_ok=True)
    for nombre, esperado in BLOBS.items():
        dest = os.path.join(tools, nombre)
        if LOCAL_TOOLS:
            shutil.copy(os.path.join(LOCAL_TOOLS, nombre), dest)
        else:
            bajar(RAW + "tools/mosca_entera/" + nombre, dest)
        got = blob_sha(dest)
        pr("BLOB %-16s %s %s" % (nombre, got, "OK" if got == esperado else "DISTINTO (esperado %s)" % esperado))
        if got != esperado:
            raise SystemExit("ABORTA: el blob de %s no es el del commit pin" % nombre)
    # 2. datos
    datos = os.path.join(W, "in")
    os.makedirs(datos, exist_ok=True)
    for nombre, url in DATOS.items():
        dest = os.path.join(datos, nombre)
        if LOCAL_DATA:
            shutil.copy(os.path.join(LOCAL_DATA, nombre), dest)
        else:
            bajar(url, dest)
    lif = os.path.join(datos, "lif_real.json")
    if LOCAL_DATA:
        shutil.copy(os.path.join(LOCAL_DATA, "lif_real.json"), lif)
    else:
        bajar(RAW + LIF_RUTA, lif)
    for nombre in list(DATOS) + ["lif_real.json"]:
        pr("MD5 %-22s %s" % (nombre, md5(os.path.join(datos, nombre))))
    if not LOCAL_DATA and md5(lif) != LIF_MD5:
        raise SystemExit("ABORTA: lif_real.json no es el pineado")
    extra = ["--sin-pin"] if LOCAL_DATA else []
    base = ["--conn", os.path.join(datos, "connectivity.parquet"), "--comp", os.path.join(datos, "completeness.csv"),
            "--annot", os.path.join(datos, "annotations.tsv"), "--lif", lif, "--out", OUT] + extra
    lifp = os.path.join(tools, "lifp_entera.py")
    # 3. la prueba, aca tambien
    paso("prueba", [py, os.path.join(tools, "prueba_lifp.py")], "prueba_lifp.log")
    # 4. humo
    rc = paso("real_humo", [py, lifp] + base + ["--modo", "real", "--humo"], "real_humo.log")
    if rc == 0:
        for tipo in ("SHUF_W", "SHUF_G"):
            paso("nulo_%s_k99" % tipo, [py, lifp] + base + ["--modo", "nulos", "--tipo", tipo, "--k0", "99", "--n", "1",
                                                           "--real-json", os.path.join(OUT, "lifp_real.json"),
                                                           "--humo"], "nulo_%s_k99.log" % tipo)
    else:
        pr("el real no corrio: no se corren los nulos")
    # 5. cierre
    ESTADO["segundos_total"] = round(time.time() - t_ini, 1)
    ESTADO["pin"] = PIN
    ESTADO["entorno"] = ver.stdout.strip()
    json.dump(ESTADO, open(os.path.join(OUT, "estado_kernel.json"), "w"), indent=1)
    with open(os.path.join(OUT, "MD5SUMS.txt"), "w") as f:
        for n in sorted(os.listdir(OUT)):
            if n != "MD5SUMS.txt":
                f.write("%s  %s\n" % (md5(os.path.join(OUT, n)), n))
    pr("\nRESUMEN pasos: " + json.dumps({k: v["exit"] for k, v in ESTADO["pasos"].items()}))
    publicar()
    pr("HUMO LIFP FIN %.0f s" % (time.time() - t_ini))


def publicar():
    """Si hay secreto GH_TOKEN, commitea OUT a la rama. Sin token, los resultados quedan en el output del kernel."""
    token = os.environ.get("GH_TOKEN", "")
    if not token and not LOCAL_TOOLS:
        try:
            from kaggle_secrets import UserSecretsClient  # type: ignore
            token = UserSecretsClient().get_secret("GH_TOKEN")
        except Exception as e:  # noqa: BLE001
            pr("SIN_TOKEN: no hay secreto GH_TOKEN (%s). Los resultados quedan en /kaggle/working/out." % type(e).__name__)
            return
    if not token:
        pr("SIN_TOKEN: los resultados quedan en %s" % OUT)
        return
    auth = base64.b64encode(("x-access-token:" + token).encode()).decode()
    git = ["git", "-c", "http.extraheader=Authorization: Basic " + auth]
    d = os.path.join(W, "repo")
    subprocess.check_call(git + ["clone", "--quiet", "--depth", "1", "--branch", RAMA,
                                 "https://github.com/%s.git" % REPO, d])
    dest = os.path.join(d, "results", "lifp_humo_2026-11-26", "kaggle")
    shutil.rmtree(dest, ignore_errors=True)
    shutil.copytree(OUT, dest)
    subprocess.check_call(["git", "-C", d, "add", "results/lifp_humo_2026-11-26"])
    subprocess.check_call(["git", "-C", d, "-c", "user.name=kaggle-fabiomurillohot", "-c", "user.email=noreply@kaggle.com",
                           "commit", "-q", "-m", "humo LIFP en Kaggle (sello 2dc6359): numeros sin valor, mide tiempo, memoria y calibracion"])
    subprocess.check_call(git + ["-C", d, "pull", "--rebase", "--quiet", "origin", RAMA])
    subprocess.check_call(git + ["-C", d, "push", "--quiet", "origin", "HEAD:" + RAMA])
    pr("PUBLICADO en results/lifp_humo_2026-11-26/kaggle/ de la rama %s" % RAMA)


if __name__ == "__main__":
    main()
