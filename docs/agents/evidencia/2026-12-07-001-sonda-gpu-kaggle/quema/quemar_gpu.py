# Quema de GPU 2026-12-07: 240 s de productos fp16 en todas las GPU de la sesion, para que la cuota
# de Kaggle (resolucion 0,01 h = 36 s) tenga que moverse si la sesion se cobra. Mide iteraciones por GPU.
# Criterio fijado antes de correr, en lanzar_quema.py: cuota usada sube 0,05 h o mas = testigo de cobro VERDE;
# no sube = ROJO; sube menos = PARCIAL. Sin barras invertidas ni comillas dobles (transporte del taller).
import json, os, subprocess, time

R = {'utc_inicio': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
try:
    r = subprocess.run(['nvidia-smi', '--query-gpu=name,memory.total', '--format=csv,noheader'],
                       capture_output=True, text=True, timeout=60)
    R['nvidia_smi_rc'] = r.returncode
    R['nvidia_smi'] = r.stdout.strip()
except Exception as e:
    R['nvidia_smi_rc'] = None
    R['nvidia_smi_err'] = repr(e)[:300]
try:
    import torch
    R['cuda_disponible'] = bool(torch.cuda.is_available())
    n = torch.cuda.device_count() if R['cuda_disponible'] else 0
    R['n_gpu'] = n
    if n:
        xs = []
        for i in range(n):
            d = torch.device('cuda:' + str(i))
            xs.append((torch.randn(4096, 4096, device=d, dtype=torch.float16),
                       torch.randn(4096, 4096, device=d, dtype=torch.float16)))
        its = [0] * n
        t0 = time.time()
        while time.time() - t0 < 240:
            for i, (a, b) in enumerate(xs):
                for _ in range(10):
                    c = a @ b
                its[i] += 10
            for i in range(n):
                torch.cuda.synchronize(i)
        dur = time.time() - t0
        R['seg_quema'] = round(dur, 1)
        R['iteraciones'] = its
        R['tflops_fp16_sostenido'] = [round(2 * 4096 ** 3 * k / dur / 1e12, 2) for k in its]
except Exception as e:
    R['torch_exc'] = repr(e)[:400]
R['utc_fin'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
texto = json.dumps(R, sort_keys=True)
print('QUEMA_JSON ' + texto)
destino = '/kaggle/working' if os.access('/kaggle/working', os.W_OK) else '.'
with open(os.path.join(destino, 'quema_gpu.json'), 'w') as fh:
    fh.write(texto)
