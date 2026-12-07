# Extractos verificables para la respuesta 2026-12-07-002. Copia las lineas que deciden, sin tocarlas,
# con el tamano y el md5 del archivo completo del que salen.
import hashlib, json, os, re, shutil

B = '/workspace/sonda-gpu-20261207'
O = os.path.join(B, 'otra_instancia')
os.makedirs(O, exist_ok=True)
src_hoy = '/tmp/hoy_minimind_abraham/piloto-minimind-facturas.log'
if os.path.exists(src_hoy):
    shutil.copy(src_hoy, os.path.join(O, 'abraham_piloto_hoy.log'))
logs = [('abrahammendieta/piloto-minimind-facturas, version de hoy (lastRunTime 2026-12-07 14:27:52)', os.path.join(O, 'abraham_piloto_hoy.log')),
        ('abrahammendieta/piloto-minimind-facturas, bajado 2026-12-07T02:25Z', '/workspace/pilot-minimind/out-gpu-mendieta/piloto-minimind-facturas.log'),
        ('fabiomurillohot/piloto-minimind-facturas, bajado 2026-12-07T02:25Z', '/workspace/pilot-minimind/out-gpu-fabio/piloto-minimind-facturas.log'),
        ('fabiomurillohot/piloto-minimind-cpu, bajado 2026-12-06T19:25Z', '/workspace/pilot-minimind/out-cpu/piloto-minimind-cpu.log')]
L = []
for nombre, p in logs:
    b = open(p, 'rb').read()
    L.append('===== ' + nombre)
    L.append('archivo ' + p + ' | ' + str(len(b)) + ' B | md5 ' + hashlib.md5(b).hexdigest())
    regs = json.loads(b)
    so = ''.join(r.get('data', '') for r in regs if r.get('stream_name') == 'stdout')
    for l in so.split(chr(10)):
        if re.search('^GPU:|^dispositivo:|^modo:|^entrenamiento', l):
            L.append('  ' + l)
open(os.path.join(B, 'extracto_otra_instancia.txt'), 'w').write(chr(10).join(L) + chr(10))
q = os.path.join(B, 'quema', 'lanzar_quema.log')
b = open(q, 'rb').read()
t = b.decode().split(chr(10))
st = [l for l in t if 'has status' in l]
Q = ['===== quema: lanzar_quema.log completo ' + str(len(b)) + ' B | md5 ' + hashlib.md5(b).hexdigest()]
Q.append('lineas de estado: ' + str(len(st)) + ' | QUEUED: ' + str(sum(1 for l in st if 'QUEUED' in l)) + ' | otras: ' + str(sum(1 for l in st if 'QUEUED' not in l)))
Q.append('primera: ' + (st[0] if st else ''))
Q.append('ultima: ' + (st[-1] if st else ''))
Q.append('lineas que no son de estado, verbatim:')
Q += [l.rstrip() for l in t if l.strip() and 'has status' not in l and ' CMD fabiomurillohot kernels status ' not in l]
open(os.path.join(B, 'extracto_quema.txt'), 'w').write(chr(10).join(Q) + chr(10))
