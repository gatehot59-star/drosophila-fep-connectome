#!/usr/bin/env python3
"""analizar.py - BRAIN, 2026-11-29. Aplicabilidad del metodo de fase al LIF de 009-A1 (SELLO-EJE1-APLICABILIDAD.md).

CV de los intervalos entre espigas de x, G y mirar con al menos 10 espigas; veredicto por la regla sellada.
Uso: analizar.py --prueba            (control: tren periodico debe dar CV<=0,5 y tren Bernoulli CV>0,5)
     analizar.py --espigas DIR --salida J   (DIR con <id>.npz y <id>.meta.json por ensayo)
"""
import argparse
import glob
import json
import os
import sys

import numpy as np

MIN_ESPIGAS = 10
UMBRAL_CV = 0.5
MIN_N = 10


def cv_isi(ticks):
    t = np.sort(np.asarray(ticks, dtype=np.float64))
    if t.size < MIN_ESPIGAS:
        return None
    d = np.diff(t)
    m = d.mean()
    return float(d.std() / m) if m > 0 else None


def prueba():
    rng = np.random.Generator(np.random.PCG64(1))
    periodico = np.arange(0, 10000, 200)                       # 50 espigas a intervalo fijo
    bern = np.flatnonzero(rng.random(10000) < 0.005)           # Bernoulli a 50 Hz con dt 0,1 ms
    a, b = cv_isi(periodico), cv_isi(bern)
    ok = a is not None and b is not None and a <= UMBRAL_CV and b > UMBRAL_CV
    print('PRUEBA periodico CV=%s bernoulli CV=%s n_bern=%d -> %s' % (a, b, bern.size, 'PASS' if ok else 'FAIL'))
    return ok


def veredicto(n, f, invalidos, prueba_ok):
    if invalidos or not prueba_ok or n < MIN_N:
        return 'NO_MEDIDO'
    if f >= 0.8:
        return 'APLICA'
    if f <= 0.2:
        return 'NO_APLICA'
    return 'SIN_DECIDIR'


def analizar(dir_esp):
    res, cvs_rel, cvs_todas = [], [], []
    invalidos = []
    for npz in sorted(glob.glob(os.path.join(dir_esp, '*.npz'))):
        base = npz[:-4]
        metaf = base + '.meta.json'
        if not os.path.exists(metaf):
            invalidos.append(os.path.basename(base))
            continue
        meta = json.load(open(metaf, encoding='utf-8'))
        if meta.get('estado') != 'OK':
            invalidos.append(os.path.basename(base))
            continue
        z = np.load(npz)
        i, t = z['i'], z['t']
        rel = sorted(set([int(meta['x'])] + [int(v) for v in meta['G']] + [int(v) for v in meta['mirar']]))
        orden = np.argsort(i, kind='stable')
        i, t = i[orden], t[orden]
        cortes = np.searchsorted(i, np.arange(i.max() + 2)) if i.size else np.zeros(1, dtype=np.int64)
        def tren(n):
            if n + 1 >= cortes.size:
                return np.zeros(0)
            return t[cortes[n]:cortes[n + 1]]
        cr = {n: cv_isi(tren(n)) for n in rel}
        cr = {n: c for n, c in cr.items() if c is not None}
        ca = []
        for n in np.unique(i):
            c = cv_isi(tren(int(n)))
            if c is not None:
                ca.append(c)
        cvs_rel.extend(cr.values())
        cvs_todas.extend(ca)
        res.append({'ensayo': os.path.basename(base), 'espigas_total': int(i.size), 'n_relevo_elegibles': len(cr),
                    'cv_x': cr.get(int(meta['x'])), 'cv_relevos_mediana': float(np.median(list(cr.values()))) if cr else None,
                    'n_todas_elegibles': len(ca), 'cv_todas_mediana': float(np.median(ca)) if ca else None})
    n = len(cvs_rel)
    f = float(np.mean(np.asarray(cvs_rel) <= UMBRAL_CV)) if n else 0.0
    return res, n, f, invalidos, cvs_todas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prueba', action='store_true')
    ap.add_argument('--espigas')
    ap.add_argument('--salida')
    a = ap.parse_args()
    ok = prueba()
    if a.prueba:
        sys.exit(0 if ok else 1)
    res, n, f, inval, todas = analizar(a.espigas)
    v = veredicto(n, f, inval, ok)
    out = {'veredicto': v, 'n_relevos_elegibles': n, 'fraccion_cv_menor_igual_0_5': f, 'invalidos': inval,
           'umbral_cv': UMBRAL_CV, 'min_espigas': MIN_ESPIGAS, 'por_ensayo': res,
           'descriptivo_todas_las_neuronas': {'n': len(todas), 'fraccion_cv_menor_igual_0_5':
                                              float(np.mean(np.asarray(todas) <= UMBRAL_CV)) if todas else None}}
    json.dump(out, open(a.salida, 'w', encoding='utf-8'), indent=1, sort_keys=True)
    print('VEREDICTO', v, 'n=%d f=%.3f invalidos=%s' % (n, f, inval))
    for r in res:
        print('ENSAYO', json.dumps(r, sort_keys=True))
    sys.exit(0)


if __name__ == '__main__':
    main()
