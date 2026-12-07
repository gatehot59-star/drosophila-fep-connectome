# Segunda sonda en abrahammendieta, 7-dic: la quema de fabiomurillohot lleva mas de 30 min en QUEUED.
# Si esta arranca enseguida, la cola es de esa cuenta o de esa sesion, no de Kaggle entero. Misma sonda (md5 d548d886).
import hashlib, os, subprocess, time

BASE = '/workspace/sonda-gpu-20261207'
W = '/workspace/kaggle-cli/kaggle_account.py'
C = 'abrahammendieta'
REF = C + '/sonda-gpu-20261207'
LOG = os.path.join(BASE, 'abraham_v2.log')


def ahora():
    return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())


def log(*a):
    with open(LOG, 'a') as fh:
        fh.write(ahora() + ' ' + ' '.join(str(x) for x in a) + chr(10))


def kg(args, timeout=120):
    try:
        r = subprocess.run(['python3', W, C] + args, capture_output=True, text=True, timeout=timeout)
        txt = chr(10).join(l for l in (r.stdout + r.stderr).split(chr(10)) if l.strip() and 'outdated' not in l)
        rc = r.returncode
    except subprocess.TimeoutExpired:
        txt, rc = '', 'TIMEOUT'
    log('CMD', ' '.join(args), 'rc=' + str(rc))
    if txt:
        log('OUT', txt[:2500])
    return txt


log('INICIO', 'md5_local', hashlib.md5(open(os.path.join(BASE, 'abraham', 'sonda_gpu.py'), 'rb').read()).hexdigest())
kg(['quota', '--csv'])
kg(['kernels', 'push', '-p', os.path.join(BASE, 'abraham'), '--accelerator', 'NvidiaTeslaT4', '-t', '600'], timeout=180)
t0 = time.time()
final = 'sin_terminar_en_20_min'
primero = None
while time.time() - t0 < 1200:
    time.sleep(15)
    s = kg(['kernels', 'status', REF], timeout=60).lower()
    if 'has status' not in s:
        continue
    st = s.split('has status')[-1].strip()
    if 'running' in st and primero is None:
        primero = round(time.time() - t0, 1)
        log('PRIMER_RUNNING_seg', primero)
    if any(k in st for k in ['complete', 'error', 'cancel']):
        final = st
        break
log('FINAL', final, 'seg=' + str(round(time.time() - t0, 1)))
if 'complete' in final:
    kg(['kernels', 'output', REF, '-p', os.path.join(BASE, 'out_abraham_v2')], timeout=180)
    kg(['kernels', 'pull', REF, '-p', os.path.join(BASE, 'pull_abraham_v2')], timeout=120)
    d = os.path.join(BASE, 'pull_abraham_v2')
    for f in (sorted(os.listdir(d)) if os.path.isdir(d) else []):
        log('MD5_PULL', f, hashlib.md5(open(os.path.join(d, f), 'rb').read()).hexdigest())
kg(['quota', '--csv'])
log('FIN')
