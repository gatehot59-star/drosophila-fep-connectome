#!/usr/bin/env python3
# aud2.py : REPLICA INDEPENDIENTE de los brazos que deciden la fase 0 del detector, escrita por el auditor
# desde el texto del SELLO. No importa banco.py. Usa otra ruta de codigo para cada pieza:
# scipy.signal.firwin/lfilter para el diezmado, sklearn RidgeCV para la lectura, sklearn para las metricas,
# y OTRAS semillas para los pesos del motor (otros 10 motores al azar de la misma familia).
# El motor se corre con el mismo binario del arnes sobre la cabecera publica sin modificar.
# uso: aud2.py DIR_DATOS ARNES [resultados.json del banco para comparar]
import json, math, os, subprocess, sys, tempfile
import numpy as np
import scipy.io as sio
import scipy.signal as sg
from sklearn.linear_model import RidgeCV
from sklearn.metrics import balanced_accuracy_score, roc_auc_score

D, ARNES = sys.argv[1], os.path.abspath(sys.argv[2])
BANCO = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
ARCH = {0: [98, 99, 100], 1: [110, 111, 112], 2: [123, 124, 125], 3: [136, 137, 138], 4: [175, 176, 177],
        5: [190, 191, 192], 6: [202, 203, 204], 7: [214, 215, 217], 8: [227, 228, 229], 9: [239, 240, 241]}
TODOS = [ARCH[c][l] for c in range(10) for l in range(3)]
CLASE = {ARCH[c][l]: c for c in range(10) for l in range(3)}
PARES = [(a, b) for a in range(3) for b in range(3) if a != b]
NV, VENT = 93, 1024
GRILLA = [10.0 ** e for e in range(-8, 3)]
ALFA = 1.0 / (1.0 + math.exp(2.0))
FORMAS = [('W_r1', 36, 36), ('b_r1', 36, 0), ('W_r2', 36, 36), ('b_r2', 36, 0), ('W_enc', 20, 36), ('b_enc', 20, 0),
          ('W_in', 20, 20), ('W_res', 20, 20), ('W_tau', 20, 40), ('b_tau', 20, 0), ('ln_gamma', 20, 0),
          ('ln_beta', 20, 0), ('W_gate', 20, 56), ('b_gate', 20, 0), ('W_head', 12, 56), ('b_head', 12, 0)]
TMP = tempfile.mkdtemp(prefix='aud2_')


def senal(n):
    x = sio.loadmat(os.path.join(D, '%d.mat' % n))['X%03d_DE_time' % n].ravel().astype(np.float64)
    h = sg.firwin(255, 5500.0, window='hamming', fs=48000.0)
    y = sg.lfilter(h, [1.0], x)[254:][::4][:NV * VENT]
    assert len(y) == NV * VENT
    return y - y.mean()


def rasgos(x):
    X = x.reshape(NV, VENT) * sg.get_window('hann', VENT, fftbins=False)
    S = np.abs(np.fft.rfft(X, axis=1)) ** 2
    cortes = np.array_split(np.arange(1, 427), 36)
    return np.log10(np.stack([S[:, g].sum(axis=1) for g in cortes], axis=1) + 1e-12)


def suav(Z):
    E = Z.copy()
    for t in range(1, len(Z)):
        E[t] = (1 - ALFA) * E[t - 1] + ALFA * Z[t]
    return E


def pesos(semilla):
    g = np.random.default_rng(770000 + semilla)          # otra familia de semillas que el banco
    W = {}
    for nombre, f, c in FORMAS:
        if nombre.startswith('W_') and nombre != 'W_head':
            W[nombre] = g.uniform(-1 / math.sqrt(c), 1 / math.sqrt(c), size=(f, c)).astype('<f4')
        elif nombre == 'W_head':
            W[nombre] = np.zeros((f, c), '<f4')
        else:
            W[nombre] = np.full(f, {'b_tau': -2.0, 'ln_gamma': 0.06}.get(nombre, 0.0), '<f4')
    return W


