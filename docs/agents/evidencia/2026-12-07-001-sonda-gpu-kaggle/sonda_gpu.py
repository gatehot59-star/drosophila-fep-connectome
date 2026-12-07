# Sonda GPU 2026-12-07: dice si este runtime tiene una GPU usable, con numeros.
# Sin barras invertidas ni comillas dobles a proposito (transporte del taller).
import json, os, platform, subprocess, sys, time

T0 = time.time()
R = {}
R['utc_inicio'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
R['python'] = sys.version.split()[0]
R['plataforma'] = platform.platform()
R['cpus'] = os.cpu_count()
try:
    with open('/proc/meminfo') as fh:
        for linea in fh:
            if linea.startswith('MemTotal'):
                R['ram_total_gib'] = round(int(linea.split()[1]) / 2**20, 2)
except Exception as e:
    R['ram_exc'] = repr(e)[:200]


def correr(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return r.returncode, r.stdout.strip(), r.stderr.strip()[:400]
    except Exception as e:
        return None, '', repr(e)[:400]


rc, so, se = correr(['nvidia-smi', '--query-gpu=name,memory.total,driver_version,compute_cap', '--format=csv,noheader'])
R['nvidia_smi_rc'] = rc
R['nvidia_smi'] = so
R['nvidia_smi_err'] = se
rc2, so2, se2 = correr(['nvidia-smi'])
print('----- nvidia-smi completo')
print(so2 if so2 else se2)

try:
    import torch
    R['torch'] = torch.__version__
    R['torch_cuda'] = torch.version.cuda
    R['cuda_disponible'] = bool(torch.cuda.is_available())
    R['n_gpu'] = torch.cuda.device_count() if R['cuda_disponible'] else 0
    if R['cuda_disponible']:
        R['gpus'] = []
        for i in range(R['n_gpu']):
            pr = torch.cuda.get_device_properties(i)
            R['gpus'].append({'nombre': pr.name, 'mem_gib': round(pr.total_memory / 2**30, 2),
                              'cc': str(pr.major) + '.' + str(pr.minor), 'sm': pr.multi_processor_count})
        try:
            R['arch_list'] = torch.cuda.get_arch_list()
        except Exception as e:
            R['arch_list_exc'] = repr(e)[:200]
        dev = torch.device('cuda:0')
        # exactitud: el mismo producto en GPU y en CPU, en float64
        g = torch.Generator().manual_seed(20261207)
        a = torch.randn(512, 512, dtype=torch.float64, generator=g)
        b = torch.randn(512, 512, dtype=torch.float64, generator=g)
        ref = a @ b
        gpu = (a.to(dev) @ b.to(dev)).cpu()
        R['dif_max_f64'] = float((gpu - ref).abs().max())
        # rendimiento: producto de matrices 4096 en fp32 y fp16
        for dt, nom in [(torch.float32, 'fp32'), (torch.float16, 'fp16')]:
            n = 4096
            x = torch.randn(n, n, device=dev, dtype=dt)
            y = torch.randn(n, n, device=dev, dtype=dt)
            for _ in range(3):
                z = x @ y
            torch.cuda.synchronize()
            reps = 20
            t = time.time()
            for _ in range(reps):
                z = x @ y
            torch.cuda.synchronize()
            R['tflops_' + nom] = round(2 * n ** 3 * reps / (time.time() - t) / 1e12, 2)
        # memoria: reservar y escribir 12 GiB
        try:
            bloque = torch.empty(int(12 * 2**30 // 4), dtype=torch.float32, device=dev)
            bloque.fill_(1.0)
            torch.cuda.synchronize()
            R['reserva_12gib'] = 'OK'
            del bloque
        except Exception as e:
            R['reserva_12gib'] = 'FALLA ' + repr(e)[:200]
        R['mem_pico_gib'] = round(torch.cuda.max_memory_allocated() / 2**30, 2)
except Exception as e:
    R['torch_exc'] = repr(e)[:400]

try:
    import cupy
    R['cupy'] = cupy.__version__
    R['cupy_n_gpu'] = int(cupy.cuda.runtime.getDeviceCount())
    R['cupy_suma'] = float(cupy.arange(1000, dtype=cupy.float64).sum())
except Exception as e:
    R['cupy_exc'] = repr(e)[:300]


def veredicto(r):
    ok = (r.get('nvidia_smi_rc') == 0 and r.get('cuda_disponible') is True and r.get('n_gpu', 0) >= 1
          and r.get('dif_max_f64', 1.0) < 1e-9 and r.get('tflops_fp32', 0) > 1.0)
    return 'GPU_USABLE' if ok else 'SIN_GPU_USABLE'


R['veredicto'] = veredicto(R)
R['seg_total'] = round(time.time() - T0, 2)
texto = json.dumps(R, sort_keys=True)
print('SONDA_JSON ' + texto)
destino = '/kaggle/working' if os.path.isdir('/kaggle/working') else '.'
with open(os.path.join(destino, 'sonda_gpu.json'), 'w') as fh:
    fh.write(texto)
