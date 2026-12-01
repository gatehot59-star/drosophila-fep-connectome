#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
banco.py : fase 0 del detector de fallas que aprende en el chip (H1).

Mide, sobre 30 registros publicos de rodamientos de CWRU (48 kHz, lado motor, canal DE,
cargas de 1 a 3 HP, 10 clases), si el motor DBC3 en C con pesos fijos y solo la lectura entrenada
(sin gradiente) iguala o supera a metodos sin motor del mismo presupuesto de memoria. Todos los
registros pasan por el mismo diezmado de 48 a 12 kHz.

  modo A : diagnostico de 10 clases, entrenar en una carga y probar en otra (6 pares).
  modo B : una sola clase (el producto): aprender "normal" en una carga y detectar fallas en otra.

Todo lo que decide el veredicto esta en PARAM y en veredicto_modo(); el criterio se sello antes
de correr (SELLO-DETECTOR-F0.md). Compatible con Python 3.7 y numpy 1.16 (la portatil) y con
Python 3.12 y numpy 2.x (Actions). scikit-learn solo hace falta para los brazos N.

uso:
  banco.py --prueba --motor ./arnes                      autoprueba con datos sinteticos y mutantes
  banco.py --datos DIR --motor ./arnes --solo-carga      carga y rasgos, sin medir nada
  banco.py --datos DIR --motor ./arnes --out res.json    la medicion
