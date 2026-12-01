#!/usr/bin/env python3
"""Recalculo independiente del eje 2 desde las semillas crudas. Auditoria 2026-11-30-01.
Lee celdas.txt (tarea brazo mse x 20). El analisis pareado es EXPLORATORIO, no esta sellado."""
import numpy as np
from scipy import stats

D = {}
for l in open('celdas.txt'):
    p = l.split()
    D[(p[0], p[1])] = np.array([float(x) for x in p[2:]])
T = ['Rec4', 'Rec10', 'Xor14', 'Xor28']
B = ['A', 'F', 'RB', 'RW', 'RS', 'LB', 'LW', 'LS']
triv = {'Rec4': 1 / 3, 'Rec10': 1 / 3, 'Xor14': 1.0, 'Xor28': 1.0}
assert all(len(v) == 20 for v in D.values()) and len(D) == 32
# valores que publico el runner (run.log), para contrastar
pub_mean = {('Rec4', 'A'): 0.00124, ('Rec4', 'RW'): 0.00081, ('Rec10', 'RS'): 0.20226, ('Xor14', 'LW'): 0.04693,
            ('Xor28', 'RW'): 0.82400, ('Xor14', 'A'): 0.10148, ('Rec4', 'F'): 0.14378}
pub_p = {('T1', 'Xor28'): 0.1383, ('T2a', 'Rec4'): 0.3259, ('T2b', 'Xor14'): 0.9305, ('T3', 'Xor14'): 0.3550,
         ('T3', 'Rec4'): 0.1820, ('T1', 'Rec10'): 0.6963}
print("== 1. medias recalculadas contra las del run.log")
for k, v in pub_mean.items():
    print(k, 'runner', v, 'mio', round(D[k].mean(), 5), 'OK' if abs(D[k].mean() - v) < 6e-6 else 'DIFIERE')
C = {'T1': ('RW', 'RB'), 'T2a': ('RW', 'RS'), 'T2b': ('LW', 'LS'), 'T3': ('LW', 'RW'), 'T4': ('A', 'F'), 'I1': ('LS', 'RS')}
print("== 2. Welch recalculado, y analisis pareado por semilla (EXPLORATORIO, no sellado)")
for c, (a, b) in C.items():
    for t in T:
        x, y = D[(t, a)], D[(t, b)]
        pw = stats.ttest_ind(x, y, equal_var=False).pvalue
        d = x - y
        pp = stats.ttest_rel(x, y).pvalue
        pwil = stats.wilcoxon(x, y).pvalue
        r = np.corrcoef(x, y)[0, 1]
        # diferencia minima detectable (80 %, alfa 0.05 bilateral): Welch con n=20 por brazo, y test pareado
        sp = np.sqrt((x.var(ddof=1) + y.var(ddof=1)) / 2)
        mde_w = (stats.t.ppf(0.975, 38) + stats.t.ppf(0.8, 38)) * sp * np.sqrt(2 / 20)
        mde_p = (stats.t.ppf(0.975, 19) + stats.t.ppf(0.8, 19)) * d.std(ddof=1) / np.sqrt(20)
        chk = ''
        if (c, t) in pub_p:
            chk = ' [runner %.4f %s]' % (pub_p[(c, t)], 'OK' if abs(pub_p[(c, t)] - pw) < 6e-5 else 'DIFIERE')
        print(f"{c:4s}{t:6s} {a}/{b} ratio={x.mean()/y.mean():.3f} welch={pw:.4f}{chk} pareado_t={pp:.4f} wilcoxon={pwil:.4f} "
              f"{a}<{b} en {int((d<0).sum())}/20 r_semilla={r:+.2f} MDE_welch={100*mde_w/y.mean():.0f}% MDE_pareado={100*mde_p/y.mean():.0f}%")
print("== 3. resolubilidad: A contra trivial, y mejor brazo contra trivial")
for t in T:
    m = {b: D[(t, b)].mean() for b in B}
    best = min(m, key=m.get)
    print(t, 'A/trivial=%.3f' % (m['A'] / triv[t]), '-> resuelta' if m['A'] <= 0.5 * triv[t] else '-> NO', '| mejor brazo', best,
          '%.3f' % (m[best] / triv[t]), '| semillas de A bajo 0.5xtrivial: %d/20' % int((D[(t, 'A')] <= 0.5 * triv[t]).sum()))
print("== 4. es A un techo? A contra cada brazo de reservorio (Welch, y cuantas semillas gana el reservorio)")
for t in T:
    for b in ['RB', 'RW', 'RS']:
        x, y = D[(t, b)], D[(t, 'A')]
        print(t, b, 'vs A ratio=%.3f' % (x.mean() / y.mean()), 'welch=%.4f' % stats.ttest_ind(x, y, equal_var=False).pvalue,
              'pareado=%.4f' % stats.ttest_rel(x, y).pvalue, 'reservorio<A en %d/20' % int((x < y).sum()))
print("== 5. cuanto de la varianza entre los 6 brazos de reservorio es de la semilla y cuanto del brazo (ANOVA de dos vias sin replica)")
for t in T:
    M = np.array([D[(t, b)] for b in ['RB', 'RW', 'RS', 'LB', 'LW', 'LS']])  # 6 x 20
    g = M.mean()
    ss_tot = ((M - g) ** 2).sum()
    ss_arm = 20 * ((M.mean(1) - g) ** 2).sum()
    ss_seed = 6 * ((M.mean(0) - g) ** 2).sum()
    print(t, 'brazo=%.1f%%' % (100 * ss_arm / ss_tot), 'semilla=%.1f%%' % (100 * ss_seed / ss_tot),
          'residuo=%.1f%%' % (100 * (ss_tot - ss_arm - ss_seed) / ss_tot))
print("== 6. Rec10: mesetas")
allr = np.concatenate([D[('Rec10', b)] for b in ['RB', 'RW', 'RS', 'LB', 'LW', 'LS']])
h, e = np.histogram(allr, bins=np.arange(0.175, 0.295, 0.005))
for i in range(len(h)):
    if h[i]:
        print('  %.3f-%.3f %s' % (e[i], e[i + 1], '#' * h[i]))
