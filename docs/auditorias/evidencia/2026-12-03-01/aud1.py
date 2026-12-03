#!/usr/bin/env python3
# aud1.py : recalculo independiente del veredicto de la fase 0 del detector a partir de los valores
# crudos por semilla y par de resultados.json. Escrito por el auditor desde el texto del SELLO;
# no importa banco.py ni verificar.py. Agrega lo que el banco midio y nadie leyo.
import itertools, json, sys
import numpy as np

j = json.load(open(sys.argv[1]))
R = j['resultados']['cond']
pares = [tuple(p) for p in j['pares']]
NM = {'A': ['R', 'R_ema', 'L', 'L_ema', 'N', 'N_ema'], 'B': ['R', 'R_ema', 'L_pred']}
MO = {'A': ['M'], 'B': ['M_estado', 'M_pred']}
TECHO = {'A': 0.98, 'B': 0.995}
RESOL = {'A': 0.70, 'B': 0.80}
MARGEN = 0.02
n = len(pares)
IDX_EXACTO = np.array(list(itertools.product(range(n), repeat=n)))          # 6^6 = 46656 remuestras
IDX_MC = np.random.RandomState(20261130).randint(0, n, size=(10000, n))


def por_par(k, modo, b):
    return np.array([float(np.mean(v)) for v in R[k][modo]['semillas'][b]])


def ic(an, am, idx):
    d = am[:, idx].mean(axis=2).max(axis=0) - an[:, idx].mean(axis=2).max(axis=0)
    lo, hi = np.percentile(d, [2.5, 97.5])
    return float(lo), float(hi)


def regla(lo, hi, mejor_nm, techo):
    if lo > MARGEN:
        return 'SUPERA'
    if hi < -MARGEN:
        return 'NO_IGUALA'
    if lo >= -MARGEN and hi <= MARGEN:
        return 'IGUALA_EN_TECHO' if mejor_nm >= techo else 'IGUALA'
    return 'SIN_DECIDIR'


def veredicto(k, modo, nm, mo):
    an = np.array([por_par(k, modo, b) for b in nm])
    am = np.array([por_par(k, modo, b) for b in mo])
    mn, mm = an.mean(axis=1), am.mean(axis=1)
    bn, bm = nm[int(mn.argmax())], mo[int(mm.argmax())]
    lo, hi = ic(an, am, IDX_MC)
    lox, hix = ic(an, am, IDX_EXACTO)
    return dict(delta=float(mm.max() - mn.max()), mc=(lo, hi), exacto=(lox, hix), bn=bn, vn=float(mn.max()),
                bm=bm, vm=float(mm.max()), v_mc=regla(lo, hi, mn.max(), TECHO[modo]),
                v_exacto=regla(lox, hix, mn.max(), TECHO[modo]),
                techo=bool(mn.max() >= TECHO[modo]), resol=bool(max(mn.max(), mm.max()) >= RESOL[modo]))


def decisiva(vs):
    for k in vs:
        if (not vs[k]['techo']) and vs[k]['resol']:
            return k
    return list(vs)[0]


print('== 1. RECALCULO del veredicto sellado (mc = misma semilla del sello; exacto = las 46656 remuestras)')
fallas = 0
for modo in 'AB':
    vs = {}
    for k in R:
        nm = [b for b in NM[modo] if b in R[k][modo]['semillas']]
        v = veredicto(k, modo, nm, MO[modo])
        vs[k] = v
        bj = j['veredicto']['por_condicion'][modo][k]
        igual = (bj['veredicto'] == v['v_mc'] and abs(bj['delta'] - v['delta']) < 1e-9
                 and abs(bj['ic95'][0] - v['mc'][0]) < 1e-9 and abs(bj['ic95'][1] - v['mc'][1]) < 1e-9)
        fallas += 0 if igual else 1
        print('%s %s  %-15s delta=%+.4f  ic_mc=[%+.4f,%+.4f]  ic_exacto=[%+.4f,%+.4f] -> %-15s | sin=%s(%.4f) con=%s(%.4f) | banco: %s %s' % (
            modo, k, v['v_mc'], v['delta'], v['mc'][0], v['mc'][1], v['exacto'][0], v['exacto'][1], v['v_exacto'],
            v['bn'], v['vn'], v['bm'], v['vm'], bj['veredicto'], 'COINCIDE' if igual else 'DIFIERE'))
    kd = decisiva(vs)
    gj = j['veredicto']['global'][modo]
    ok = (gj['condicion_decisiva'] == kd and gj['veredicto'] == vs[kd]['v_mc'])
    fallas += 0 if ok else 1
    print('   GLOBAL %s: decisiva %s -> %s (exacto: %s) | banco: %s %s %s' % (
        modo, kd, vs[kd]['v_mc'], vs[kd]['v_exacto'], gj['condicion_decisiva'], gj['veredicto'], 'COINCIDE' if ok else 'DIFIERE'))