"""
from __future__ import print_function

import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from collections import OrderedDict

import numpy as np
import scipy
import scipy.io as sio
from scipy.stats import rankdata

PARAM = OrderedDict([
    ('FS', 12000), ('VENT', 1024), ('NV', 93), ('NB', 36),
    ('ALPHA', 1.0 / (1.0 + math.exp(2.0))),      # sigmoide(-2), la misma constante nominal del motor
    ('B_TAU', -2.0), ('LN_GAMMA', 0.06), ('CLIP_MOTOR', 8.0),
    ('LAMBDAS', [1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0, 10.0, 100.0]),
    ('MLP_OCULTAS', 146), ('MLP_ITER', 400), ('MLP_ALPHA', 1e-4),
    ('SEMILLAS', 10),
    ('RUIDO', OrderedDict([('K0', 0.0), ('K1', 1.0), ('K2', 4.0), ('K3', 16.0)])),
    ('BOOT', 10000), ('BOOT_SEMILLA', 20261130),
    ('MARGEN', 0.02),
    ('TECHO_A', 0.98), ('TECHO_B', 0.995),
    ('RESOL_A', 0.70), ('RESOL_B', 0.80),
    ('PISO_A', 0.90), ('PISO_B_AUC', 0.95), ('PISO_B_TPR', 0.90),
    ('C2_A', 0.95), ('C2_B', 0.99), ('C3_A', 0.20), ('C3B_LO', 0.25), ('C3B_HI', 0.75),
    ('TOL_C', 1e-3),
    ('FIR_TAPS', 255), ('FIR_CORTE_HZ', 5500.0), ('BIN_MAX', 426),
    ('BANDAS_SENSOR', [12, 4, 2]),
    ('MD5_CABECERA', '6199c45246ad48e2ff4261654f705069'),
])

NOMBRES = ['normal', 'IR007', 'B007', 'OR007', 'IR014', 'B014', 'OR014', 'IR021', 'B021', 'OR021']
# clase -> archivos de 48 kHz lado motor para 1, 2 y 3 HP (tabla oficial de CWRU). La carga 0 queda
# afuera: su registro de IR014 (174.mat) trae 63.788 muestras bajo otra clave (X173).
ARCH = OrderedDict([
    (0, [98, 99, 100]), (1, [110, 111, 112]), (2, [123, 124, 125]), (3, [136, 137, 138]),
    (4, [175, 176, 177]), (5, [190, 191, 192]), (6, [202, 203, 204]), (7, [214, 215, 217]),
    (8, [227, 228, 229]), (9, [239, 240, 241]),
])
NC = 3                                                               # cargas: indice 0, 1, 2 = 1, 2, 3 HP
MIT = PARAM['NV'] // 2                                               # corte del control de misma carga
ORDEN = [ARCH[c][l] for c in range(10) for l in range(NC)]           # 30 archivos, orden fijo
CLASE = dict((ARCH[c][l], c) for c in range(10) for l in range(NC))
CARGA = dict((ARCH[c][l], l) for c in range(10) for l in range(NC))
PARES = [(a, b) for a in range(NC) for b in range(NC) if a != b]     # 6 pares entrenar -> probar
NM_A = ['R', 'R_ema', 'L', 'L_ema', 'N', 'N_ema']
MO_A = ['M']
ABL_A = ['M_sinmem', 'M_baraj']
NM_B = ['R', 'R_ema', 'L_pred']
MO_B = ['M_estado', 'M_pred']
ABL_B = ['M_estado_sinmem', 'M_pred_sinmem']
PESOS_ORDEN = [('W_r1', (36, 36)), ('b_r1', (36,)), ('W_r2', (36, 36)), ('b_r2', (36,)),
               ('W_enc', (20, 36)), ('b_enc', (20,)), ('W_in', (20, 20)), ('W_res', (20, 20)),
               ('W_tau', (20, 40)), ('b_tau', (20,)), ('ln_gamma', (20,)), ('ln_beta', (20,)),
               ('W_gate', (20, 56)), ('b_gate', (20,)), ('W_head', (12, 56)), ('b_head', (12,))]
MUT = {'nombre': None}      # mutante activo en la autoprueba


def md5_archivo(ruta):
    h = hashlib.md5()
    with open(ruta, 'rb') as f:
        for trozo in iter(lambda: f.read(1 << 20), b''):
            h.update(trozo)
    return h.hexdigest()


# ----------------------------------------------------------------------------------------------
# datos y rasgos
# ----------------------------------------------------------------------------------------------
def fir_pasabajos():
    n = PARAM['FIR_TAPS']
    fc = PARAM['FIR_CORTE_HZ'] / 48000.0
    k = np.arange(n) - (n - 1) / 2.0
    h = 2.0 * fc * np.sinc(2.0 * fc * k) * np.hamming(n)
    return h / h.sum()


def cargar_senal(dirdatos, n):
    """Canal DE del archivo n, diezmado de 48 a 12 kHz, sin media, exactamente NV*VENT muestras."""
    m = sio.loadmat(os.path.join(dirdatos, '%d.mat' % n))
    clave = 'X%03d_DE_time' % n
    if clave not in m:
        raise SystemExit('ERROR falta la clave %s en %d.mat' % (clave, n))
    x = np.asarray(m[clave], dtype=np.float64).ravel()
    need = PARAM['NV'] * PARAM['VENT']
    taps = PARAM['FIR_TAPS']
    if len(x) < 4 * need + taps - 1:
        raise SystemExit('ERROR %d.mat es corto: %d muestras' % (n, len(x)))
    x = np.convolve(x[:4 * need + taps - 1], fir_pasabajos(), mode='valid')[::4]
    assert len(x) == need
    return x - x.mean()


def rasgos(x):
    """93 ventanas de 1.024 muestras, Hann, 36 bandas de energia en log10 (bins 1 a 426,
    de 11,7 Hz a 4.992 Hz: por debajo del corte del diezmado)."""
    nv, vent, nb = PARAM['NV'], PARAM['VENT'], PARAM['NB']
    X = x.reshape(nv, vent) * np.hanning(vent)
    S = np.abs(np.fft.rfft(X, axis=1)) ** 2
    grupos = np.array_split(np.arange(1, PARAM['BIN_MAX'] + 1), nb)
    E = np.stack([S[:, g].sum(axis=1) for g in grupos], axis=1)
    return np.log10(E + 1e-12)


def rasgos_por_condicion(senales, conds):
    """dict cond -> dict archivo -> (93, 36). El ruido es blanco y de nivel absoluto fijo:
    un multiplo del valor eficaz del registro normal de 1 HP (98.mat) ya diezmado."""
    ref = float(np.sqrt(np.mean(senales[98] ** 2)))
    F = OrderedDict()
    for ik, k in enumerate(PARAM['RUIDO']):
        if k not in conds:
            continue
        sigma = PARAM['RUIDO'][k] * ref
        F[k] = OrderedDict()
        for n in ORDEN:
            x = senales[n]
            if sigma > 0.0:
                rs = np.random.RandomState(900000 + 1000 * ik + n)
                x = x + sigma * rs.standard_normal(len(x))
            F[k][n] = rasgos(x)
    return F, ref


def ema(Z, a):
    E = np.empty_like(Z)
    E[0] = Z[0]
    for t in range(1, len(Z)):
        E[t] = (1.0 - a) * E[t - 1] + a * Z[t]
    return E


# ----------------------------------------------------------------------------------------------
# lecturas sin gradiente y metricas
# ----------------------------------------------------------------------------------------------
def ridge_loo(X, Y, lams):
    """Ridge con ordenada; lambda por validacion dejando uno afuera (formula cerrada).
    Devuelve W (k x d), b (k), lambda elegido y los residuos dejando uno afuera (n x k)."""
    X = np.asarray(X, dtype=np.float64)
    Y = np.asarray(Y, dtype=np.float64)
    n = X.shape[0]
    mx = X.mean(axis=0)
    my = Y.mean(axis=0)
    Xc = X - mx
    Yc = Y - my
    U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
    UtY = U.T.dot(Yc)
    mejor = None
    for lam in lams:
        f = s * s / (s * s + lam)
        Yhat = (U * f).dot(UtY)
        h = (U * U).dot(f) + 1.0 / n
        res = (Yc - Yhat) / np.maximum(1.0 - h, 1e-6)[:, None]
        mse = float(np.mean(res * res))
        if mejor is None or mse < mejor[0]:
            mejor = (mse, lam, res)
    mse, lam, res = mejor
    W = (Vt.T * (s / (s * s + lam))).dot(UtY)        # d x k
    b = my - mx.dot(W)
    return W.T.copy(), b, lam, res


def un_caliente(y, c):
    Y = np.zeros((len(y), c))
    Y[np.arange(len(y)), y] = 1.0
    return Y


def centroide_fit(X, y, c):
    mu = np.stack([X[y == k].mean(axis=0) for k in range(c)])
    v = np.mean(np.stack([X[y == k].var(axis=0) for k in range(c)]), axis=0)
    return mu, np.maximum(v, 1e-6)


def centroide_pred(X, mu, v):
    d = (((X[:, None, :] - mu[None, :, :]) ** 2) / v[None, None, :]).sum(axis=2)
    return d.argmin(axis=1)


def exactitud_balanceada(y, p, c):
    r = []
    for k in range(c):
        m = (y == k)
        if m.any():
            r.append(float(np.mean(p[m] == k)))
    return float(np.mean(r))


def auc(neg, pos):
    """Area bajo la curva ROC = P(puntaje falla > puntaje normal), con empates a 0,5."""
    neg = np.asarray(neg, dtype=np.float64)
    pos = np.asarray(pos, dtype=np.float64)
    r = rankdata(np.concatenate([neg, pos]))
    rp = r[len(neg):].sum()
    return float((rp - len(pos) * (len(pos) + 1) / 2.0) / (len(pos) * len(neg)))


def tpr_sin_falsas(neg, pos):
    return float(np.mean(np.asarray(pos) > np.max(neg)))


def estandarizar(X, piso):
    mu = X.mean(axis=0)
    s = np.maximum(X.std(axis=0), piso)
    return mu, s


def mlp_fit_pred(Xtr, ytr, Xte, semilla):
    import warnings
    from sklearn.neural_network import MLPClassifier
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        m = MLPClassifier(hidden_layer_sizes=(PARAM['MLP_OCULTAS'],), alpha=PARAM['MLP_ALPHA'],
                          max_iter=PARAM['MLP_ITER'], random_state=semilla)
        m.fit(Xtr, ytr)
    return m.predict(Xte)


# ----------------------------------------------------------------------------------------------
# el motor: pesos congelados, arnes en C y referencia independiente en numpy
# ----------------------------------------------------------------------------------------------
def pesos_motor(semilla):
    rs = np.random.RandomState(semilla)
    W = OrderedDict()
    for nombre, forma in PESOS_ORDEN:
        if nombre.startswith('W_') and nombre != 'W_head':
            a = 1.0 / math.sqrt(forma[1])
            W[nombre] = rs.uniform(-a, a, size=forma).astype(np.float32)
        elif nombre == 'b_tau':
            W[nombre] = np.full(forma, PARAM['B_TAU'], dtype=np.float32)
        elif nombre == 'ln_gamma':
            W[nombre] = np.full(forma, PARAM['LN_GAMMA'], dtype=np.float32)
        else:
            W[nombre] = np.zeros(forma, dtype=np.float32)
    return W


def serializar_pesos(W):
    orden = list(PESOS_ORDEN)
    if MUT['nombre'] == 'pesos':                      # mutante: W_in y W_res cruzados en el archivo
        i = [n for n, _ in orden].index('W_in')
        orden[i], orden[i + 1] = orden[i + 1], orden[i]
    b = b''.join(np.ascontiguousarray(W[n], dtype='<f4').tobytes() for n, _ in orden)
    assert len(b) == 6888 * 4
    return b


class Motor(object):
    def __init__(self, binario, tmp):
        self.binario = os.path.abspath(binario)
        self.tmp = tmp
        self.llamadas = 0
        self.pasos = 0

    def correr(self, W, Z, reset):
        Z = np.ascontiguousarray(Z, dtype='<f4')
        T = Z.shape[0]
        r = np.ascontiguousarray(reset, dtype=np.uint8)
        assert Z.shape == (T, 36) and r.shape == (T,)
        rp = os.path.join(self.tmp, 'pesos.bin')
        re_ = os.path.join(self.tmp, 'entrada.bin')
        rr = os.path.join(self.tmp, 'reset.bin')
        rsal = os.path.join(self.tmp, 'salida.bin')
        with open(rp, 'wb') as f:
            f.write(serializar_pesos(W))
        with open(re_, 'wb') as f:
            f.write(Z.tobytes())
        with open(rr, 'wb') as f:
            f.write(r.tobytes())
        if os.path.exists(rsal):
            os.remove(rsal)
        p = subprocess.run([self.binario, rp, re_, rr, rsal], stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE)
        if p.returncode != 0:
            raise SystemExit('ERROR el arnes devolvio %d: %s' % (p.returncode,
                                                                 p.stderr.decode('utf-8', 'replace')))
        sal = np.fromfile(rsal, dtype='<f4')
        if sal.size != T * 32:
            raise SystemExit('ERROR salida.bin tiene %d valores y no %d' % (sal.size, T * 32))
        sal = sal.reshape(T, 32)
        self.llamadas += 1
        self.pasos += T
        return sal[:, :12].copy(), sal[:, 12:].copy()

    def extraer(self, W, Z, reset):
        """Entrada de la cabeza (56 valores por paso) con la cabecera sin tocar: 5 pasadas en
        las que W_head es una matriz de seleccion; la cabeza no afecta la dinamica."""
        T = Z.shape[0]
        H = np.zeros((T, 56), dtype=np.float32)
        hm = None
        corr = 1 if MUT['nombre'] == 'cabeza' else 0   # mutante: seleccion corrida una columna
        for p in range(5):
            Wp = OrderedDict(W)
            cab = np.zeros((12, 56), dtype=np.float32)
            cols = []
            for j in range(12):
                c = 12 * p + j
                if c < 56:
                    cab[j, (c + corr) % 56] = 1.0
                    cols.append((j, c))
            Wp['W_head'] = cab
            Wp['b_head'] = np.zeros(12, dtype=np.float32)
            lg, hm = self.correr(Wp, Z, reset)
            for j, c in cols:
                H[:, c] = lg[:, j]
        return H, hm

    def con_cabeza(self, W, Wc, bc, Z, reset):
        """Corre el motor con una lectura entrenada cargada en W_head y b_head."""
        Wp = OrderedDict(W)
        cab = np.zeros((12, 56), dtype=np.float32)
        b = np.zeros(12, dtype=np.float32)
        k = Wc.shape[0]
        filas = list(range(k))
        if MUT['nombre'] == 'cabeza_c' and k > 1:      # mutante: dos filas de la lectura cruzadas
            filas[0], filas[1] = filas[1], filas[0]
        cab[:k] = np.asarray(Wc, dtype=np.float32)[filas]
        b[:k] = np.asarray(bc, dtype=np.float32)
        Wp['W_head'] = cab
        Wp['b_head'] = b
        lg, _ = self.correr(Wp, Z, reset)
        return lg[:, :k]


def _sig(x):
    return (1.0 / (1.0 + np.exp(-x.astype(np.float64)))).astype(np.float32)


def motor_referencia(W, Z, reset):
    """Reimplementacion independiente en numpy de las ecuaciones del paso (float32)."""
    T = Z.shape[0]
    lg = np.zeros((T, 12), dtype=np.float32)
    hms = np.zeros((T, 20), dtype=np.float32)
    H = np.zeros((T, 56), dtype=np.float32)
    hm = np.zeros(20, dtype=np.float32)
    for t in range(T):
        if reset[t]:
            hm = np.zeros(20, dtype=np.float32)
        x = Z[t].astype(np.float32)
        tt = np.tanh(W['W_r1'].dot(x) + W['b_r1'])
        r = np.tanh(W['W_r2'].dot(tt) + W['b_r2'])
        e = W['W_enc'].dot(x) + W['b_enc']
        e = e * _sig(np.float32(1.702) * e)
        tau = _sig(W['W_tau'].dot(np.concatenate([e, hm])) + W['b_tau'])
        f = np.tanh(W['W_in'].dot(e) + W['W_res'].dot(hm))
        hm = (np.float32(1.0) - tau) * hm + tau * f
        med = hm.mean(dtype=np.float32)
        var = ((hm - med) ** 2).mean(dtype=np.float32)
        hm = W['ln_gamma'] * (hm - med) / np.sqrt(var + np.float32(1.0e-5)) + W['ln_beta']
        hm = hm.astype(np.float32)
        g = _sig(W['W_gate'].dot(np.concatenate([r, hm])) + W['b_gate'])
        hi = np.concatenate([r, g * hm]).astype(np.float32)
        lg[t] = W['W_head'].dot(hi) + W['b_head']
        hms[t] = hm
        H[t] = hi
    return lg, hms, H


def sonda_instrumento(motor, semilla=12345):
    """C4: (a) el arnes en C contra la referencia en numpy; (b) la entrada de la cabeza recuperada
    por seleccion reproduce los logits de una cabeza densa al azar."""
    rs = np.random.RandomState(semilla)
    W = pesos_motor(semilla)
    W['W_head'] = rs.uniform(-0.3, 0.3, size=(12, 56)).astype(np.float32)
    W['b_head'] = rs.uniform(-0.3, 0.3, size=12).astype(np.float32)
    T = 3 * PARAM['NV']
    Z = np.clip(rs.standard_normal((T, 36)) * 2.0, -8, 8).astype(np.float32)
    reset = np.zeros(T, dtype=np.uint8)
    reset[::PARAM['NV']] = 1
    lg_c, hm_c = motor.correr(W, Z, reset)
    lg_r, hm_r, H_r = motor_referencia(W, Z, reset)
    H_c, _ = motor.extraer(W, Z, reset)
    lg_h = H_c.astype(np.float64).dot(W['W_head'].astype(np.float64).T) + W['b_head']
    return OrderedDict([
        ('c_vs_numpy_logits', float(np.max(np.abs(lg_c - lg_r)))),
        ('c_vs_numpy_estado', float(np.max(np.abs(hm_c - hm_r)))),
        ('cabeza_recuperada_vs_logits', float(np.max(np.abs(lg_h - lg_c)))),
        ('cabeza_recuperada_vs_numpy', float(np.max(np.abs(H_c - H_r)))),
        ('pasos', int(T)),
    ])


# ----------------------------------------------------------------------------------------------
# secuencias: los 30 archivos en orden fijo, con reinicio del estado al empezar cada archivo
# ----------------------------------------------------------------------------------------------
def secuencia(Zd, archivos, clip):
    nv = PARAM['NV']
    Z = np.concatenate([np.clip(Zd[n], -clip, clip) for n in archivos]).astype(np.float32)
    reset = np.zeros(len(archivos) * nv, dtype=np.uint8)
    reset[::nv] = 1
    idx = dict((n, slice(i * nv, (i + 1) * nv)) for i, n in enumerate(archivos))
    return Z, reset, idx


def dif_rel(a, b):
    """Diferencia maxima entre lo que dio el motor en C y la misma cuenta hecha afuera,
    relativa a la escala de los valores (los pesos de una lectura pueden ser grandes)."""
    return float(np.max(np.abs(a - b)) / max(1.0, float(np.max(np.abs(b)))))


def _juntar(d, archivos):
    return np.concatenate([d[n] for n in archivos])


def modo_A(F, motor, semillas, con_mlp, controles=True, basico=False):
    """Diagnostico de 10 clases entre cargas. Devuelve exactitud balanceada por brazo y par."""
    nv, a, lams = PARAM['NV'], PARAM['ALPHA'], PARAM['LAMBDAS']
    yfile = dict((n, np.full(nv, CLASE[n], dtype=int)) for n in ORDEN)
    brazos = NM_A + MO_A + ABL_A
    acc = dict((b, dict((p, []) for p in PARES)) for b in brazos)
    ctl = OrderedDict([('misma_carga', dict((b, []) for b in ['R', 'R_ema', 'L', 'L_ema', 'M'])),
                       ('etiquetas_barajadas', dict((b, dict((p, []) for p in PARES)) for b in ['L', 'M'])),
                       ('c5_dif_max', 0.0), ('c5_desacuerdo', 0.0),
                       ('dif_M_sinmem', None), ('dif_M_baraj', None),
                       ('lambdas', OrderedDict())])

    def anotar(brazo, A, pred):
        for B in range(NC):
            if B == A:
                continue
            te = [ARCH[c][B] for c in range(10)]
            acc[brazo][(A, B)].append(exactitud_balanceada(_juntar(yfile, te), _juntar(pred, te), 10))

    for A in range(NC):
        tr = [ARCH[c][A] for c in range(10)]
        ytr = _juntar(yfile, tr)
        mu, s = estandarizar(_juntar(F, tr), 1e-6)
        Z = dict((n, (F[n] - mu) / s) for n in ORDEN)
        E = dict((n, ema(Z[n], a)) for n in ORDEN)
        mue, se = estandarizar(_juntar(E, tr), 1e-6)
        Es = dict((n, (E[n] - mue) / se) for n in ORDEN)
        Ytr = un_caliente(ytr, 10)

        cm, cv = centroide_fit(_juntar(Z, tr), ytr, 10)
        anotar('R', A, dict((n, centroide_pred(Z[n], cm, cv)) for n in ORDEN))
        cm, cv = centroide_fit(_juntar(Es, tr), ytr, 10)
        anotar('R_ema', A, dict((n, centroide_pred(Es[n], cm, cv)) for n in ORDEN))
        Wl, bl, lam, _ = ridge_loo(_juntar(Z, tr), Ytr, lams)
        ctl['lambdas']['L_%d' % A] = lam
        anotar('L', A, dict((n, (Z[n].dot(Wl.T) + bl).argmax(axis=1)) for n in ORDEN))
        Wl, bl, lam, _ = ridge_loo(_juntar(Es, tr), Ytr, lams)
        anotar('L_ema', A, dict((n, (Es[n].dot(Wl.T) + bl).argmax(axis=1)) for n in ORDEN))

        ysh = ytr.copy()
        if MUT['nombre'] != 'sin_barajar':
            ysh = np.random.RandomState(4242 + A).permutation(ytr)
        Ysh = un_caliente(ysh, 10)
        if controles:
            Wl, bl, _, _ = ridge_loo(_juntar(Z, tr), Ysh, lams)
            pr = dict((n, (Z[n].dot(Wl.T) + bl).argmax(axis=1)) for n in ORDEN)
            for B in range(NC):
                if B != A:
                    te = [ARCH[c][B] for c in range(10)]
                    ctl['etiquetas_barajadas']['L'][(A, B)].append(
                        exactitud_balanceada(_juntar(yfile, te), _juntar(pr, te), 10))
            # misma carga: entrenar con la primera mitad de cada registro y probar con la segunda
            m2, s2 = estandarizar(np.concatenate([F[n][:MIT] for n in tr]), 1e-6)
            Z2 = dict((n, (F[n] - m2) / s2) for n in tr)
            E2 = dict((n, ema(Z2[n], a)) for n in tr)
            me2, se2 = estandarizar(np.concatenate([E2[n][:MIT] for n in tr]), 1e-6)
            E2 = dict((n, (E2[n] - me2) / se2) for n in tr)
            y2tr = np.concatenate([yfile[n][:MIT] for n in tr])
            y2te = np.concatenate([yfile[n][MIT:] for n in tr])
            for nombre, D in (('R', Z2), ('R_ema', E2)):
                cm, cv = centroide_fit(np.concatenate([D[n][:MIT] for n in tr]), y2tr, 10)
                p2 = centroide_pred(np.concatenate([D[n][MIT:] for n in tr]), cm, cv)
                ctl['misma_carga'][nombre].append(exactitud_balanceada(y2te, p2, 10))
            for nombre, D in (('L', Z2), ('L_ema', E2)):
                Wl, bl, _, _ = ridge_loo(np.concatenate([D[n][:MIT] for n in tr]), un_caliente(y2tr, 10), lams)
                p2 = (np.concatenate([D[n][MIT:] for n in tr]).dot(Wl.T) + bl).argmax(axis=1)
                ctl['misma_carga'][nombre].append(exactitud_balanceada(y2te, p2, 10))
        if basico:
            continue

        Zseq, reset, idx = secuencia(Z, ORDEN, PARAM['CLIP_MOTOR'])
        filas_tr = np.concatenate([np.arange(idx[n].start, idx[n].stop) for n in tr])
        perm = dict((n, np.random.RandomState(1000 + n).permutation(nv)) for n in ORDEN)
        Zbar = np.concatenate([Zseq[idx[n]][perm[n]] for n in ORDEN])
        for sem in semillas:
            if con_mlp:
                p = mlp_fit_pred(_juntar(Z, tr), ytr, _juntar(Z, ORDEN), sem)
                anotar('N', A, dict((n, p[idx[n]]) for n in ORDEN))
                p = mlp_fit_pred(_juntar(Es, tr), ytr, _juntar(Es, ORDEN), sem)
                anotar('N_ema', A, dict((n, p[idx[n]]) for n in ORDEN))
            W = pesos_motor(sem)
            H, _ = motor.extraer(W, Zseq, reset)
            H64 = H.astype(np.float64)
            Wm, bm, lam, _ = ridge_loo(H64[filas_tr], Ytr, lams)
            ctl['lambdas']['M_%d_%d' % (A, sem)] = lam
            lgc = motor.con_cabeza(W, Wm, bm, Zseq, reset)
            lgp = H64.dot(np.asarray(Wm, dtype=np.float32).astype(np.float64).T) + np.asarray(bm, dtype=np.float32)
            ctl['c5_dif_max'] = max(ctl['c5_dif_max'], dif_rel(lgc, lgp))
            pc = lgc.argmax(axis=1)
            ctl['c5_desacuerdo'] = max(ctl['c5_desacuerdo'], float(np.mean(pc != lgp.argmax(axis=1))))
            anotar('M', A, dict((n, pc[idx[n]]) for n in ORDEN))
            # ablacion 1: sin memoria (el estado se reinicia en cada paso)
            Hs, _ = motor.extraer(W, Zseq, np.ones_like(reset))
            Hs64 = Hs.astype(np.float64)
            Ws, bs, _, _ = ridge_loo(Hs64[filas_tr], Ytr, lams)
            ps = (Hs64.dot(Ws.T) + bs).argmax(axis=1)
            anotar('M_sinmem', A, dict((n, ps[idx[n]]) for n in ORDEN))
            # ablacion 2: mismo motor con el orden de las ventanas barajado dentro de cada archivo
            Hb, _ = motor.extraer(W, Zbar, reset)
            Hb64 = Hb.astype(np.float64)
            Wb, bb, _, _ = ridge_loo(Hb64[filas_tr], Ytr, lams)
            pb = (Hb64.dot(Wb.T) + bb).argmax(axis=1)
            anotar('M_baraj', A, dict((n, pb[idx[n]]) for n in ORDEN))
            if ctl['dif_M_sinmem'] is None:
                ctl['dif_M_sinmem'] = float(np.mean(np.abs(H64 - Hs64)))
                Hb_orden = np.concatenate([Hb64[idx[n]][np.argsort(perm[n])] for n in ORDEN])
                ctl['dif_M_baraj'] = float(np.mean(np.abs(H64 - Hb_orden)))
            if controles:
                Wx, bx, _, _ = ridge_loo(H64[filas_tr], Ysh, lams)
                px = (H64.dot(Wx.T) + bx).argmax(axis=1)
                prx = dict((n, px[idx[n]]) for n in ORDEN)
                for B in range(NC):
                    if B != A:
                        te = [ARCH[c][B] for c in range(10)]
                        ctl['etiquetas_barajadas']['M'][(A, B)].append(
                            exactitud_balanceada(_juntar(yfile, te), _juntar(prx, te), 10))
                Z2seq, r2, i2 = secuencia(Z2, tr, PARAM['CLIP_MOTOR'])
                H2, _ = motor.extraer(W, Z2seq, r2)
                H2 = H2.astype(np.float64)
                f_tr = np.concatenate([np.arange(i2[n].start, i2[n].start + MIT) for n in tr])
                f_te = np.concatenate([np.arange(i2[n].start + MIT, i2[n].stop) for n in tr])
                W2, b2, _, _ = ridge_loo(H2[f_tr], un_caliente(y2tr, 10), lams)
                p2 = (H2[f_te].dot(W2.T) + b2).argmax(axis=1)
                ctl['misma_carga']['M'].append(exactitud_balanceada(y2te, p2, 10))
    return acc, ctl


def modo_B(F, motor, semillas, controles=True, basico=False):
    """Una sola clase: aprender 'normal' en una carga y detectar fallas en otra."""
    nv, a, lams = PARAM['NV'], PARAM['ALPHA'], PARAM['LAMBDAS']
    nb = F[ORDEN[0]].shape[1]
    brazos = NM_B + MO_B + ABL_B
    met = dict((b, dict((p, OrderedDict([('auc', []), ('tpr0', []), ('auc_clase', []),
                                         ('fpr_umbral', []), ('tpr_umbral', [])])) for p in PARES))
               for b in brazos)
    ctl = OrderedDict([('misma_carga', dict((b, []) for b in ['R'])),
                       ('normal_vs_normal', dict((b, dict((p, []) for p in PARES)) for b in ['R', 'M_pred'])),
                       ('c5_dif_max', 0.0), ('lambdas', OrderedDict())])

    def anotar(brazo, A, sc, n0):
        umbral = float(np.max(sc[n0]))
        for B in range(NC):
            if B == A:
                continue
            neg = sc[ARCH[0][B]]
            pos = np.concatenate([sc[ARCH[c][B]] for c in range(1, 10)])
            m = met[brazo][(A, B)]
            m['auc'].append(auc(neg, pos))
            m['tpr0'].append(tpr_sin_falsas(neg, pos))
            m['auc_clase'].append([auc(neg, sc[ARCH[c][B]]) for c in range(1, 10)])
            m['fpr_umbral'].append(float(np.mean(neg > umbral)))
            m['tpr_umbral'].append(float(np.mean(pos > umbral)))
            if brazo in ctl['normal_vs_normal'] and controles:
                ctl['normal_vs_normal'][brazo][(A, B)].append(auc(neg[:MIT], neg[MIT:]))

    for A in range(NC):
        n0 = ARCH[0][A]
        mu0, s0 = estandarizar(F[n0], 1e-3)
        Z = dict((n, (F[n] - mu0) / s0) for n in ORDEN)
        anotar('R', A, dict((n, (Z[n] ** 2).mean(axis=1)[1:]) for n in ORDEN), n0)
        E = dict((n, ema(Z[n], a)) for n in ORDEN)
        mue, se = estandarizar(E[n0], 1e-3)
        anotar('R_ema', A, dict((n, (((E[n] - mue) / se) ** 2).mean(axis=1)[1:]) for n in ORDEN), n0)
        if controles:
            m2, s2 = estandarizar(F[n0][:MIT], 1e-3)
            neg = (((F[n0][MIT + 1:] - m2) / s2) ** 2).mean(axis=1)
            pos = np.concatenate([(((F[ARCH[c][A]][MIT + 1:] - m2) / s2) ** 2).mean(axis=1) for c in range(1, 10)])
            ctl['misma_carga']['R'].append(auc(neg, pos))
        if basico:
            continue
        Cg = dict((n, Z[n].reshape(nv, 12, nb // 12).mean(axis=2)) for n in ORDEN)
        Wl, bl, lam, res = ridge_loo(Z[n0][:-1], Cg[n0][1:], lams)
        ctl['lambdas']['L_pred_%d' % A] = lam
        sig = np.maximum(np.sqrt(np.mean(res * res, axis=0)), 1e-3)
        anotar('L_pred', A, dict((n, (((Cg[n][1:] - (Z[n][:-1].dot(Wl.T) + bl)) / sig) ** 2).mean(axis=1))
                                 for n in ORDEN), n0)

        Zseq, reset, idx = secuencia(Z, ORDEN, PARAM['CLIP_MOTOR'])
        for sem in semillas:
            W = pesos_motor(sem)
            for sufijo, rst in (('', reset), ('_sinmem', np.ones_like(reset))):
                H, _ = motor.extraer(W, Zseq, rst)
                H = H.astype(np.float64)
                Hd = dict((n, H[idx[n]]) for n in ORDEN)
                muh, sh = estandarizar(Hd[n0][1:], 1e-3)
                anotar('M_estado' + sufijo, A,
                       dict((n, (((Hd[n][1:] - muh) / sh) ** 2).mean(axis=1)) for n in ORDEN), n0)
                Wm, bm, lam, res = ridge_loo(Hd[n0][:-1], Cg[n0][1:], lams)
                sig = np.maximum(np.sqrt(np.mean(res * res, axis=0)), 1e-3)
                pred = H.dot(np.asarray(Wm, dtype=np.float32).astype(np.float64).T) + np.asarray(bm, dtype=np.float32)
                if sufijo == '':
                    ctl['lambdas']['M_pred_%d_%d' % (A, sem)] = lam
                    lgc = motor.con_cabeza(W, Wm, bm, Zseq, rst)
                    ctl['c5_dif_max'] = max(ctl['c5_dif_max'], dif_rel(lgc, pred))
                    pred = lgc.astype(np.float64)
                anotar('M_pred' + sufijo, A,
                       dict((n, (((Cg[n][1:] - pred[idx[n]][:-1]) / sig) ** 2).mean(axis=1)) for n in ORDEN), n0)
    return met, ctl


# ----------------------------------------------------------------------------------------------
# veredicto: todo lo que decide esta aca
# ----------------------------------------------------------------------------------------------
def veredicto_modo(nm, mo, techo, resol):
    """nm y mo: dict brazo -> un valor por par (ya promediado entre semillas).
    Delta = mejor brazo con motor menos mejor brazo sin motor; IC 95 % por bootstrap sobre los
    pares, con la eleccion del mejor de cada lado repetida dentro de cada remuestreo."""
    margen = PARAM['MARGEN']
    an = np.array([nm[b] for b in sorted(nm)], dtype=np.float64)
    am = np.array([mo[b] for b in sorted(mo)], dtype=np.float64)
    mejor_nm = float(an.mean(axis=1).max())
    mejor_mo = float(am.mean(axis=1).max())
    idx = np.random.RandomState(PARAM['BOOT_SEMILLA']).randint(0, an.shape[1], size=(PARAM['BOOT'], an.shape[1]))
    d = am[:, idx].mean(axis=2).max(axis=0) - an[:, idx].mean(axis=2).max(axis=0)
    lo, hi = [float(v) for v in np.percentile(d, [2.5, 97.5])]
    en_techo = bool(mejor_nm >= techo)
    resoluble = bool(max(mejor_nm, mejor_mo) >= resol)
    if lo > margen:
        v = 'SUPERA'
    elif hi < -margen:
        v = 'NO_IGUALA'
    elif lo >= -margen and hi <= margen:
        v = 'IGUALA_EN_TECHO' if en_techo else 'IGUALA'
    else:
        v = 'SIN_DECIDIR'
    return OrderedDict([
        ('veredicto', v), ('delta', mejor_mo - mejor_nm), ('ic95', [lo, hi]),
        ('mejor_sin_motor', sorted(nm)[int(an.mean(axis=1).argmax())]), ('valor_sin_motor', mejor_nm),
        ('mejor_con_motor', sorted(mo)[int(am.mean(axis=1).argmax())]), ('valor_con_motor', mejor_mo),
        ('en_techo', en_techo), ('resoluble', resoluble),
    ])


def veredicto_global(por_cond):
    """La condicion decisiva es la primera, en el orden K0, K1, K2, K3, que no esta en techo y es
    resoluble. Si ninguna lo es, manda K0 y se declara que el dato no discrimina."""
    orden = [k for k in PARAM['RUIDO'] if k in por_cond]
    for k in orden:
        if (not por_cond[k]['en_techo']) and por_cond[k]['resoluble']:
            return OrderedDict([('condicion_decisiva', k), ('veredicto', por_cond[k]['veredicto']),
                                ('nota', 'primera condicion que no esta en techo y es resoluble')])
    k = orden[0]
    return OrderedDict([('condicion_decisiva', k), ('veredicto', por_cond[k]['veredicto']),
                        ('nota', 'ninguna condicion discrimina: manda %s' % k)])


def promedio_pares(d, clave=None):
    """dict par -> lista (por semilla) -> un valor por par, en el orden de PARES."""
    out = []
    for p in PARES:
        v = d[p][clave] if clave is not None else d[p]
        out.append(float(np.mean(v)))
    return out


def crudo_pares(d, clave=None):
    return [[float(x) for x in (d[p][clave] if clave is not None else d[p])] for p in PARES]


# ----------------------------------------------------------------------------------------------
# datos sinteticos con la misma estructura de archivos que CWRU (solo para la autoprueba)
# ----------------------------------------------------------------------------------------------
def sintetico(dirsal, tipo, semilla):
    """30 archivos .mat con las claves de CWRU, generados a 12 kHz y llevados a 48 kHz por repeticion.
    facil   : cada clase tiene una banda propia bien marcada.
    nulo    : todas las clases son la misma (nadie deberia encontrar nada).
    ruidoso : cada clase tiene una banda propia apenas marcada; una sola ventana no alcanza y
              promediar en el tiempo ayuda (control positivo de la memoria)."""
    rs = np.random.RandomState(semilla)
    vent = PARAM['VENT']
    nv = PARAM['NV'] + 1
    for c in range(10):
        for l in range(NC):
            n = ARCH[c][l]
            amp = np.ones(vent // 2 + 1)
            amp[4 + l:8 + l] += 3.0                           # la carga mueve una linea baja
            c0 = 30 + 38 * c
            if tipo == 'facil':
                amp[c0:c0 + 12] += 6.0
            elif tipo == 'ruidoso':
                amp[c0:c0 + 12] += 0.22
            trozos = []
            for w in range(nv):
                esp = amp * (rs.standard_normal(vent // 2 + 1) + 1j * rs.standard_normal(vent // 2 + 1))
                esp[0] = 0.0
                trozos.append(np.fft.irfft(esp, vent))
            x = np.repeat(np.concatenate(trozos) * 0.05, 4)
            d = {'X%03d_DE_time' % n: x.reshape(-1, 1)}
            if n == 99:                                       # la rareza de los archivos reales
                d['X098_DE_time'] = np.zeros((len(x), 1))
            sio.savemat(os.path.join(dirsal, '%d.mat' % n), d)


# ----------------------------------------------------------------------------------------------
# la corrida
# ----------------------------------------------------------------------------------------------
def verificar_md5(dirdatos, lista):
    malos = []
    for linea in open(lista):
        p = linea.split()
        if len(p) != 2:
            continue
        ruta = os.path.join(dirdatos, os.path.basename(p[1]))
        if not os.path.exists(ruta) or md5_archivo(ruta) != p[0]:
            malos.append(p[1])
    return malos


def correr(dirdatos, motor, conds, semillas, con_mlp, log=print, controles_en=('K0',), anchos=True):
    t0 = time.time()
    senales = OrderedDict((n, cargar_senal(dirdatos, n)) for n in ORDEN)
    F, ref = rasgos_por_condicion(senales, conds)
    log('rasgos listos: %d archivos, rms de referencia %.6f, %.1f s' % (len(ORDEN), ref, time.time() - t0))
    out = OrderedDict([('rms_referencia', ref), ('cond', OrderedDict())])
    for k in F:
        ctl_on = k in controles_en
        accA, ctlA = modo_A(F[k], motor, semillas, con_mlp, controles=ctl_on)
        metB, ctlB = modo_B(F[k], motor, semillas, controles=ctl_on)
        A = OrderedDict()
        A['brazos'] = OrderedDict((b, promedio_pares(accA[b])) for b in NM_A + MO_A + ABL_A
                                  if con_mlp or b not in ('N', 'N_ema'))
        A['semillas'] = OrderedDict((b, crudo_pares(accA[b])) for b in A['brazos'])
        A['control'] = OrderedDict([
            ('misma_carga', OrderedDict((b, [float(x) for x in v]) for b, v in sorted(ctlA['misma_carga'].items()))),
            ('etiquetas_barajadas', OrderedDict((b, promedio_pares(v)) for b, v in sorted(ctlA['etiquetas_barajadas'].items())) if ctl_on else None),
            ('c5_dif_max', ctlA['c5_dif_max']), ('c5_desacuerdo', ctlA['c5_desacuerdo']),
            ('dif_M_sinmem', ctlA['dif_M_sinmem']), ('dif_M_baraj', ctlA['dif_M_baraj']),
            ('lambdas', ctlA['lambdas']),
        ])
        B = OrderedDict()
        B['brazos'] = OrderedDict((b, promedio_pares(metB[b], 'auc')) for b in NM_B + MO_B + ABL_B)
        B['tpr0'] = OrderedDict((b, promedio_pares(metB[b], 'tpr0')) for b in NM_B + MO_B + ABL_B)
        B['fpr_umbral'] = OrderedDict((b, promedio_pares(metB[b], 'fpr_umbral')) for b in NM_B + MO_B + ABL_B)
        B['tpr_umbral'] = OrderedDict((b, promedio_pares(metB[b], 'tpr_umbral')) for b in NM_B + MO_B + ABL_B)
        B['auc_clase'] = OrderedDict((b, [[float(x) for x in np.mean(np.array(metB[b][p]['auc_clase']), axis=0)]
                                          for p in PARES]) for b in NM_B + MO_B + ABL_B)
        B['semillas'] = OrderedDict((b, crudo_pares(metB[b], 'auc')) for b in NM_B + MO_B + ABL_B)
        B['control'] = OrderedDict([
            ('misma_carga', OrderedDict((b, [float(x) for x in v]) for b, v in sorted(ctlB['misma_carga'].items()))),
            ('normal_vs_normal', OrderedDict((b, promedio_pares(v)) for b, v in sorted(ctlB['normal_vs_normal'].items())) if ctl_on else None),
            ('c5_dif_max', ctlB['c5_dif_max']), ('lambdas', ctlB['lambdas']),
        ])
        out['cond'][k] = OrderedDict([('A', A), ('B', B)])
        log('condicion %s lista, %.1f s' % (k, time.time() - t0))
    if anchos and 'K0' in F:
        out['ancho_de_banda'] = OrderedDict()
        for nb in PARAM['BANDAS_SENSOR']:
            Fs = OrderedDict((n, F['K0'][n][:, :nb]) for n in ORDEN)
            accA, _ = modo_A(Fs, motor, semillas, False, controles=False, basico=True)
            metB, _ = modo_B(Fs, motor, semillas, controles=False, basico=True)
            out['ancho_de_banda'][str(nb)] = OrderedDict([
                ('hz_max', float(PARAM['FS']) / PARAM['VENT'] * (np.array_split(np.arange(1, PARAM['BIN_MAX'] + 1), PARAM['NB'])[nb - 1][-1] + 0.5)),
                ('A', OrderedDict((b, float(np.mean(promedio_pares(accA[b])))) for b in ['R', 'R_ema', 'L', 'L_ema'])),
                ('B_auc', OrderedDict((b, float(np.mean(promedio_pares(metB[b], 'auc')))) for b in ['R', 'R_ema'])),
                ('B_tpr0', OrderedDict((b, float(np.mean(promedio_pares(metB[b], 'tpr0')))) for b in ['R', 'R_ema'])),
            ])
    out['motor_llamadas'] = motor.llamadas
    out['motor_pasos'] = motor.pasos
    out['segundos'] = time.time() - t0
    return out


def decidir(out, con_mlp):
    """Aplica las reglas selladas sobre los numeros crudos de 'out'."""
    ver = OrderedDict([('A', OrderedDict()), ('B', OrderedDict())])
    for k, c in out['cond'].items():
        nmA = OrderedDict((b, c['A']['brazos'][b]) for b in NM_A if b in c['A']['brazos'])
        ver['A'][k] = veredicto_modo(nmA, OrderedDict((b, c['A']['brazos'][b]) for b in MO_A),
                                     PARAM['TECHO_A'], PARAM['RESOL_A'])
        ver['B'][k] = veredicto_modo(OrderedDict((b, c['B']['brazos'][b]) for b in NM_B),
                                     OrderedDict((b, c['B']['brazos'][b]) for b in MO_B),
                                     PARAM['TECHO_B'], PARAM['RESOL_B'])
    g = OrderedDict([('A', veredicto_global(ver['A'])), ('B', veredicto_global(ver['B']))])
    k0 = out['cond'].get('K0')
    ctl = OrderedDict()
    if k0 is not None:
        cA, cB = k0['A']['control'], k0['B']['control']
        c2a = max(float(np.mean(cA['misma_carga'][b])) for b in ['R', 'R_ema', 'L', 'L_ema'])
        c2b = float(np.mean(cB['misma_carga']['R']))
        c3 = max(float(np.mean(cA['etiquetas_barajadas'][b])) for b in ['L', 'M'])
        c3b = [float(np.mean(cB['normal_vs_normal'][b])) for b in ['R', 'M_pred']]
        ctl['C2_A_misma_carga'] = OrderedDict([('valor', c2a), ('umbral', PARAM['C2_A']), ('verde', bool(c2a >= PARAM['C2_A']))])
        ctl['C2_B_misma_carga'] = OrderedDict([('valor', c2b), ('umbral', PARAM['C2_B']), ('verde', bool(c2b >= PARAM['C2_B']))])
        ctl['C3_A_etiquetas_barajadas'] = OrderedDict([('valor', c3), ('umbral', PARAM['C3_A']), ('verde', bool(c3 <= PARAM['C3_A']))])
        ctl['C3_B_normal_vs_normal'] = OrderedDict([('valor', c3b), ('banda', [PARAM['C3B_LO'], PARAM['C3B_HI']]),
                                                    ('verde', bool(all(PARAM['C3B_LO'] <= v <= PARAM['C3B_HI'] for v in c3b)))])
    c5 = max(max(c['A']['control']['c5_dif_max'], c['B']['control']['c5_dif_max']) for c in out['cond'].values())
    c5d = max(c['A']['control']['c5_desacuerdo'] for c in out['cond'].values())
    ctl['C5_detector_dentro_del_motor'] = OrderedDict([('dif_relativa_max', c5), ('desacuerdo_max', c5d), ('umbral', PARAM['TOL_C']),
                                                       ('verde', bool(c5 <= PARAM['TOL_C'] and c5d <= 0.001))])
    difs = [c['A']['control'][x] for c in out['cond'].values() for x in ('dif_M_sinmem', 'dif_M_baraj')]
    ctl['C6_brazos_distintos'] = OrderedDict([('dif_min', float(min(difs))), ('verde', bool(min(difs) > 1e-3))])
    if not con_mlp:
        g['A']['veredicto'] = 'SIN VEREDICTO (faltan los brazos N: sin scikit-learn)'
    for modo, claves in (('A', ['C2_A_misma_carga', 'C3_A_etiquetas_barajadas']),
                         ('B', ['C2_B_misma_carga', 'C3_B_normal_vs_normal'])):
        rojos = [x for x in claves + ['C5_detector_dentro_del_motor', 'C6_brazos_distintos']
                 if x in ctl and not ctl[x]['verde']]
        if rojos:
            g[modo]['veredicto'] = 'SIN VEREDICTO (control en rojo: %s)' % ', '.join(rojos)
    piso = OrderedDict()
    if k0 is not None:
        mA = float(np.mean(k0['A']['brazos']['M']))
        mejorB = max(MO_B, key=lambda b: float(np.mean(k0['B']['brazos'][b])))
        aB = float(np.mean(k0['B']['brazos'][mejorB]))
        tB = float(np.mean(k0['B']['tpr0'][mejorB]))
        piso['A'] = OrderedDict([('exactitud_M', mA), ('umbral', PARAM['PISO_A']), ('cumple', bool(mA >= PARAM['PISO_A']))])
        piso['B'] = OrderedDict([('brazo', mejorB), ('auc', aB), ('tpr_sin_falsas', tB),
                                 ('umbral', [PARAM['PISO_B_AUC'], PARAM['PISO_B_TPR']]),
                                 ('cumple', bool(aB >= PARAM['PISO_B_AUC'] and tB >= PARAM['PISO_B_TPR']))])
    vb = g['B']['veredicto']
    if vb in ('SUPERA', 'IGUALA', 'IGUALA_EN_TECHO') and piso.get('B', {}).get('cumple'):
        prod = 'EL MOTOR ENTRA AL PRODUCTO' + ('' if vb == 'SUPERA' else ' SIN VENTAJA DEMOSTRADA')
    elif vb == 'NO_IGUALA':
        prod = 'EL MOTOR NO ENTRA AL PRODUCTO'
    else:
        prod = 'SIN DECISION'
    return OrderedDict([('por_condicion', ver), ('global', g), ('controles', ctl), ('piso_en_K0', piso),
                        ('decision_de_producto', prod)])


def tabla(out, dec, log=print):
    for modo, brazos, nombre in (('A', NM_A + MO_A + ABL_A, 'exactitud balanceada'), ('B', NM_B + MO_B + ABL_B, 'AUC')):
        log('--- modo %s: %s, media de los %d pares ---' % (modo, nombre, len(PARES)))
        log('%-18s' % 'brazo' + ''.join('%9s' % k for k in out['cond']))
        for b in brazos:
            if all(b in c[modo]['brazos'] for c in out['cond'].values()):
                log('%-18s' % b + ''.join('%9.4f' % float(np.mean(c[modo]['brazos'][b])) for c in out['cond'].values()))
        if modo == 'B':
            for b in NM_B + MO_B:
                log('%-18s' % ('tpr0 ' + b) + ''.join('%9.4f' % float(np.mean(c['B']['tpr0'][b])) for c in out['cond'].values()))
        for k, v in dec['por_condicion'][modo].items():
            log('  %s: %-16s delta=%+.4f ic95=[%+.4f, %+.4f] sin_motor=%s(%.4f) con_motor=%s(%.4f) techo=%s resoluble=%s' % (
                k, v['veredicto'], v['delta'], v['ic95'][0], v['ic95'][1], v['mejor_sin_motor'], v['valor_sin_motor'],
                v['mejor_con_motor'], v['valor_con_motor'], v['en_techo'], v['resoluble']))
        log('  GLOBAL modo %s: %s (decisiva %s; %s)' % (modo, dec['global'][modo]['veredicto'],
                                                       dec['global'][modo]['condicion_decisiva'], dec['global'][modo]['nota']))
    for k, v in dec['controles'].items():
        log('control %-32s %s %s' % (k, 'VERDE' if v['verde'] else 'ROJO', json.dumps(v)))
    log('piso en K0: %s' % json.dumps(dec['piso_en_K0']))
    log('DECISION DE PRODUCTO: %s' % dec['decision_de_producto'])


# ----------------------------------------------------------------------------------------------
# autoprueba: el instrumento tiene que poder dar verde y tiene que poder dar rojo
# ----------------------------------------------------------------------------------------------
def hay_sklearn():
    try:
        import sklearn  # noqa: F401
        return True
    except Exception:
        return False


def prueba(binario):
    marcas = []

    def chk(nombre, cond, detalle=''):
        marcas.append(bool(cond))
        print('%s %s %s' % ('PASS' if cond else 'FAIL', nombre, detalle))
        sys.stdout.flush()

    tmp = tempfile.mkdtemp(prefix='detf0_')
    mlp = hay_sklearn()
    try:
        # 1. el agregador devuelve cada veredicto cuando la verdad esta plantada
        rs = np.random.RandomState(1)

        def m12(base, ruido):
            return [float(x) for x in base + ruido * rs.standard_normal(len(PARES))]

        v = veredicto_modo({'x': m12(0.80, 0.01), 'y': m12(0.75, 0.01)}, {'m': m12(0.90, 0.01)}, 0.98, 0.70)
        chk('agregador SUPERA', v['veredicto'] == 'SUPERA', json.dumps(v['ic95']))
        v = veredicto_modo({'x': m12(0.80, 0.01), 'y': m12(0.75, 0.01)}, {'m': m12(0.70, 0.01)}, 0.98, 0.70)
        chk('agregador NO_IGUALA', v['veredicto'] == 'NO_IGUALA', json.dumps(v['ic95']))
        v = veredicto_modo({'x': m12(0.80, 0.005), 'y': m12(0.75, 0.01)}, {'m': m12(0.80, 0.005)}, 0.98, 0.70)
        chk('agregador IGUALA', v['veredicto'] == 'IGUALA' and not v['en_techo'], json.dumps(v['ic95']))
        v = veredicto_modo({'x': m12(0.99, 0.002)}, {'m': m12(0.99, 0.002)}, 0.98, 0.70)
        chk('agregador IGUALA_EN_TECHO', v['veredicto'] == 'IGUALA_EN_TECHO' and v['en_techo'], json.dumps(v['ic95']))
        v = veredicto_modo({'x': m12(0.80, 0.005)}, {'m': m12(0.83, 0.08)}, 0.98, 0.70)
        chk('agregador SIN_DECIDIR', v['veredicto'] == 'SIN_DECIDIR', json.dumps(v['ic95']))
        v = veredicto_modo({'x': m12(0.30, 0.01)}, {'m': m12(0.31, 0.01)}, 0.98, 0.70)
        chk('agregador marca lo no resoluble', v['resoluble'] is False)
        v = veredicto_modo({'x': m12(0.70, 0.01), 'y': m12(0.80, 0.01)}, {'m': m12(0.80, 0.01), 'n': m12(0.60, 0.01)}, 0.98, 0.70)
        chk('agregador elige el mejor de cada lado', v['mejor_sin_motor'] == 'y' and v['mejor_con_motor'] == 'm')
        techo = {'en_techo': True, 'resoluble': True, 'veredicto': 'IGUALA_EN_TECHO'}
        libre = {'en_techo': False, 'resoluble': True, 'veredicto': 'SUPERA'}
        roto = {'en_techo': False, 'resoluble': False, 'veredicto': 'SIN_DECIDIR'}
        g = veredicto_global(OrderedDict([('K0', techo), ('K1', libre), ('K2', roto)]))
        chk('global: decide la primera que no esta en techo', g['condicion_decisiva'] == 'K1' and g['veredicto'] == 'SUPERA')
        g = veredicto_global(OrderedDict([('K0', techo), ('K1', techo)]))
        chk('global: todo en techo manda K0', g['condicion_decisiva'] == 'K0' and g['veredicto'] == 'IGUALA_EN_TECHO')
        g = veredicto_global(OrderedDict([('K0', techo), ('K1', roto), ('K2', libre)]))
        chk('global: saltea lo no resoluble', g['condicion_decisiva'] == 'K2')
        chk('auc 1, 0 y 0,5', auc([0, 1], [2, 3]) == 1.0 and auc([2, 3], [0, 1]) == 0.0 and auc([1, 1], [1, 1]) == 0.5)

        # 2. el instrumento en C contra la referencia en numpy, y sus dos mutantes
        motor = Motor(binario, tmp)
        s = sonda_instrumento(motor)
        chk('sonda: C igual a numpy', max(s['c_vs_numpy_logits'], s['c_vs_numpy_estado']) <= PARAM['TOL_C'], json.dumps(s))
        chk('sonda: entrada de la cabeza recuperada', max(s['cabeza_recuperada_vs_logits'], s['cabeza_recuperada_vs_numpy']) <= PARAM['TOL_C'])
        MUT['nombre'] = 'pesos'
        s = sonda_instrumento(motor)
        MUT['nombre'] = None
        chk('mutante pesos cruzados: la sonda da rojo', max(s['c_vs_numpy_logits'], s['c_vs_numpy_estado']) > PARAM['TOL_C'],
            '%.4f' % max(s['c_vs_numpy_logits'], s['c_vs_numpy_estado']))
        MUT['nombre'] = 'cabeza'
        s = sonda_instrumento(motor)
        MUT['nombre'] = None
        chk('mutante seleccion corrida: la sonda da rojo', s['cabeza_recuperada_vs_logits'] > PARAM['TOL_C'],
            '%.4f' % s['cabeza_recuperada_vs_logits'])

        # 3. datos sinteticos con la estructura de CWRU
        res = {}
        for tipo in ('facil', 'nulo', 'ruidoso'):
            d = os.path.join(tmp, tipo)
            os.makedirs(d)
            sintetico(d, tipo, {'facil': 11, 'nulo': 22, 'ruidoso': 33}[tipo])
            out = correr(d, motor, ['K0'], [0, 1], mlp, log=lambda *a: None, anchos=(tipo == 'facil'))
            res[tipo] = (out, decidir(out, mlp))
            if tipo != 'facil':
                shutil.rmtree(d, ignore_errors=True)

        def media(tipo, modo, brazo, campo='brazos'):
            return float(np.mean(res[tipo][0]['cond']['K0'][modo][campo][brazo]))

        out, dec = res['facil']
        chk('facil A: la regla y el lineal resuelven entre cargas', min(media('facil', 'A', 'R'), media('facil', 'A', 'L')) >= 0.95,
            'R=%.3f L=%.3f' % (media('facil', 'A', 'R'), media('facil', 'A', 'L')))
        chk('facil A: el motor resuelve', media('facil', 'A', 'M') >= 0.95, 'M=%.3f' % media('facil', 'A', 'M'))
        chk('facil B: la regla detecta', media('facil', 'B', 'R') >= 0.99, 'R=%.3f' % media('facil', 'B', 'R'))
        chk('facil B: el motor detecta', min(media('facil', 'B', 'M_pred'), media('facil', 'B', 'M_estado')) >= 0.95,
            'M_pred=%.3f M_estado=%.3f' % (media('facil', 'B', 'M_pred'), media('facil', 'B', 'M_estado')))
        for c in ('C2_A_misma_carga', 'C2_B_misma_carga', 'C3_A_etiquetas_barajadas', 'C3_B_normal_vs_normal',
                  'C5_detector_dentro_del_motor', 'C6_brazos_distintos'):
            chk('facil: control %s en verde' % c, dec['controles'][c]['verde'], json.dumps(dec['controles'][c]))
        chk('facil: hay analisis de ancho de banda', sorted(out['ancho_de_banda']) == sorted(str(x) for x in PARAM['BANDAS_SENSOR']))
        chk('facil: en techo, el veredicto no puede ser SUPERA', dec['por_condicion']['A']['K0']['en_techo']
            and dec['por_condicion']['A']['K0']['veredicto'] != 'SUPERA', dec['por_condicion']['A']['K0']['veredicto'])
        if mlp:
            chk('facil A: la red minima resuelve', media('facil', 'A', 'N') >= 0.95, 'N=%.3f' % media('facil', 'A', 'N'))

        out, dec = res['nulo']
        brazos_a = [b for b in NM_A + MO_A + ABL_A if b in out['cond']['K0']['A']['brazos']]
        va = [media('nulo', 'A', b) for b in brazos_a]
        chk('nulo A: nadie inventa senal', max(va) <= 0.22 and min(va) >= 0.02, 'min=%.3f max=%.3f' % (min(va), max(va)))
        vb = [media('nulo', 'B', b) for b in NM_B + MO_B + ABL_B]
        chk('nulo B: nadie inventa senal', max(vb) <= 0.65 and min(vb) >= 0.35, 'min=%.3f max=%.3f' % (min(vb), max(vb)))
        chk('nulo: el control de resolubilidad da rojo', (not dec['controles']['C2_A_misma_carga']['verde'])
            and (not dec['controles']['C2_B_misma_carga']['verde']))
        chk('nulo: el veredicto global queda anulado', dec['global']['A']['veredicto'].startswith('SIN VEREDICTO')
            and dec['global']['B']['veredicto'].startswith('SIN VEREDICTO'))
        chk('nulo: no resoluble', (not dec['por_condicion']['A']['K0']['resoluble']) and (not dec['por_condicion']['B']['K0']['resoluble']))

        out, dec = res['ruidoso']
        una = max(media('ruidoso', 'A', 'R'), media('ruidoso', 'A', 'L'))
        mm = media('ruidoso', 'A', 'M')
        chk('ruidoso A: una sola ventana no alcanza', 0.15 <= una <= 0.85, 'max(R,L)=%.3f' % una)
        chk('ruidoso A: promediar ayuda a la regla', media('ruidoso', 'A', 'R_ema') >= media('ruidoso', 'A', 'R') + 0.05,
            'R=%.3f R_ema=%.3f' % (media('ruidoso', 'A', 'R'), media('ruidoso', 'A', 'R_ema')))
        chk('ruidoso A: la memoria del motor ayuda', mm >= media('ruidoso', 'A', 'M_sinmem') + 0.05,
            'M=%.3f M_sinmem=%.3f M_baraj=%.3f' % (mm, media('ruidoso', 'A', 'M_sinmem'), media('ruidoso', 'A', 'M_baraj')))
        chk('ruidoso B: la memoria del motor ayuda', media('ruidoso', 'B', 'M_estado') >= media('ruidoso', 'B', 'M_estado_sinmem') + 0.03,
            'M_estado=%.3f sin memoria=%.3f' % (media('ruidoso', 'B', 'M_estado'), media('ruidoso', 'B', 'M_estado_sinmem')))
        chk('ruidoso B: promediar ayuda a la regla', media('ruidoso', 'B', 'R_ema') >= media('ruidoso', 'B', 'R') + 0.03,
            'R=%.3f R_ema=%.3f' % (media('ruidoso', 'B', 'R'), media('ruidoso', 'B', 'R_ema')))

        # 4. mutantes sobre el sintetico facil: cada control tiene que poder dar rojo
        d = os.path.join(tmp, 'facil')
        sen = OrderedDict((n, cargar_senal(d, n)) for n in ORDEN)
        Fk, _ = rasgos_por_condicion(sen, ['K0', 'K2'])
        chk('el ruido de K2 cambia los rasgos', float(np.mean(np.abs(Fk['K0'][110] - Fk['K2'][110]))) > 0.01)
        chk('forma de los rasgos', Fk['K0'][98].shape == (PARAM['NV'], PARAM['NB']) and bool(np.isfinite(Fk['K0'][98]).all()))
        MUT['nombre'] = 'sin_barajar'
        out = correr(d, motor, ['K0'], [0], False, log=lambda *a: None, anchos=False)
        MUT['nombre'] = None
        dm = decidir(out, False)
        chk('mutante sin barajar: C3 da rojo', not dm['controles']['C3_A_etiquetas_barajadas']['verde'],
            '%.3f' % dm['controles']['C3_A_etiquetas_barajadas']['valor'])
        MUT['nombre'] = 'cabeza_c'
        out = correr(d, motor, ['K0'], [0], False, log=lambda *a: None, anchos=False)
        MUT['nombre'] = None
        dm = decidir(out, False)
        chk('mutante lectura cruzada: C5 da rojo', not dm['controles']['C5_detector_dentro_del_motor']['verde'],
            json.dumps(dm['controles']['C5_detector_dentro_del_motor']))
        chk('sin scikit-learn el modo A queda sin veredicto', dm['global']['A']['veredicto'].startswith('SIN VEREDICTO'))
        lista = os.path.join(tmp, 'md5.txt')
        with open(lista, 'w') as f:
            for n in ORDEN:
                f.write('%s  %d.mat\n' % (md5_archivo(os.path.join(d, '%d.mat' % n)), n))
        chk('md5: lista correcta en verde', verificar_md5(d, lista) == [])
        with open(os.path.join(d, '136.mat'), 'ab') as f:
            f.write(b'\0')
        chk('mutante archivo alterado: md5 da rojo', verificar_md5(d, lista) == ['136.mat'])
    finally:
        MUT['nombre'] = None
        shutil.rmtree(tmp, ignore_errors=True)
    print('PRUEBA: %d/%d PASS%s' % (sum(marcas), len(marcas), '' if mlp else ' (sin scikit-learn: brazos N omitidos)'))
    return all(marcas)


def main():
    ap = argparse.ArgumentParser(description='Fase 0 del detector de fallas (H1)')
    ap.add_argument('--motor', required=True, help='binario del arnes en C')
    ap.add_argument('--datos', help='carpeta con los 30 .mat de CWRU')
    ap.add_argument('--md5', help='lista md5 sellada de los datos')
    ap.add_argument('--cabecera', help='cabecera del motor, para comprobar su md5')
    ap.add_argument('--out', help='json de salida')
    ap.add_argument('--prueba', action='store_true')
    ap.add_argument('--solo-carga', action='store_true')
    ap.add_argument('--sin-mlp', action='store_true')
    ap.add_argument('--semillas', type=int, default=PARAM['SEMILLAS'])
    a = ap.parse_args()
    if a.prueba:
        sys.exit(0 if prueba(a.motor) else 1)
    if not a.datos:
        raise SystemExit('ERROR falta --datos')
    meta = OrderedDict([('python', sys.version.split()[0]), ('numpy', np.__version__), ('scipy', scipy.__version__),
                        ('plataforma', sys.platform), ('fecha_utc', time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))])
    con_mlp = (not a.sin_mlp) and hay_sklearn()
    if con_mlp:
        import sklearn
        meta['sklearn'] = sklearn.__version__
    if a.cabecera:
        meta['md5_cabecera'] = md5_archivo(a.cabecera)
        if meta['md5_cabecera'] != PARAM['MD5_CABECERA']:
            raise SystemExit('ERROR C0: la cabecera del motor no es la sellada (%s)' % meta['md5_cabecera'])
        print('C0 cabecera del motor: md5 %s VERDE' % meta['md5_cabecera'])
    if a.md5:
        malos = verificar_md5(a.datos, a.md5)
        if malos:
            raise SystemExit('ERROR C1: md5 distinto o archivo ausente: %s' % ', '.join(malos))
        print('C1 datos: %d md5 VERDE' % len(ORDEN))
        meta['md5_datos'] = 'verificados contra %s' % os.path.basename(a.md5)
    tmp = tempfile.mkdtemp(prefix='detf0_')
    try:
        motor = Motor(a.motor, tmp)
        sonda = sonda_instrumento(motor)
        peor = max(sonda[k] for k in sonda if k != 'pasos')
        print('C4 sonda del instrumento: %s %s' % ('VERDE' if peor <= PARAM['TOL_C'] else 'ROJO', json.dumps(sonda)))
        if peor > PARAM['TOL_C']:
            raise SystemExit('ERROR C4: el arnes en C no reproduce la referencia')
        if a.solo_carga:
            sen = OrderedDict((n, cargar_senal(a.datos, n)) for n in ORDEN)
            F, ref = rasgos_por_condicion(sen, list(PARAM['RUIDO']))
            print('rms de referencia (archivo 98 diezmado a 12 kHz): %.6f' % ref)
            for n in ORDEN:
                x = F['K0'][n]
                print('%3d %-6s carga %d muestras %d rms %.5f rasgos min %.3f max %.3f finitos %s' % (
                    n, NOMBRES[CLASE[n]], CARGA[n], len(sen[n]), float(np.sqrt(np.mean(sen[n] ** 2))),
                    float(x.min()), float(x.max()), bool(np.isfinite(x).all())))
            for k in F:
                print('condicion %s: sigma de ruido %.6f, rasgos finitos %s' % (
                    k, PARAM['RUIDO'][k] * ref, all(bool(np.isfinite(F[k][n]).all()) for n in ORDEN)))
            print('SOLO CARGA: bien, no se midio nada')
            return
        out = correr(a.datos, motor, list(PARAM['RUIDO']), list(range(a.semillas)), con_mlp)
        dec = decidir(out, con_mlp)
        tabla(out, dec)
        if a.out:
            with open(a.out, 'w') as f:
                json.dump(OrderedDict([('meta', meta), ('param', PARAM), ('pares', PARES), ('sonda', sonda),
                                       ('resultados', out), ('veredicto', dec)]), f, indent=1)
            print('escrito %s' % a.out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
