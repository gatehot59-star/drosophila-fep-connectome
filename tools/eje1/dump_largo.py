#!/usr/bin/env python3
"""dump_largo.py - BRAIN, 2026-11-29. Simulador del SELLO-INSTRUMENTO-ALT2.md: mismo modelo de Shiu, mismas fuentes y
tasas que el manifiesto de 009-A1 para un sujeto sin mascara (C0), pero con duracion y semilla elegidas. No reutiliza
ensayo() porque este chequea los eventos de 1 s del manifiesto. Imprime la huella de espigas (la misma funcion del runner)
para el control de reproduccion contra el humo del 2026-11-03.
Uso: python3 dump_largo.py --manifiesto M --sha-manifiesto H --sujeto R01 --regimen A|B --semilla S --segundos T
     --shiu DIR --comp C --conn P --nombre A__1001 --salida DIR"""
import argparse
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'a1'))
import comun_a1 as C  # noqa: E402
import runner_a1 as R  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    for k in ('--manifiesto', '--sha-manifiesto', '--sujeto', '--regimen', '--semilla', '--segundos', '--shiu', '--comp',
              '--conn', '--nombre', '--salida'):
        ap.add_argument(k, required=True)
    ap.add_argument('--target', default='cython')
    a = ap.parse_args()
    t0 = time.time()
    man, sha = R.cargar_manifiesto(a.manifiesto, a.sha_manifiesto)
    celda = [c for c in man['celdas'] if c['sujeto'] == a.sujeto and c['regimen'] == a.regimen]
    if len(celda) != 1:
        raise SystemExit('ABORTA: celda %s %s no esta en el manifiesto' % (a.sujeto, a.regimen))
    grupo = celda[0]['grupo']
    fuentes = man['grupos'][grupo]['fuentes']
    seg = float(a.segundos)
    nt = int(round(seg / C.DT_S))
    s = int(a.semilla)
    evs = []
    for rol, idx, tasa in fuentes:
        evs.append((str(rol), int(idx), C.eventos_bernoulli(C.semilla(grupo, s, idx, rol), tasa, nt)))
    import brian2 as b2
    b2.prefs.codegen.target = a.target
    b2.defaultclock.dt = C.DT_S * b2.second
    b2.seed(R.SEMILLA_BRIAN2)
    shiu = R.cargar_shiu(a.shiu)
    params = dict(shiu.default_params)
    neu, syn, mon = shiu.create_model(a.comp, a.conn, params)
    extra = R.entrada_generador(b2, neu, evs, params)
    net = b2.Network(neu, syn, mon, *extra)
    net.run(seg * b2.second)
    i = np.asarray(mon.i[:], dtype=np.int64)
    tk = np.rint(np.asarray(mon.t_[:], dtype=np.float64) / C.DT_S).astype(np.int64)
    huella = C.huella_espigas(i, tk)
    os.makedirs(a.salida, exist_ok=True)
    np.savez_compressed(os.path.join(a.salida, a.nombre + '.npz'), i=i.astype(np.int32), t=tk.astype(np.int32))
    meta = {'sujeto': a.sujeto, 'regimen': a.regimen, 'grupo': grupo, 'semilla': s, 'segundos': seg,
            'espigas': int(i.size), 'espigas_sha256': huella, 'n_fuentes': len(fuentes),
            'brian2': b2.__version__, 'seg_totales': round(time.time() - t0, 2)}
    with open(os.path.join(a.salida, a.nombre + '.meta.json'), 'w', encoding='utf-8') as f:
        json.dump(meta, f, sort_keys=True)
    print('DUMP %s total=%d sha=%s seg=%.1f' % (a.nombre, i.size, huella, time.time() - t0), flush=True)


if __name__ == '__main__':
    main()
