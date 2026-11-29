#!/usr/bin/env python3
"""correlograma2.py - BRAIN, 2026-11-29. Agregacion de SELLO-INSTRUMENTO-ALT2.md sobre el instrumento de correlograma.py
(sin tocarlo). Uso: python3 correlograma2.py --espigas DIR --parquet P --salida J   (nombres A__1001.npz, B__1011.npz)"""
import argparse
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import correlograma as K  # noqa: E402


def pares_con_tasa(i, tk, cp, cn, n_neu):
    i = np.asarray(i, dtype=np.int64)
    cnt = np.bincount(i)
    ids, z = K.z_matriz(i, tk)
    m = ids.size
    if m < 2:
        e = np.zeros(0)
        return e, np.zeros(0, dtype=np.int8), np.zeros(0, dtype=np.int8)
    tasa = cnt[ids]
    q = np.quantile(tasa, [1 / 3.0, 2 / 3.0])
    tc = np.digitize(tasa, q)
    A, B = np.meshgrid(ids, ids, indexing='ij')
    key = A.astype(np.int64) * n_neu + B.astype(np.int64)
    TA, TB = np.meshgrid(tc, tc, indexing='ij')
    off = ~np.eye(m, dtype=bool)
    key, zz, est = key[off], z[off], (3 * TA + TB)[off].astype(np.int8)
    pos = np.isin(key, cp)
    ok = ~(np.isin(key, cn) & ~pos)
    return zz[ok], pos[ok].astype(np.int8), est[ok]


def auc_pool(z, lab):
    npos, nneg = int(lab.sum()), int((lab == 0).sum())
    if npos < 1 or nneg < 1:
        return None
    a = K.auc_mw(z[lab == 1], z[lab == 0])
    lo, hi = K.ic_hanley(a, npos, nneg)
    return {'auc': round(a, 4), 'ic95': [round(lo, 4), round(hi, 4)], 'positivas': npos, 'no_aristas': nneg}


def auc_estratos(z, lab, est):
    num = den = 0.0
    usados = []
    for s in range(9):
        sel = est == s
        npos, nneg = int(lab[sel].sum()), int((lab[sel] == 0).sum())
        if npos >= 30 and nneg >= 30:
            a = K.auc_mw(z[sel & (lab == 1)], z[sel & (lab == 0)])
            num += a * npos
            den += npos
            usados.append({'estrato': s, 'positivas': npos, 'no_aristas': nneg, 'auc': round(a, 4)})
    if len(usados) < 3:
        return None, usados
    return round(num / den, 4), usados


def principal(a):
    import pyarrow.parquet as pq
    pre, post, w = [np.asarray(pq.read_table(a.parquet, columns=[c]).column(0).to_numpy(), dtype=np.int64)
                    for c in ('Presynaptic_Index', 'Postsynaptic_Index', 'Excitatory x Connectivity')]
    n_neu = int(max(pre.max(), post.max())) + 1
    key = pre * n_neu + post
    cp, cn = np.unique(key[w > 0]), np.unique(key[w < 0])
    Z, L, E, R, por = [], [], [], [], {}
    for f in sorted(glob.glob(os.path.join(a.espigas, '*.npz'))):
        d = np.load(f)
        nombre = os.path.basename(f)[:-4]
        reg = nombre.split('__')[0]
        z, lab, est = pares_con_tasa(d['i'], d['t'], cp, cn, n_neu)
        por[nombre] = {'pares': int(z.size), 'positivas': int(lab.sum()), 'espigas': int(len(d['i']))}
        if lab.sum() >= 5 and (lab == 0).sum() >= 5:
            por[nombre]['auc'] = round(K.auc_mw(z[lab == 1], z[lab == 0]), 4)
        print('ENSAYO', nombre, json.dumps(por[nombre]), flush=True)
        Z.append(z); L.append(lab); E.append(est); R.append(np.full(z.size, 0 if reg == 'A' else 1, dtype=np.int8))
    z, lab, est, reg = map(np.concatenate, (Z, L, E, R))
    out = {'por_ensayo': por}
    prim = auc_pool(z, lab)
    out['primario'] = prim
    out['regimen_A'] = auc_pool(z[reg == 0], lab[reg == 0])
    out['regimen_B'] = auc_pool(z[reg == 1], lab[reg == 1])
    ae, usados = auc_estratos(z, lab, est)
    out['auc_estratificada'] = ae
    out['estratos_usados'] = usados
    if prim is None:
        out['veredicto'] = 'NO_MEDIDO'
    else:
        v = K.veredicto(prim['auc'], prim['ic95'][0], prim['positivas'])
        motivos = []
        if v == 'VALIDO':
            for nom in ('regimen_A', 'regimen_B'):
                if out[nom] is None or out[nom]['auc'] < 0.60:
                    motivos.append('%s AUC < 0,60' % nom)
            if ae is None:
                motivos.append('control de tasa NO MEDIDO (menos de 3 estratos)')
            elif ae < 0.60:
                motivos.append('AUC estratificada %.4f < 0,60' % ae)
            if motivos:
                v = 'SIN_DECIDIR'
        out['veredicto'] = v
        out['motivos_de_baja'] = motivos
    print('VEREDICTO', json.dumps(out, sort_keys=True), flush=True)
    with open(a.salida, 'w', encoding='utf-8') as f:
        json.dump(out, f, sort_keys=True, indent=1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--espigas', required=True)
    ap.add_argument('--parquet', required=True)
    ap.add_argument('--salida', required=True)
    principal(ap.parse_args())
