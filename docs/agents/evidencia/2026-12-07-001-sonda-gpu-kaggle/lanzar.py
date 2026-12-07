# Lanzador de la sonda GPU 2026-12-07 en las dos cuentas de Kaggle.
# Mide la cuota antes, mira el estado de los kernels ajenos de hoy, empuja la sonda con T4 y tope de 600 s,
# polea el estado por la API, baja la salida y la fuente que corrio, y mide la cuota despues.
import hashlib, json, os, subprocess, sys, time

BASE = '/workspace/sonda-gpu-20261207'
W = '/workspace/kaggle-cli/kaggle_account.py'
CUENTAS = [('fabiomurillohot', 'fabio'), ('abrahammendieta', 'abraham')]
SLUG = 'sonda-gpu-20261207'
LOG = os.path.join(BASE, 'lanzar.log')
AJENOS = ['fabiomurillohot/piloto-minimind-facturas', 'abrahammendieta/piloto-minimind-facturas',
          'abrahammendieta/notebook9a4f1eeb31']


def ahora():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def log(*a):
    with open(LOG, 'a') as fh:
        fh.write(ahora() + ' ' + ' '.join(str(x) for x in a) + chr(10))


def limpio(s):
    return chr(10).join(l for l in s.split(chr(10)) if 'outdated' not in l).strip()


def kg(cuenta, args, timeout=120):
    t = time.time()
    try:
        r = subprocess.run(['python3', W, cuenta] + args, capture_output=True, text=True, timeout=timeout)
        rc, so, se = r.returncode, limpio(r.stdout), limpio(r.stderr)
    except subprocess.TimeoutExpired:
        rc, so, se = 'TIMEOUT', '', ''
    log('CMD', cuenta, ' '.join(args), 'rc=' + str(rc), 'seg=' + str(round(time.time() - t, 1)))
    if so:
        log('OUT', so[:3000])
    if se:
        log('ERR', se[:1500])
    return rc, so, se


def md5(p):
    return hashlib.md5(open(p, 'rb').read()).hexdigest()


def estado_de(texto):
    t = texto.lower()
    if 'has status' in t:
        return t.split('has status')[-1].strip()
    return ''


def main():
    log('INICIO', 'pid=' + str(os.getpid()))
    for cuenta, d in CUENTAS:
        log('MD5_LOCAL', cuenta, md5(os.path.join(BASE, d, 'sonda_gpu.py')))
        kg(cuenta, ['quota', '--csv'])
    for ref in AJENOS:
        kg(ref.split('/')[0], ['kernels', 'status', ref], timeout=60)
    pend = []
    final = {}
    for cuenta, d in CUENTAS:
        rc, so, se = kg(cuenta, ['kernels', 'push', '-p', os.path.join(BASE, d),
                                 '--accelerator', 'NvidiaTeslaT4', '-t', '600'], timeout=180)
        if 'successfully pushed' in (so + ' ' + se).lower():
            pend.append(cuenta)
        else:
            final[cuenta] = 'push_fallo'
            log('FINAL', cuenta, 'push_fallo')
    t0 = time.time()
    fallos = {c: 0 for c in pend}
    while pend and time.time() - t0 < 1800:
        time.sleep(20)
        for cuenta in list(pend):
            rc, so, se = kg(cuenta, ['kernels', 'status', cuenta + '/' + SLUG], timeout=60)
            st = estado_de(so + ' ' + se)
            if not st:
                fallos[cuenta] += 1
                if fallos[cuenta] > 15:
                    final[cuenta] = 'estado_ilegible'
                    pend.remove(cuenta)
                    log('FINAL', cuenta, 'estado_ilegible')
                continue
            fallos[cuenta] = 0
            if any(k in st for k in ['complete', 'error', 'cancel']):
                final[cuenta] = st
                pend.remove(cuenta)
                log('FINAL', cuenta, st, 'seg_desde_push=' + str(round(time.time() - t0, 1)))
    for cuenta, d in CUENTAS:
        kg(cuenta, ['kernels', 'output', cuenta + '/' + SLUG, '-p', os.path.join(BASE, 'out_' + d)], timeout=180)
        kg(cuenta, ['kernels', 'pull', cuenta + '/' + SLUG, '-p', os.path.join(BASE, 'pull_' + d)], timeout=120)
        carpeta = os.path.join(BASE, 'pull_' + d)
        for f in (sorted(os.listdir(carpeta)) if os.path.isdir(carpeta) else []):
            log('MD5_PULL', cuenta, f, md5(os.path.join(carpeta, f)))
        kg(cuenta, ['quota', '--csv'])
    time.sleep(120)
    for cuenta, d in CUENTAS:
        kg(cuenta, ['quota', '--csv'])
    log('FIN', json.dumps(final, sort_keys=True), 'pendientes=' + ','.join(pend))


if __name__ == '__main__':
    main()