print('   decision del banco: %s | diferencias con mi recalculo: %d' % (j['veredicto']['decision_de_producto'], fallas))

print()
print('== 2. PAR POR PAR en las condiciones decisivas (entrena->prueba; cargas 0,1,2 = 1,2,3 HP)')
for modo, k, brazos in (('A', 'K0', ['R', 'R_ema', 'L', 'L_ema', 'N', 'N_ema', 'M', 'M_sinmem', 'M_baraj']),
                        ('B', 'K3', ['R', 'R_ema', 'L_pred', 'M_estado', 'M_pred', 'M_estado_sinmem'])):
    if k not in R:
        continue
    print('modo %s %s  %s' % (modo, k, ' '.join('%d>%d   ' % p for p in pares)))
    for b in brazos:
        if b in R[k][modo]['semillas']:
            print('  %-16s %s  media %.4f' % (b, ' '.join('%.4f' % x for x in por_par(k, modo, b)), por_par(k, modo, b).mean()))
    nm = [b for b in NM[modo] if b in R[k][modo]['semillas']]
    an = np.array([por_par(k, modo, b) for b in nm])
    am = np.array([por_par(k, modo, b) for b in MO[modo]])
    dmej = am.max(axis=0) - an.max(axis=0)
    dfijo = am[am.mean(axis=1).argmax()] - an[an.mean(axis=1).argmax()]
    print('  delta por par, mejor de cada lado elegido en cada par : %s' % ' '.join('%+.4f' % x for x in dmej))
    print('  delta por par, brazos fijos (los mejores en media)    : %s  -> pares con delta < -0.02: %d de %d; con delta > 0: %d' % (
        ' '.join('%+.4f' % x for x in dfijo), int((dfijo < -MARGEN).sum()), n, int((dfijo > 0).sum())))
    for eje, nombre in ((1, 'por carga de PRUEBA'), (0, 'por carga de ENTRENAMIENTO')):
        g = [float(np.mean([dfijo[i] for i, p in enumerate(pares) if p[eje] == c])) for c in range(3)]
        print('  delta agrupado %-26s: %s' % (nombre, ' '.join('%+.4f' % x for x in g)))

print()
print('== 3. SENSIBILIDAD (no sellada; solo para saber de que depende el veredicto)')
for k in R:
    nm = [b for b in NM['A'] if b in R[k]['A']['semillas']]
    v = veredicto(k, 'A', nm, ['M', 'M_sinmem'])
    print('A %s si M_sinmem contara como brazo con motor: %-15s delta=%+.4f ic=[%+.4f,%+.4f] con=%s(%.4f) sin=%s(%.4f)' % (
        k, v['v_mc'], v['delta'], v['mc'][0], v['mc'][1], v['bm'], v['vm'], v['bn'], v['vn']))
for k in R:
    v = veredicto(k, 'B', NM['B'], ['M_estado'])
    print('B %s si solo cuenta M_estado (sin el M_pred degenerado): %-15s delta=%+.4f ic=[%+.4f,%+.4f] sin=%s(%.4f) | M_estado AUC %.4f TPR0 %.4f' % (
        k, v['v_mc'], v['delta'], v['mc'][0], v['mc'][1], v['bn'], v['vn'], v['vm'], float(np.mean(R[k]['B']['tpr0']['M_estado']))))
