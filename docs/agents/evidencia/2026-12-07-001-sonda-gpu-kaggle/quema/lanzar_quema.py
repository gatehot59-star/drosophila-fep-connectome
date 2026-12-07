# Lanzador de la quema de GPU 2026-12-07, solo en fabiomurillohot: la primera sonda corrio en 2 T4 pero
# su cuota no se movio (0,03 h antes, despues y a los 5 min), y una sesion de unos 45 s queda por debajo
# de la resolucion de 0,01 h. Esta corrida dura unos 4 min para que el testigo de cobro pueda dar rojo.
# Criterio fijado antes de correr: delta de GPU usada >= 0,05 h VERDE; = 0 ROJO; entre medio PARCIAL.
import hashlib, json, os, subprocess, time

BASE = '/workspace/sonda-gpu-20261207/quema'
W = '/workspace/kaggle-cli/kaggle_account.py'
CUENTA = 'fabiomurillohot'
SLUG = 'quema-gpu-20261207'
LOG = os.path.join(BASE, 'lanzar_quema.log')


def ahora():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def log(*a):
    with open(LOG, 'a') as fh:
        fh.write(ahora() + ' ' + ' '.join(str(x) for x in a) + chr(10))


def limpio(s):
    return chr(10).join(l for l in s.split(chr(10)) if 'outdated' not in l).strip()


def kg(args, timeout=120):
    t = time.time()
    try:
        r = subprocess.run(['python3', W, CUENTA] + args, capture_output=True, text=True, timeout=timeout)
        rc, so, se = r.returncode, limpio(r.stdout), limpio(r.stderr)
    except subprocess.TimeoutExpired:
        rc, so, se = 'TIMEOUT', '', ''
    log('CMD', CUENTA, ' '.join(args), 'rc=' + str(rc), 'seg=' + str(round(time.time() - t, 1)))
    if so:
        log('OUT', so[:3000])
    if se:
        log('ERR', se[:1500])
    return rc, so, se


def usado(so):
    for l in so.split(chr(10)):
        if l.startswith('GPU,'):
            return float(l.split(',')[1].rstrip('h'))
    return None


def main():
    log('INICIO', 'pid=' + str(os.getpid()))
    log('MD5_LOCAL', CUENTA, hashlib.md5(open(os.path.join(BASE, 'kernel', 'quemar_gpu.py'), 'rb').read()).hexdigest())
    u0 = usado(kg(['quota', '--csv'])[1])
    rc, so, se = kg(['kernels', 'push', '-p', os.path.join(BASE, 'kernel'), '--accelerator', 'NvidiaTeslaT4',
                     '-t', '600'], timeout=180)
    final = 'push_fallo'
    if 'successfully pushed' in (so + ' ' + se).lower():
        t0 = time.time()
        fallos = 0
        while time.time() - t0 < 1500:
            time.sleep(20)
            rc, so, se = kg(['kernels', 'status', CUENTA + '/' + SLUG], timeout=60)
            t = (so + ' ' + se).lower()
            st = t.split('has status')[-1].strip() if 'has status' in t else ''
            if not st:
                fallos += 1
                if fallos > 15:
                    final = 'estado_ilegible'
                    break
                continue
            fallos = 0
            if any(k in st for k in ['complete', 'error', 'cancel']):
                final = st
                break
    log('FINAL', CUENTA, final)
    kg(['kernels', 'output', CUENTA + '/' + SLUG, '-p', os.path.join(BASE, 'out')], timeout=180)
    kg(['kernels', 'pull', CUENTA + '/' + SLUG, '-p', os.path.join(BASE, 'pull')], timeout=120)
    carpeta = os.path.join(BASE, 'pull')
    for f in (sorted(os.listdir(carpeta)) if os.path.isdir(carpeta) else []):
        log('MD5_PULL', CUENTA, f, hashlib.md5(open(os.path.join(carpeta, f), 'rb').read()).hexdigest())
    u1 = usado(kg(['quota', '--csv'])[1])
    time.sleep(120)
    u2 = usado(kg(['quota', '--csv'])[1])
    serie = [u0, u1, u2]
    delta = round(u2 - u0, 2) if (u0 is not None and u2 is not None) else None
    testigo = 'NO_MEDIDO' if delta is None else ('VERDE' if delta >= 0.05 else ('ROJO' if delta == 0 else 'PARCIAL'))
    log('CUOTA', json.dumps({'serie_h': serie, 'delta_h': delta, 'testigo_cobro': testigo}, sort_keys=True))
    log('FIN', final)


if __name__ == '__main__':
    main()
