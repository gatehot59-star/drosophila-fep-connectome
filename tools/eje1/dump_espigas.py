#!/usr/bin/env python3
"""dump_espigas.py - BRAIN, 2026-11-29. Corre UN ensayo de 009-A1 con el runner de la rama, sin modificarlo, y guarda el
tren completo de espigas (indices y ticks) y un meta con x, G y mirar. Intercepta comun_a1.huella_espigas, que el
runner llama con (i, ticks) justo despues de simular; devuelve lo mismo que la original, asi el recibo no cambia.
Uso: dump_espigas.py --manifiesto M --sha-manifiesto H --id 'R01|B|C0|900' --shiu D --comp C --conn P --units U --salida DIR
"""
import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'a1'))
import comun_a1 as C  # noqa: E402
import runner_a1 as R  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    for k in ('--manifiesto', '--sha-manifiesto', '--id', '--shiu', '--comp', '--conn', '--units', '--salida'):
        ap.add_argument(k, required=True)
    ap.add_argument('--target', default='cython')
    ap.add_argument('--code-commit', default='SIN_COMMIT')
    a = ap.parse_args()
    man, sha = R.cargar_manifiesto(a.manifiesto, a.sha_manifiesto)
    tarea = R.tareas_de(man, sha, [a.id], a)[0]
    os.makedirs(a.salida, exist_ok=True)
    base = os.path.join(a.salida, a.id.replace('|', '__'))
    original = C.huella_espigas
    capturado = {'n': 0}

    def capturar(i, ticks):
        np.savez_compressed(base + '.npz', i=np.asarray(i, dtype=np.int32), t=np.asarray(ticks, dtype=np.int32))
        capturado['n'] += 1
        return original(i, ticks)

    C.huella_espigas = capturar
    rec = R.ensayo(tarea)
    suj = tarea['sujeto']
    meta = {'id': a.id, 'estado': rec['estado'] if capturado['n'] == 1 else 'SIN_CAPTURA', 'motivo': rec.get('motivo', ''),
            'x': int(suj['x']), 'G': [int(v) for v in suj['G']], 'mirar': [int(v) for v in suj['mirar']],
            'espigas_total': rec.get('espigas_total'), 'espigas_sha256': rec.get('espigas_sha256'),
            'duracion_s': rec.get('duracion_s'), 'codeobj': (rec.get('entorno') or {}).get('codeobj')}
    json.dump(meta, open(base + '.meta.json', 'w', encoding='utf-8'), sort_keys=True)
    print('DUMP %s estado=%s total=%s sha=%s capturas=%d seg=%s' % (a.id, meta['estado'], meta['espigas_total'],
          str(meta['espigas_sha256'])[:16], capturado['n'], meta['duracion_s']), flush=True)
    raise SystemExit(0 if meta['estado'] == 'OK' else 1)


if __name__ == '__main__':
    main()
