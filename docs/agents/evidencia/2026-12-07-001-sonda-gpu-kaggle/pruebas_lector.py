# Pruebas del lector de la sonda GPU: arma carpetas falsas y exige que cada guardia de rojo cuando debe.
# Uso: python3 pruebas_lector.py <carpeta_de_trabajo>   (deja los lectores leer_sonda.py y leer_sonda_v2.py al lado)
import json, os, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
TMP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'fx_pruebas')
MD5 = 'd548d8863cadc253442280ce73c5161d'
SIN_GPU = {'nvidia_smi_rc': None, 'cuda_disponible': False, 'n_gpu': 0, 'veredicto': 'SIN_GPU_USABLE'}
CON_GPU = {'nvidia_smi_rc': 0, 'cuda_disponible': True, 'n_gpu': 1, 'dif_max_f64': 0.0, 'tflops_fp32': 4.1,
           'veredicto': 'GPU_USABLE'}


def log_de(nombre_pull, md5_pull, usado_despues):
    L = ['2026-12-07T18:00:00Z INICIO pid=1',
         '2026-12-07T18:00:00Z MD5_LOCAL fabiomurillohot ' + MD5,
         '2026-12-07T18:00:01Z CMD fabiomurillohot quota --csv rc=0 seg=3.0',
         '2026-12-07T18:00:01Z OUT resource,used,remaining,total,refreshAt',
         'GPU,0.03h,29.97h,30.00h,2026-12-12T00:00:00',
         '2026-12-07T18:00:02Z MD5_LOCAL abrahammendieta ' + MD5,
         '2026-12-07T18:00:03Z CMD abrahammendieta quota --csv rc=0 seg=3.0',
         '2026-12-07T18:00:03Z OUT resource,used,remaining,total,refreshAt',
         'GPU,1.52h,28.48h,30.00h,2026-12-12T00:00:00',
         '2026-12-07T18:03:00Z FINAL fabiomurillohot kernelworkerstatus.complete seg_desde_push=150.0',
         '2026-12-07T18:03:00Z FINAL abrahammendieta kernelworkerstatus.error seg_desde_push=150.0',
         '2026-12-07T18:03:10Z MD5_PULL fabiomurillohot ' + nombre_pull + ' ' + md5_pull,
         '2026-12-07T18:03:11Z CMD fabiomurillohot quota --csv rc=0 seg=3.0',
         '2026-12-07T18:03:11Z OUT resource,used,remaining,total,refreshAt',
         'GPU,' + usado_despues + 'h,29.93h,30.00h,2026-12-12T00:00:00',
         '2026-12-07T18:03:12Z CMD abrahammendieta quota --csv rc=0 seg=3.0',
         '2026-12-07T18:03:12Z OUT resource,used,remaining,total,refreshAt',
         'GPU,1.52h,28.48h,30.00h,2026-12-12T00:00:00']
    return chr(10).join(L) + chr(10)


def armar(nombre_pull='sonda-gpu-20261207.py', md5_pull=MD5, usado='0.07', kernel=CON_GPU,
          control=SIN_GPU, control_como='stdout'):
    if os.path.isdir(TMP):
        shutil.rmtree(TMP)
    os.makedirs(os.path.join(TMP, 'out_fabio'))
    os.makedirs(os.path.join(TMP, 'control_taller'))
    open(os.path.join(TMP, 'lanzar.log'), 'w').write(log_de(nombre_pull, md5_pull, usado))
    json.dump(kernel, open(os.path.join(TMP, 'out_fabio', 'sonda_gpu.json'), 'w'))
    if control is not None and control_como == 'archivo':
        json.dump(control, open(os.path.join(TMP, 'control_taller', 'sonda_gpu.json'), 'w'))
    if control is not None and control_como == 'stdout':
        open(os.path.join(TMP, 'control_taller', 'salida.txt'), 'w').write(
            'SONDA_JSON ' + json.dumps(control, sort_keys=True) + chr(10) + 'PermissionError' + chr(10))


def leer(lector):
    r = subprocess.run([sys.executable, os.path.join(AQUI, lector), TMP], capture_output=True, text=True)
    return json.loads(r.stdout)['veredicto']


CASOS = [
    ('v2 verde: fuente con nombre de slug, control por stdout', 'leer_sonda_v2.py', {}, 'PASA'),
    ('v2 rojo: fuente distinta', 'leer_sonda_v2.py', {'md5_pull': '1' * 32}, 'NO_PASA'),
    ('v2 rojo: la cuota no se movio', 'leer_sonda_v2.py', {'usado': '0.03'}, 'NO_PASA'),
    ('v2 rojo: tflops de CPU', 'leer_sonda_v2.py', {'kernel': dict(CON_GPU, tflops_fp32=0.3)}, 'NO_PASA'),
    ('v2 rojo: sin cuda', 'leer_sonda_v2.py', {'kernel': dict(CON_GPU, cuda_disponible=False)}, 'NO_PASA'),
    ('v2 invalido: el control del taller dice GPU', 'leer_sonda_v2.py', {'control': CON_GPU}, 'INVALIDO_sin_control_rojo'),
    ('v2 invalido: no hay control', 'leer_sonda_v2.py', {'control': None}, 'INVALIDO_sin_control_rojo'),
    ('v2 verde: control como archivo', 'leer_sonda_v2.py', {'control_como': 'archivo'}, 'PASA'),
    ('v1 falso rojo: no ve la fuente con nombre de slug', 'leer_sonda.py', {'control_como': 'archivo'}, 'NO_PASA'),
    ('v1 falso rojo: no lee el control por stdout', 'leer_sonda.py', {}, 'INVALIDO_sin_control_rojo'),
    ('v1 verde con los nombres que suponia', 'leer_sonda.py', {'nombre_pull': 'sonda_gpu.py', 'control_como': 'archivo'}, 'PASA'),
]

fallas = 0
for nombre, lector, kw, esperado in CASOS:
    armar(**kw)
    obtenido = leer(lector)['fabiomurillohot']
    ok = obtenido == esperado
    fallas += 0 if ok else 1
    print(('PASS' if ok else 'FAIL') + ' | ' + nombre + ' | esperado ' + esperado + ' | obtenido ' + obtenido)
shutil.rmtree(TMP)
print('RESUMEN ' + str(len(CASOS) - fallas) + ' de ' + str(len(CASOS)) + ' PASS')
sys.exit(1 if fallas else 0)
