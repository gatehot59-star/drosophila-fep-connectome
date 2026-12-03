#!/usr/bin/env python3
# aud3.py : EXPLORATORIO del auditor, NO SELLADO. Tres preguntas que el banco no contesto:
#  (1) cuan lejos queda el rodamiento SANO de otra carga respecto del umbral aprendido (escala de puntajes);
#  (2) si aprender lo sano en DOS cargas y probar en la tercera baja las falsas alarmas (regla simple, K0);
#  (3) cuanto cambia el brazo M entre las 10 semillas del banco (loteria de pesos al azar).
# uso: aud3.py DIR_DATOS resultados.json
import json, math, os, sys
import numpy as np
import scipy.io as sio
import scipy.signal as sg

D = sys.argv[1]
J = json.load(open(sys.argv[2]))
ARCH = {0: [98, 99, 100], 1: [110, 111, 112], 2: [123, 124, 125], 3: [136, 137, 138], 4: [175, 176, 177],
        5: [190, 191, 192], 6: [202, 203, 204], 7: [214, 215, 217], 8: [227, 228, 229], 9: [239, 240, 241]}
TODOS = [ARCH[c][l] for c in range(10) for l in range(3)]
NV, VENT = 93, 1024
ALFA = 1.0 / (1.0 + math.exp(2.0))


def senal(n):
    x = sio.loadmat(os.path.join(D, '%d.mat' % n))['X%03d_DE_time' % n].ravel().astype(np.float64)
    y = sg.lfilter(sg.firwin(255, 5500.0, window='hamming', fs=48000.0), [1.0], x)[254:][::4][:NV * VENT]
    return y - y.mean()


def rasgos(x):
    X = x.reshape(NV, VENT) * sg.get_window('hann', VENT, fftbins=False)
    S = np.abs(np.fft.rfft(X, axis=1)) ** 2
    return np.log10(np.stack([S[:, g].sum(axis=1) for g in np.array_split(np.arange(1, 427), 36)], axis=1) + 1e-12)


def suav(Z):
    E = Z.copy()
    for t in range(1, len(Z)):
        E[t] = (1 - ALFA) * E[t - 1] + ALFA * Z[t]
    return E


F = {n: rasgos(senal(n)) for n in TODOS}

print('== 1. escala de puntajes de la regla R en K0 (aprende lo sano en una carga; umbral = maximo sobre ese registro)')
for A in range(3):
    n0 = ARCH[0][A]
    mu, sd = F[n0].mean(axis=0), np.maximum(F[n0].std(axis=0), 1e-3)
    sc = {n: (((F[n] - mu) / sd) ** 2).mean(axis=1)[1:] for n in TODOS}
    u = sc[n0].max()
    otros = np.concatenate([sc[ARCH[0][B]] for B in range(3) if B != A])
    fallas = np.concatenate([sc[ARCH[c][B]] for c in range(1, 10) for B in range(3) if B != A])
    print('  carga %d HP: umbral %.2f | sano de las otras cargas: min %.2f mediana %.2f max %.2f | fallas de las otras cargas: min %.1f mediana %.1f | desvio medio del sano entre ventanas (log10): %.4f' % (
        A + 1, u, otros.min(), np.median(otros), otros.max(), fallas.min(), np.median(fallas), float(F[n0].std(axis=0).mean())))
    print('             corrimiento medio del perfil sano al cambiar de carga (log10 de energia por banda): %s' % ' '.join(
        '%dHP %.3f' % (B + 1, float(np.abs(F[ARCH[0][B]].mean(axis=0) - mu).mean())) for B in range(3) if B != A))

print('== 2. aprender lo sano en DOS cargas y probar en la tercera (K0, sin motor)')
for C in range(3):
    tr = [ARCH[0][B] for B in range(3) if B != C]
    X = np.concatenate([F[n] for n in tr])
    mu, sd = X.mean(axis=0), np.maximum(X.std(axis=0), 1e-3)
    sc = {n: (((F[n] - mu) / sd) ** 2).mean(axis=1)[1:] for n in TODOS}
    u = max(sc[n].max() for n in tr)
    neg = sc[ARCH[0][C]]
    pos = np.concatenate([sc[ARCH[c][C]] for c in range(1, 10)])
    E = {n: suav((F[n] - mu) / sd) for n in TODOS}
    Xe = np.concatenate([E[n] for n in tr])
    mue, sde = Xe.mean(axis=0), np.maximum(Xe.std(axis=0), 1e-3)
    se = {n: (((E[n] - mue) / sde) ** 2).mean(axis=1)[1:] for n in TODOS}
    ue = max(se[n].max() for n in tr)
    print('  prueba en %d HP: R   falsas alarmas %.3f, fallas detectadas %.3f (umbral %.2f; sano de prueba mediana %.2f max %.2f; falla minima %.1f)' % (
        C + 1, float(np.mean(neg > u)), float(np.mean(pos > u)), u, np.median(neg), neg.max(), pos.min()))
    print('                  R_ema falsas alarmas %.3f, fallas detectadas %.3f' % (
        float(np.mean(se[ARCH[0][C]] > ue)), float(np.mean(np.concatenate([se[ARCH[c][C]] for c in range(1, 10)]) > ue))))

print('== 3. loteria de semillas del banco (media de los 6 pares por semilla)')
R = J['resultados']['cond']
for k, modo, b, ref in (('K0', 'A', 'M', 'L'), ('K0', 'A', 'M_sinmem', 'L'), ('K3', 'B', 'M_estado', 'R_ema'), ('K0', 'B', 'M_estado', 'R')):
    m = np.array(R[k][modo]['semillas'][b]).mean(axis=0)
    r = float(np.mean([np.mean(v) for v in R[k][modo]['semillas'][ref]]))
    print('  %s %s %-9s por semilla: %s | min %.4f max %.4f | mejor sin motor %s=%.4f | semillas a menos de 0.02: %d de %d' % (
        k, modo, b, ' '.join('%.3f' % x for x in m), m.min(), m.max(), ref, r, int((m >= r - 0.02).sum()), len(m)))
print('FIN_AUD3')
