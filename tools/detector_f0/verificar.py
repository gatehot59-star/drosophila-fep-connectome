#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verificar.py : recomputa, con codigo aparte, el veredicto de la fase 0 del detector a partir de
los numeros crudos por par y por semilla que dejo banco.py. No importa banco.py y trae escritas
las constantes selladas: si el json trae otras, lo dice.

uso: verificar.py resultados.json      (sale con 0 solo si todo coincide)
"""
from __future__ import print_function

import json
import sys

import numpy as np

SELLO = {
    'MARGEN': 0.02, 'TECHO_A': 0.98, 'TECHO_B': 0.995, 'RESOL_A': 0.70, 'RESOL_B': 0.80,
    'PISO_A': 0.90, 'PISO_B_AUC': 0.95, 'PISO_B_TPR': 0.90, 'C2_A': 0.95, 'C2_B': 0.99, 'C3_A': 0.20,
    'C3B_LO': 0.25, 'C3B_HI': 0.75, 'TOL_C': 1e-3, 'BOOT': 10000, 'BOOT_SEMILLA': 20261130,
    'SEMILLAS': 10, 'NV': 93, 'NB': 36, 'LN_GAMMA': 0.06, 'B_TAU': -2.0, 'MLP_OCULTAS': 146,
    'MD5_CABECERA': '6199c45246ad48e2ff4261654f705069',
}
ORDEN_K = ['K0', 'K1', 'K2', 'K3']
SIN_MOTOR = {'A': ['R', 'R_ema', 'L', 'L_ema', 'N', 'N_ema'], 'B': ['R', 'R_ema', 'L_pred']}
CON_MOTOR = {'A': ['M'], 'B': ['M_estado', 'M_pred']}
NPARES = 6
fallas = []


def chk(nombre, cond, detalle=''):
    print('%s %s %s' % ('PASS' if cond else 'FAIL', nombre, detalle))
    if not cond:
        fallas.append(nombre)


def cerca(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol


def media(v):
    t = 0.0
    for x in v:
        t += float(x)
    return t / len(v)


def veredicto(sin, con, techo, resol):
    """sin, con: dict brazo -> lista de valores por par. Mismo flujo de indices que el banco,
    cuentas hechas con bucles."""
    ns = sorted(sin)
    nc = sorted(con)
    ms = [media(sin[b]) for b in ns]
    mc = [media(con[b]) for b in nc]
    mejor_s = max(ms)
    mejor_c = max(mc)
    idx = np.random.RandomState(SELLO['BOOT_SEMILLA']).randint(0, NPARES, size=(SELLO['BOOT'], NPARES))
    d = []
    for fila in idx:
        bs = max(media([sin[b][i] for i in fila]) for b in ns)
        bc = max(media([con[b][i] for i in fila]) for b in nc)
        d.append(bc - bs)
    d.sort()

    def pct(q):                       # percentil con interpolacion lineal
        pos = (len(d) - 1) * q / 100.0
        k = int(pos)
        f = pos - k
        return d[k] if k + 1 >= len(d) else d[k] * (1.0 - f) + d[k + 1] * f

    lo, hi = pct(2.5), pct(97.5)
    m = SELLO['MARGEN']
    en_techo = mejor_s >= techo
    if lo > m:
        v = 'SUPERA'
    elif hi < -m:
        v = 'NO_IGUALA'
    elif lo >= -m and hi <= m:
        v = 'IGUALA_EN_TECHO' if en_techo else 'IGUALA'
    else:
        v = 'SIN_DECIDIR'
    return {'veredicto': v, 'delta': mejor_c - mejor_s, 'lo': lo, 'hi': hi, 'en_techo': en_techo,
            'resoluble': max(mejor_s, mejor_c) >= resol, 'mejor_s': ns[ms.index(mejor_s)],
            'mejor_c': nc[mc.index(mejor_c)], 'valor_s': mejor_s, 'valor_c': mejor_c}


def main():
    j = json.load(open(sys.argv[1]))
    p = j['param']
    for k, v in sorted(SELLO.items()):
        chk('constante sellada %s' % k, p.get(k) == v, 'json=%r sello=%r' % (p.get(k), v))
    chk('pares', len(j['pares']) == NPARES and [tuple(x) for x in j['pares']] == [(a, b) for a in range(3) for b in range(3) if a != b])
    conds = j['resultados']['cond']
    chk('condiciones', list(conds) == ORDEN_K, str(list(conds)))
    dec = j['veredicto']
    por = {'A': {}, 'B': {}}
    for k in ORDEN_K:
        for modo in ('A', 'B'):
            c = conds[k][modo]
            for b, vals in c['brazos'].items():
                chk('%s %s %s: %d pares en rango' % (k, modo, b, NPARES), len(vals) == NPARES and all(0.0 <= x <= 1.0 for x in vals))
                crudo = c['semillas'][b]
                chk('%s %s %s: la media por par sale de las semillas' % (k, modo, b),
                    all(cerca(media(crudo[i]), vals[i]) for i in range(NPARES)))
                if b.startswith('M') or b.startswith('N'):
                    chk('%s %s %s: %d semillas' % (k, modo, b, SELLO['SEMILLAS']), all(len(x) == SELLO['SEMILLAS'] for x in crudo))
            falta = [b for b in SIN_MOTOR[modo] + CON_MOTOR[modo] if b not in c['brazos']]
            chk('%s %s: estan todos los brazos' % (k, modo), not falta, str(falta))
            if falta:
                continue
            v = veredicto(dict((b, c['brazos'][b]) for b in SIN_MOTOR[modo]), dict((b, c['brazos'][b]) for b in CON_MOTOR[modo]),
                          SELLO['TECHO_' + modo], SELLO['RESOL_' + modo])
            por[modo][k] = v
            d = dec['por_condicion'][modo][k]
            chk('%s %s: veredicto %s' % (k, modo, v['veredicto']), d['veredicto'] == v['veredicto'], 'banco=%s' % d['veredicto'])
            chk('%s %s: delta e intervalo' % (k, modo), cerca(d['delta'], v['delta']) and cerca(d['ic95'][0], v['lo']) and cerca(d['ic95'][1], v['hi']),
                'delta=%+.6f ic=[%+.6f, %+.6f]' % (v['delta'], v['lo'], v['hi']))
            chk('%s %s: techo y resolubilidad' % (k, modo), d['en_techo'] == v['en_techo'] and d['resoluble'] == v['resoluble'])
            chk('%s %s: mejores brazos' % (k, modo), d['mejor_sin_motor'] == v['mejor_s'] and d['mejor_con_motor'] == v['mejor_c'],
                '%s=%.4f %s=%.4f' % (v['mejor_s'], v['valor_s'], v['mejor_c'], v['valor_c']))
    k0 = conds['K0']
    cA, cB = k0['A']['control'], k0['B']['control']
    ctl = {}
    ctl['C2_A_misma_carga'] = max(media(cA['misma_carga'][b]) for b in ('R', 'R_ema', 'L', 'L_ema')) >= SELLO['C2_A']
    ctl['C2_B_misma_carga'] = media(cB['misma_carga']['R']) >= SELLO['C2_B']
    ctl['C3_A_etiquetas_barajadas'] = max(media(cA['etiquetas_barajadas'][b]) for b in ('L', 'M')) <= SELLO['C3_A']
    ctl['C3_B_normal_vs_normal'] = all(SELLO['C3B_LO'] <= media(cB['normal_vs_normal'][b]) <= SELLO['C3B_HI'] for b in ('R', 'M_pred'))
    c5 = max(max(conds[k]['A']['control']['c5_dif_max'], conds[k]['B']['control']['c5_dif_max']) for k in ORDEN_K)
    c5d = max(conds[k]['A']['control']['c5_desacuerdo'] for k in ORDEN_K)
    ctl['C5_detector_dentro_del_motor'] = (c5 <= SELLO['TOL_C'] and c5d <= 0.001)
    ctl['C6_brazos_distintos'] = min(conds[k]['A']['control'][x] for k in ORDEN_K for x in ('dif_M_sinmem', 'dif_M_baraj')) > 1e-3
    for nombre, verde in sorted(ctl.items()):
        chk('control %s: %s' % (nombre, 'VERDE' if verde else 'ROJO'), dec['controles'][nombre]['verde'] == verde)
    glob = {}
    for modo in ('A', 'B'):
        if len(por[modo]) != len(ORDEN_K):
            glob[modo] = 'SIN VEREDICTO (faltan brazos)'
            continue
        dk = None
        for k in ORDEN_K:
            if (not por[modo][k]['en_techo']) and por[modo][k]['resoluble']:
                dk = k
                break
        if dk is None:
            dk = 'K0'
        v = por[modo][dk]['veredicto']
        propios = ['C2_A_misma_carga', 'C3_A_etiquetas_barajadas'] if modo == 'A' else ['C2_B_misma_carga', 'C3_B_normal_vs_normal']
        rojos = [x for x in propios + ['C5_detector_dentro_del_motor', 'C6_brazos_distintos'] if not ctl[x]]
        if rojos:
            v = 'SIN VEREDICTO (control en rojo: %s)' % ', '.join(rojos)
        glob[modo] = v
        chk('global %s: decisiva %s, %s' % (modo, dk, v), dec['global'][modo]['condicion_decisiva'] == dk and dec['global'][modo]['veredicto'] == v,
            'banco=%s/%s' % (dec['global'][modo]['condicion_decisiva'], dec['global'][modo]['veredicto']))
    mA = media(k0['A']['brazos']['M'])
    mejorB = max(CON_MOTOR['B'], key=lambda b: media(k0['B']['brazos'][b]))
    aB, tB = media(k0['B']['brazos'][mejorB]), media(k0['B']['tpr0'][mejorB])
    pisoA = mA >= SELLO['PISO_A']
    pisoB = aB >= SELLO['PISO_B_AUC'] and tB >= SELLO['PISO_B_TPR']
    chk('piso A: %s (M=%.4f)' % ('cumple' if pisoA else 'no cumple', mA), dec['piso_en_K0']['A']['cumple'] == pisoA)
    chk('piso B: %s (%s auc=%.4f tpr=%.4f)' % ('cumple' if pisoB else 'no cumple', mejorB, aB, tB), dec['piso_en_K0']['B']['cumple'] == pisoB)
    if glob['B'] in ('SUPERA', 'IGUALA', 'IGUALA_EN_TECHO') and pisoB:
        prod = 'EL MOTOR ENTRA AL PRODUCTO' + ('' if glob['B'] == 'SUPERA' else ' SIN VENTAJA DEMOSTRADA')
    elif glob['B'] == 'NO_IGUALA':
        prod = 'EL MOTOR NO ENTRA AL PRODUCTO'
    else:
        prod = 'SIN DECISION'
    chk('decision de producto: %s' % prod, dec['decision_de_producto'] == prod, 'banco=%s' % dec['decision_de_producto'])
    print('VERIFICADOR: %s (%d fallas)' % ('COINCIDE' if not fallas else 'NO COINCIDE', len(fallas)))
    sys.exit(0 if not fallas else 1)


if __name__ == '__main__':
    main()
