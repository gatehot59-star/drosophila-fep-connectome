#!/usr/bin/env python3
"""correlograma.py - BRAIN, 2026-11-29. Instrumento SELLO-INSTRUMENTO-ALTERNATIVO.md (commit fff50fe5).
Correlograma cruzado dirigido con control de flancos sobre trenes de espigas; verdad = aristas del parquet de Shiu.
Uso: python3 correlograma.py --prueba
     python3 correlograma.py --espigas DIR --parquet P --salida J
Exit 0 si el instrumento paso sus controles (y hay veredicto o NO_MEDIDO); 3 si un control fallo."""
import argparse
import glob
import json
import os
import sys

import numpy as np

SIG = (10, 60)        # ticks de 0,1 ms: 1 a 6 ms despues
FLK = (100, 400)      # 10 a 40 ms a cada lado
MINSP = 10
FACTOR = 50.0 / 600.0


def z_matriz(i, tk, minsp=MINSP):
    """z[a,b] para neuronas elegibles. Devuelve (ids, z) con ids ordenados por indice de neurona."""
    i = np.asarray(i, dtype=np.int64)
    tk = np.asarray(tk, dtype=np.int64)
    cnt = np.bincount(i)
    ids = np.flatnonzero(cnt >= minsp)
    m = ids.size
    if m < 2:
        return ids, np.zeros((m, m))
    pos = np.full(cnt.size, -1, dtype=np.int64)
    pos[ids] = np.arange(m)
    keep = pos[i] >= 0
    t = tk[keep]
    n = pos[i[keep]]
    o = np.argsort(t, kind='stable')
    t, n = t[o], n[o]
    csig = np.zeros((m, m), dtype=np.int64)
    cfl = np.zeros((m, m), dtype=np.int64)
    lo_s = np.searchsorted(t, t + SIG[0], 'left')
    hi_s = np.searchsorted(t, t + SIG[1], 'left')
    lo_f1 = np.searchsorted(t, t + FLK[0], 'left')
    hi_f1 = np.searchsorted(t, t + FLK[1], 'left')
    lo_f2 = np.searchsorted(t, t - FLK[1], 'right')
    hi_f2 = np.searchsorted(t, t - FLK[0], 'right')
    for k in range(t.size):
        a = n[k]
        if hi_s[k] > lo_s[k]:
            csig[a] += np.bincount(n[lo_s[k]:hi_s[k]], minlength=m)
        if hi_f1[k] > lo_f1[k]:
            cfl[a] += np.bincount(n[lo_f1[k]:hi_f1[k]], minlength=m)
        if hi_f2[k] > lo_f2[k]:
            cfl[a] += np.bincount(n[lo_f2[k]:hi_f2[k]], minlength=m)
    E = cfl * FACTOR
    z = (csig - E) / np.sqrt(np.maximum(E, 1.0))
    np.fill_diagonal(z, 0.0)
    return ids, z


def auc_mw(x, y):
    """AUC de Mann-Whitney: P(x > y) con empates a medias. x positivas, y negativas."""
    from scipy.stats import rankdata
    nx, ny = len(x), len(y)
    r = rankdata(np.concatenate([x, y]))
    return float((r[:nx].sum() - nx * (nx + 1) / 2.0) / (nx * ny))


def ic_hanley(auc, nx, ny):
    q1 = auc / (2 - auc)
    q2 = 2 * auc * auc / (1 + auc)
    var = (auc * (1 - auc) + (nx - 1) * (q1 - auc * auc) + (ny - 1) * (q2 - auc * auc)) / (nx * ny)
    se = float(np.sqrt(max(var, 0.0)))
    return auc - 1.96 * se, auc + 1.96 * se


def veredicto(auc, lo, npos):
    if npos < 30:
        return 'NO_MEDIDO'
    if auc >= 0.65 and lo >= 0.60:
        return 'VALIDO'
    if auc < 0.60:
        return 'NO_VALIDO'
    return 'SIN_DECIDIR'


def pares_ensayo(i, tk, clave_pos, clave_neg, n_neu):
    """z, etiqueta (1 positiva, 0 no-arista) para los pares elegibles; excluye solo-negativas."""
    ids, z = z_matriz(i, tk)
    m = ids.size
    if m < 2:
        return np.zeros(0), np.zeros(0, dtype=np.int8)
    A, B = np.meshgrid(ids, ids, indexing='ij')
    key = A.astype(np.int64) * n_neu + B.astype(np.int64)
    off = ~np.eye(m, dtype=bool)
    key, zz = key[off], z[off]
    pos = np.isin(key, clave_pos)
    neg_solo = np.isin(key, clave_neg) & ~pos
    ok = ~neg_solo
    return zz[ok], pos[ok].astype(np.int8)


def sintetica(rng, planta, n=40, p_edge=0.1, T=10000):
    """Red sintetica de n neuronas a 20 Hz de fondo; si planta, cada arista a->b agrega copias de a a +2 ms con p=0,5."""
    A = rng.random((n, n)) < p_edge
    np.fill_diagonal(A, False)
    spikes = []
    for j in range(n):
        t = np.flatnonzero(rng.random(T) < 20 * 1e-4)
        spikes.append(t)
    if planta:
        base = [s.copy() for s in spikes]
        for a in range(n):
            for b in range(n):
                if A[a, b]:
                    extra = base[a][rng.random(base[a].size) < 0.5] + 20
                    spikes[b] = np.concatenate([spikes[b], extra[extra < T]])
    ii = np.concatenate([np.full(len(s), k) for k, s in enumerate(spikes)])
    tt = np.concatenate(spikes)
    return ii, tt, A