def motor(W, Z, reset):
    """Entrada de la cabeza (56 por paso): 5 pasadas con cabezas de seleccion sobre el arnes en C."""
    T = len(Z)
    H = np.zeros((T, 56))
    open(os.path.join(TMP, 'e.bin'), 'wb').write(np.ascontiguousarray(Z, '<f4').tobytes())
    open(os.path.join(TMP, 'r.bin'), 'wb').write(np.ascontiguousarray(reset, np.uint8).tobytes())
    for p in range(5):
        cab = np.zeros((12, 56), '<f4')
        cols = [c for c in range(12 * p, min(12 * p + 12, 56))]
        for jx, c in enumerate(cols):
            cab[jx, c] = 1.0
        W2 = dict(W, W_head=cab)
        open(os.path.join(TMP, 'p.bin'), 'wb').write(b''.join(np.ascontiguousarray(W2[n], '<f4').tobytes() for n, _, _ in FORMAS))
        r = subprocess.run([ARNES, os.path.join(TMP, 'p.bin'), os.path.join(TMP, 'e.bin'), os.path.join(TMP, 'r.bin'),
                            os.path.join(TMP, 's.bin')], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        assert r.returncode == 0, r.stderr
        s = np.fromfile(os.path.join(TMP, 's.bin'), '<f4').reshape(T, 32)
        H[:, cols] = s[:, :len(cols)]
    return H


def lectura(Xtr, ytr, Xte):
    Y = np.eye(10)[ytr]
    m = RidgeCV(alphas=GRILLA, fit_intercept=True).fit(Xtr, Y)
    return m.predict(Xte).argmax(axis=1), float(m.alpha_)


def centroide(Xtr, ytr, Xte):
    mu = np.stack([Xtr[ytr == k].mean(axis=0) for k in range(10)])
    v = np.maximum(np.mean([Xtr[ytr == k].var(axis=0) for k in range(10)], axis=0), 1e-6)
    return (((Xte[:, None, :] - mu[None]) ** 2) / v).sum(axis=2).argmin(axis=1)


def est(X, piso):
    return X.mean(axis=0), np.maximum(X.std(axis=0), piso)


def junta(d, arch):
    return np.concatenate([d[n] for n in arch])


def modo_a(F, semillas):
    out = {b: {p: [] for p in PARES} for b in ['R', 'R_ema', 'L', 'L_ema', 'M', 'M_sinmem']}
    y = {n: np.full(NV, CLASE[n]) for n in TODOS}
    lam = []
    recorte = []
    for A in range(3):
        tr = [ARCH[c][A] for c in range(10)]
        mu, sd = est(junta(F, tr), 1e-6)
        Z = {n: (F[n] - mu) / sd for n in TODOS}
        E = {n: suav(Z[n]) for n in TODOS}
        mue, sde = est(junta(E, tr), 1e-6)
        E = {n: (E[n] - mue) / sde for n in TODOS}
        ytr = junta(y, tr)
        recorte.append(float(np.mean(np.abs(junta(Z, TODOS)) >= 8.0)))
        Zs = np.clip(junta(Z, TODOS), -8, 8)
        reset = np.zeros(len(Zs), np.uint8); reset[::NV] = 1
        filas = {n: slice(i * NV, (i + 1) * NV) for i, n in enumerate(TODOS)}
        ftr = np.concatenate([np.arange(filas[n].start, filas[n].stop) for n in tr])
        pred = {'R': centroide(junta(Z, tr), ytr, junta(Z, TODOS)), 'R_ema': centroide(junta(E, tr), ytr, junta(E, TODOS))}
        pred['L'], la = lectura(junta(Z, tr), ytr, junta(Z, TODOS)); lam.append(la)
        pred['L_ema'], _ = lectura(junta(E, tr), ytr, junta(E, TODOS))
        porsem = {'M': [], 'M_sinmem': []}
        for s in semillas:
            W = pesos(s)
            H = motor(W, Zs, reset)
            porsem['M'].append(lectura(H[ftr], ytr, H)[0])
            H = motor(W, Zs, np.ones_like(reset))
            porsem['M_sinmem'].append(lectura(H[ftr], ytr, H)[0])
        for B in range(3):
            if B == A:
                continue
            te = [ARCH[c][B] for c in range(10)]
            fte = np.concatenate([np.arange(filas[n].start, filas[n].stop) for n in te])
            yte = junta(y, te)
            for b in ['R', 'R_ema', 'L', 'L_ema']:
                out[b][(A, B)].append(balanced_accuracy_score(yte, pred[b][fte]))
            for b in porsem:
                for p in porsem[b]:
                    out[b][(A, B)].append(balanced_accuracy_score(yte, p[fte]))
    return out, lam, recorte


def modo_b(F, semillas):
    out = {b: {p: {'auc': [], 'tpr0': [], 'fpr_u': [], 'tpr_u': []} for p in PARES} for b in ['R', 'R_ema', 'M_estado', 'M_estado_sinmem']}
    recorte = {'fallas': [], 'normal_otra_carga': []}

    def anota(b, A, sc, n0):
        u = float(np.max(sc[n0]))
        for B in range(3):
            if B == A:
                continue
            neg = sc[ARCH[0][B]]
            pos = np.concatenate([sc[ARCH[c][B]] for c in range(1, 10)])
            m = out[b][(A, B)]
            m['auc'].append(roc_auc_score(np.r_[np.zeros(len(neg)), np.ones(len(pos))], np.r_[neg, pos]))
            m['tpr0'].append(float(np.mean(pos > neg.max())))
            m['fpr_u'].append(float(np.mean(neg > u)))
            m['tpr_u'].append(float(np.mean(pos > u)))

    for A in range(3):
        n0 = ARCH[0][A]
        mu, sd = est(F[n0], 1e-3)
        Z = {n: (F[n] - mu) / sd for n in TODOS}
        anota('R', A, {n: (Z[n] ** 2).mean(axis=1)[1:] for n in TODOS}, n0)
        E = {n: suav(Z[n]) for n in TODOS}
        mue, sde = est(E[n0], 1e-3)
        anota('R_ema', A, {n: (((E[n] - mue) / sde) ** 2).mean(axis=1)[1:] for n in TODOS}, n0)
        fallas = [ARCH[c][B] for c in range(1, 10) for B in range(3) if B != A]
        recorte['fallas'].append(float(np.mean(np.abs(junta(Z, fallas)) >= 8.0)))
        recorte['normal_otra_carga'].append(float(np.mean(np.abs(junta(Z, [ARCH[0][B] for B in range(3) if B != A])) >= 8.0)))
        Zs = np.clip(junta(Z, TODOS), -8, 8)
        reset = np.zeros(len(Zs), np.uint8); reset[::NV] = 1
        filas = {n: slice(i * NV, (i + 1) * NV) for i, n in enumerate(TODOS)}
        for s in semillas:
            W = pesos(s)
            for suf, rst in (('', reset), ('_sinmem', np.ones_like(reset))):
                H = motor(W, Zs, rst)
                Hd = {n: H[filas[n]] for n in TODOS}
                mh, sh = est(Hd[n0][1:], 1e-3)
                anota('M_estado' + suf, A, {n: (((Hd[n][1:] - mh) / sh) ** 2).mean(axis=1) for n in TODOS}, n0)
    return out, recorte


def media(d, clave=None):
    return [float(np.mean(d[p][clave] if clave else d[p])) for p in PARES]


def banco(k, modo, b, campo='brazos'):
    if BANCO is None:
        return float('nan')
    try:
        return float(np.mean(BANCO['resultados']['cond'][k][modo][campo][b]))
    except KeyError:
        return float('nan')


S = {n: senal(n) for n in TODOS}
ref = float(np.sqrt(np.mean(S[98] ** 2)))
print('rms de referencia (98 diezmado): %.6f | banco: %s' % (ref, BANCO['resultados']['rms_referencia'] if BANCO else 'sin json'))
SEM = list(range(10))
for k, mult, ik in (('K0', 0.0, 0), ('K3', 16.0, 3)):
    for ruido in (['-'] if mult == 0 else ['del_banco', 'nuevo']):
        F = {}
        for n in TODOS:
            x = S[n]
            if mult > 0:
                if ruido == 'del_banco':
                    x = x + mult * ref * np.random.RandomState(900000 + 1000 * ik + n).standard_normal(len(x))
                else:
                    x = x + mult * ref * np.random.default_rng(31337 + n).standard_normal(len(x))
            F[n] = rasgos(x)
        print('== %s (ruido %s)' % (k, ruido))
        if k == 'K0':
            a, lam, rec = modo_a(F, SEM)
            for b in ['R', 'R_ema', 'L', 'L_ema', 'M', 'M_sinmem']:
                v = media(a[b])
                print('  A %-9s replica %.4f | banco %.4f | por par %s' % (b, np.mean(v), banco(k, 'A', b), ' '.join('%.4f' % x for x in v)))
            print('  A lambdas de L: %s | fraccion de entradas en el recorte +-8: %s' % (lam, ' '.join('%.4f' % x for x in rec)))
        bb, rec = modo_b(F, SEM)
        for b in ['R', 'R_ema', 'M_estado', 'M_estado_sinmem']:
            print('  B %-15s AUC replica %.4f | banco %.4f || TPR0 replica %.4f | banco %.4f || umbral transferido: fpr %.3f tpr %.3f' % (
                b, np.mean(media(bb[b], 'auc')), banco(k, 'B', b), np.mean(media(bb[b], 'tpr0')), banco(k, 'B', b, 'tpr0'),
                np.mean(media(bb[b], 'fpr_u')), np.mean(media(bb[b], 'tpr_u'))))
        print('  B fraccion de entradas del motor en el recorte +-8: fallas %s | normal de otra carga %s' % (
            ' '.join('%.3f' % x for x in rec['fallas']), ' '.join('%.3f' % x for x in rec['normal_otra_carga'])))
print('FIN_AUD2')
