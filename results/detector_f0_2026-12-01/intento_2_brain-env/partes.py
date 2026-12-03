#!/usr/bin/env python3
# partes.py : parte y une resultados.json del intento 2 sin perder un byte.
# El conector de GitHub solo acepta texto pegado y el original mide 145.688 bytes porque json.dump
# lo escribio con una sangria por nivel. Aca va el mismo contenido sin esa sangria, en cinco JSON validos.
#   partes.py partir resultados.json DIR   escribe resultados.K0.json ... y resultados.resto.json
#   partes.py unir DIR salida.json         rearma el original y comprueba su md5
import hashlib
import json
import os
import sys
from collections import OrderedDict

MD5 = '28ad0ddd31d2e75d5fc59d8fd648a8a1'


def compacto(o, n=0):
    # un renglon por clave; las listas van enteras en su renglon
    if isinstance(o, dict) and o:
        s = ' ' * n
        cuerpo = ',\n'.join(s + json.dumps(k) + ':' + compacto(v, n + 1) for k, v in o.items())
        return '{\n' + cuerpo + '\n' + ' ' * max(n - 1, 0) + '}'
    return json.dumps(o, separators=(',', ':'))


def leer(ruta):
    with open(ruta) as f:
        return json.load(f, object_pairs_hook=OrderedDict)


def escribir(ruta, o):
    with open(ruta, 'w') as f:
        f.write(compacto(o) + '\n')


def main():
    if len(sys.argv) == 4 and sys.argv[1] == 'partir':
        j = leer(sys.argv[2])
        conds = list(j['resultados']['cond'])
        for k in conds:
            escribir(os.path.join(sys.argv[3], 'resultados.%s.json' % k), j['resultados']['cond'][k])
        resto = OrderedDict(j)
        resto['resultados'] = OrderedDict((k, conds if k == 'cond' else v) for k, v in j['resultados'].items())
        escribir(os.path.join(sys.argv[3], 'resultados.resto.json'), resto)
        print('partido en %d archivos' % (len(conds) + 1))
        return 0
    if len(sys.argv) == 4 and sys.argv[1] == 'unir':
        j = leer(os.path.join(sys.argv[2], 'resultados.resto.json'))
        j['resultados']['cond'] = OrderedDict(
            (k, leer(os.path.join(sys.argv[2], 'resultados.%s.json' % k))) for k in j['resultados']['cond'])
        with open(sys.argv[3], 'w') as f:
            json.dump(j, f, indent=1)
        with open(sys.argv[3], 'rb') as f:
            m = hashlib.md5(f.read()).hexdigest()
        print('md5 %s %s' % (m, 'IGUAL AL ORIGINAL' if m == MD5 else 'DISTINTO DEL ORIGINAL'))
        return 0 if m == MD5 else 1
    print('uso: partes.py partir resultados.json DIR | partes.py unir DIR salida.json')
    return 2


if __name__ == '__main__':
    sys.exit(main())