def prueba():
    rng = np.random.default_rng(20261129)
    fallos = []
    pos = neg = 0
    for _ in range(100):
        ta = np.flatnonzero(rng.random(10000) < 50 * 1e-4)
        tb = np.concatenate([ta[rng.random(ta.size) < 0.5] + 20, np.flatnonzero(rng.random(10000) < 20 * 1e-4)])
        tc = np.flatnonzero(rng.random(10000) < 20 * 1e-4)
        ii = np.concatenate([np.zeros(ta.size), np.ones(tb.size), np.full(tc.size, 2)]).astype(np.int64)
        tt = np.concatenate([ta, tb, tc])
        ids, z = z_matriz(ii, tt)
        pos += z[0, 1] > 3
        neg += z[0, 2] > 3
    print('SINTETICO positivo z>3: %d/100  negativo z>3: %d/100' % (pos, neg))
    if pos < 90:
        fallos.append('positivo %d<90' % pos)
    if neg > 5:
        fallos.append('negativo %d>5' % neg)
    res = {}
    for planta in (True, False):
        ii, tt, A = sintetica(rng, planta)
        n_neu = 40
        cp = np.flatnonzero(A.ravel())
        zz, lab = pares_ensayo(ii, tt, cp, np.zeros(0, dtype=np.int64), n_neu)
        npos = int(lab.sum())
        if npos < 30:
            res[planta] = ('NO_MEDIDO', npos)
            continue
        a = auc_mw(zz[lab == 1], zz[lab == 0])
        lo, hi = ic_hanley(a, npos, int((lab == 0).sum()))
        res[planta] = (veredicto(a, lo, npos), round(a, 3))
        if not planta:
            perm = []
            for _ in range(200):
                l2 = rng.permutation(lab)
                perm.append(auc_mw(zz[l2 == 1], zz[l2 == 0]))
            mp = float(np.mean(perm))
            print('PERMUTACION media AUC %.4f' % mp)
            if not 0.48 <= mp <= 0.52:
                fallos.append('permutacion %.3f' % mp)
    print('RED PLANTADA', res[True], ' RED SIN PLANTAR', res[False])
    if res[True][0] != 'VALIDO':
        fallos.append('la red plantada no dio VALIDO: %s' % (res[True],))
    if res[False][0] != 'NO_VALIDO':
        fallos.append('la red sin plantar no dio NO_VALIDO: %s' % (res[False],))
    print('PRUEBA', 'PASS' if not fallos else 'FAIL ' + '; '.join(fallos))
    return not fallos


def principal(a):
    import pyarrow.parquet as pq
    cols = [np.asarray(pq.read_table(a.parquet, columns=[c]).column(0).to_numpy(), dtype=np.int64)
            for c in ('Presynaptic_Index', 'Postsynaptic_Index', 'Excitatory x Connectivity')]
    pre, post, w = cols
    n_neu = int(max(pre.max(), post.max())) + 1
    key = pre * n_neu + post
    cp = np.unique(key[w > 0])
    cn = np.unique(key[w < 0])
    zs, ls, por = [], [], {}
    for f in sorted(glob.glob(os.path.join(a.espigas, '*.npz'))):
        d = np.load(f)
        z, lab = pares_ensayo(d['i'], d['t'], cp, cn, n_neu)
        nombre = os.path.basename(f)[:-4]
        r = {'pares': int(z.size), 'positivas': int(lab.sum())}
        if lab.sum() >= 5 and (lab == 0).sum() >= 5:
            r['auc'] = round(auc_mw(z[lab == 1], z[lab == 0]), 4)
        por[nombre] = r
        print('ENSAYO', nombre, json.dumps(r))
        zs.append(z)
        ls.append(lab)
    z = np.concatenate(zs)
    lab = np.concatenate(ls)
    npos, nneg = int(lab.sum()), int((lab == 0).sum())
    out = {'por_ensayo': por, 'pares_positivos': npos, 'pares_no_arista': nneg}
    if npos >= 1 and nneg >= 1:
        auc = auc_mw(z[lab == 1], z[lab == 0])
        lo, hi = ic_hanley(auc, npos, nneg)
        out.update({'auc': round(auc, 4), 'ic95': [round(lo, 4), round(hi, 4)], 'veredicto': veredicto(auc, lo, npos)})
        zp = z[lab == 1]
        out['z_mediana_positivas'] = round(float(np.median(zp)), 3)
        out['z_mediana_no_aristas'] = round(float(np.median(z[lab == 0])), 3)
    else:
        out['veredicto'] = 'NO_MEDIDO'
    print('VEREDICTO', json.dumps(out, sort_keys=True))
    with open(a.salida, 'w', encoding='utf-8') as f:
        json.dump(out, f, sort_keys=True, indent=1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--prueba', action='store_true')
    ap.add_argument('--espigas')
    ap.add_argument('--parquet')
    ap.add_argument('--salida')
    a = ap.parse_args()
    if a.prueba:
        sys.exit(0 if prueba() else 3)
    principal(a)