for k in R:
    a = np.array(R[k]['B']['semillas']['M_pred']); b = np.array(R[k]['B']['semillas']['M_pred_sinmem'])
    lam = [v for x, v in R[k]['B']['control']['lambdas'].items()]
    print('B %s M_pred contra su ablacion: diferencia maxima %.2e | lambda en el tope (100) en %d de %d ajustes' % (
        k, float(np.abs(a - b).max()), sum(1 for x in lam if x == 100.0), len(lam)))

print()
print('== 4. LO QUE EL BANCO MIDIO Y NADIE LEYO: el umbral aprendido en la carga de entrenamiento, usado en la otra')
print('   (fpr = falsas alarmas sobre el normal de la carga de prueba; tpr = fallas detectadas; media de los 6 pares)')
for k in R:
    B = R[k]['B']
    print('  %s  %s' % (k, '  '.join('%s fpr %.3f tpr %.3f' % (b, float(np.mean(B['fpr_umbral'][b])), float(np.mean(B['tpr_umbral'][b])))
                                    for b in ['R', 'R_ema', 'L_pred', 'M_estado', 'M_pred'])))
k = list(R)[0]
for b in ['R', 'R_ema', 'M_estado']:
    print('  %s %-9s fpr por par: %s' % (k, b, ' '.join('%.3f' % x for x in R[k]['B']['fpr_umbral'][b])))
    print('  %s %-9s tpr por par: %s' % (k, b, ' '.join('%.3f' % x for x in R[k]['B']['tpr_umbral'][b])))

print()
print('== 5. dispersion entre las 10 semillas del motor (desvio estandar de M por par, K0)')
for modo, b in (('A', 'M'), ('A', 'M_sinmem'), ('B', 'M_estado')):
    s = [float(np.std(v)) for v in R[k][modo]['semillas'][b]]
    print('  %s %-9s %s' % (modo, b, ' '.join('%.4f' % x for x in s)))
print('   lambdas del modo A para L: %s' % json.dumps(dict((x, v) for x, v in R[k]['A']['control']['lambdas'].items() if x.startswith('L_'))))
print()
print('== 6. CONTROLES recalculados desde los valores crudos de K0 (umbrales del sello)')
k0 = R['K0']
cA, cB = k0['A']['control'], k0['B']['control']
mc_ = dict((b, float(np.mean(v))) for b, v in cA['misma_carga'].items())
print('  C2 A misma carga, por brazo (umbral 0.95): %s' % ' '.join('%s=%.4f' % (b, mc_[b]) for b in sorted(mc_)))
print('  C2 B misma carga R (umbral 0.99): %.4f' % float(np.mean(cB['misma_carga']['R'])))
eb = dict((b, float(np.mean(v))) for b, v in cA['etiquetas_barajadas'].items())
print('  C3 A etiquetas barajadas (tope 0.20; azar 0.10): %s' % ' '.join('%s=%.4f' % (b, eb[b]) for b in sorted(eb)))
nn = dict((b, float(np.mean(v))) for b, v in cB['normal_vs_normal'].items())
print('  C3 B normal contra normal (banda 0.25 a 0.75): %s' % ' '.join('%s=%.4f' % (b, nn[b]) for b in sorted(nn)))
print('  C5 dif relativa max A/B y desacuerdo: %s' % ' '.join('%s: %.2e / %.2e / %.4f' % (k, R[k]['A']['control']['c5_dif_max'], R[k]['B']['control']['c5_dif_max'], R[k]['A']['control']['c5_desacuerdo']) for k in R))
print('  C6 dif media |H - H_ablacion|: %s' % ' '.join('%s: sinmem %.5f baraj %.5f' % (k, R[k]['A']['control']['dif_M_sinmem'], R[k]['A']['control']['dif_M_baraj']) for k in R))
m = j.get('meta', {})
print('  meta: %s' % json.dumps(m))
print('FIN_AUD1')
