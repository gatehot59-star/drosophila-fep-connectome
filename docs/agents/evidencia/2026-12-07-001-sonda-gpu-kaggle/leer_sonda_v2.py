# Lee la sonda GPU 2026-12-07 sin confiar en el veredicto que imprimio el kernel:
# recalcula la regla desde el JSON crudo bajado de Kaggle, compara la fuente que corrio con la local,
# saca de lanzar.log la cuota de GPU usada antes y despues, y exige el control negativo del taller.
# v2 (despues de correr, criterio PASA sin cambios): Kaggle baja la fuente con el nombre del slug
# (sonda-gpu-20261207.py), no sonda_gpu.py; y en el taller /kaggle/working existe y no se puede
# escribir, asi que el JSON del control se toma de su linea SONDA_JSON en salida.txt.
# Agrega un cotejo informativo: el JSON bajado contra la linea SONDA_JSON del log de Kaggle.
import hashlib, json, os, sys

BASE = sys.argv[1] if len(sys.argv) > 1 else '/workspace/sonda-gpu-20261207'
CUENTAS = [('fabiomurillohot', 'fabio'), ('abrahammendieta', 'abraham')]


def md5(p):
    return hashlib.md5(open(p, 'rb').read()).hexdigest()


def regla(r):
    ok = (r.get('nvidia_smi_rc') == 0 and r.get('cuda_disponible') is True and r.get('n_gpu', 0) >= 1
          and r.get('dif_max_f64', 1.0) < 1e-9 and r.get('tflops_fp32', 0) > 1.0)
    return 'GPU_USABLE' if ok else 'SIN_GPU_USABLE'


def cuotas(lineas, cuenta):
    usado, esperando = [], False
    for l in lineas:
        if ' CMD ' + cuenta + ' quota --csv' in l:
            esperando = True
        elif esperando and l.startswith('GPU,'):
            usado.append(float(l.split(',')[1].rstrip('h')))
            esperando = False
    return usado


def campo(lineas, etiqueta, cuenta):
    for l in lineas:
        partes = l.split()
        if len(partes) >= 4 and partes[1] == etiqueta and partes[2] == cuenta:
            return partes[3:]
    return None


def main():
    lineas = open(os.path.join(BASE, 'lanzar.log')).read().split(chr(10))
    res = {'cuentas': {}}
    for cuenta, d in CUENTAS:
        c = {}
        p = os.path.join(BASE, 'out_' + d, 'sonda_gpu.json')
        r = json.load(open(p)) if os.path.exists(p) else {}
        c['json_bajado'] = os.path.exists(p)
        c['veredicto_kernel'] = r.get('veredicto')
        c['veredicto_recalculado'] = regla(r)
        for k in ['nvidia_smi', 'torch', 'torch_cuda', 'n_gpu', 'gpus', 'dif_max_f64', 'tflops_fp32', 'tflops_fp16',
                  'reserva_12gib', 'mem_pico_gib', 'cupy', 'cupy_exc', 'ram_total_gib', 'cpus', 'python', 'seg_total']:
            c[k] = r.get(k)
        fin = campo(lineas, 'FINAL', cuenta)
        c['estado_final'] = fin[0] if fin else None
        loc = campo(lineas, 'MD5_LOCAL', cuenta)
        pulls = [l.split() for l in lineas if ' MD5_PULL ' + cuenta + ' ' in l and len(l.split()) >= 5
                 and l.split()[3].endswith('.py')]
        c['md5_local'] = loc[0] if loc else None
        c['md5_corrio'] = pulls[-1][-1] if pulls else None
        c['fuente_igual'] = c['md5_local'] is not None and c['md5_local'] == c['md5_corrio']
        u = cuotas(lineas, cuenta)
        c['gpu_usada_h_serie'] = u
        c['gpu_delta_h'] = round(u[-1] - u[0], 2) if len(u) >= 2 else None
        c['PASA'] = bool(c['estado_final'] and 'complete' in c['estado_final']
                         and c['veredicto_recalculado'] == 'GPU_USABLE' and c['fuente_igual']
                         and c['gpu_delta_h'] is not None and c['gpu_delta_h'] > 0)
        c['json_igual_al_log'] = None
        pl = os.path.join(BASE, 'out_' + d, 'sonda-gpu-20261207.log')
        if os.path.exists(pl):
            for reg in json.load(open(pl)):
                dato = reg.get('data', '')
                if dato.startswith('SONDA_JSON '):
                    c['json_igual_al_log'] = json.loads(dato[len('SONDA_JSON '):].strip()) == r
        res['cuentas'][cuenta] = c
    pc = os.path.join(BASE, 'control_taller', 'sonda_gpu.json')
    rc = json.load(open(pc)) if os.path.exists(pc) else None
    res['control_taller_fuente'] = 'archivo' if rc is not None else None
    ps = os.path.join(BASE, 'control_taller', 'salida.txt')
    if rc is None and os.path.exists(ps):
        for l in open(ps).read().split(chr(10)):
            if l.startswith('SONDA_JSON '):
                rc = json.loads(l[len('SONDA_JSON '):])
                res['control_taller_fuente'] = 'stdout'
    res['control_taller_existe'] = rc is not None
    res['control_taller_regla'] = regla(rc) if rc is not None else None
    res['control_taller_cuda'] = rc.get('cuda_disponible') if rc else None
    res['control_taller_torch'] = rc.get('torch') if rc else None
    res['control_taller_nvidia_smi_err'] = rc.get('nvidia_smi_err') if rc else None
    res['control_rojo_ok'] = res['control_taller_regla'] == 'SIN_GPU_USABLE'
    res['veredicto'] = {c: ('PASA' if v['PASA'] else 'NO_PASA') for c, v in res['cuentas'].items()}
    if not res['control_rojo_ok']:
        res['veredicto'] = {c: 'INVALIDO_sin_control_rojo' for c in res['cuentas']}
    texto = json.dumps(res, indent=1, sort_keys=True)
    open(os.path.join(BASE, 'lectura_sonda_v2.json'), 'w').write(texto)
    print(texto)


if __name__ == '__main__':
    main()
