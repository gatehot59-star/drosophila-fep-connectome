# 2026-12-01-01 · Fase 0 del detector sellada y disparada: CWRU le niega los datos al runner de Actions (404) y no hubo medicion; /tmp de la portatil liberado y brain-env de vuelta

## 1. Pedido

«tengo un esp32 y tambien microfono, pero debo buscarlo y prepararlo, mientras sella y corre las pruebas diseñadas, borra los 689».

## 2. Herramientas y maquina

- Portatil (gateway host): listado y borrado de los temporales de /tmp; curl a la API publica de GitHub y a raw.githubusercontent.com para verificar md5 y seguir el run.
- brain-env (gateway build): prueba de vida.
- Sandbox: autoprueba, ensayo general sintetico, verificador, YAML.
- GitHub: sello en main (72b92fa), rama titan/detector-f0-2026-12-01 (c973db1 workflow + verificador + arnes; 7ffdf26 banco.py; fbfc33e disparo).
- Actions x64 ubuntu-24.04: run 46630175891 (gratis, repo publico).

## 3. Que se midio

| Afirmacion | Instrumento | Podia dar rojo | Estado |
|---|---|---|---|
| /tmp liberado | ls + find -delete + df | si | PASS: 698 .bcf*.so (los 689 mas 9 creados desde el conteo, uno por hora; ningun proceso los mapeaba) borrados; /tmp de 100 % a 10 % (388 MB usados) |
| brain-env vuelve | run en build | si | PASS: responde; numpy 2.5.3, scipy 1.18.1, sklearn 1.9.0, 2 nucleos |
| autoprueba del banco | banco.py --prueba | si (6 mutantes) | PASS 45/45 en 52,1 s (sandbox) |
| tuberia de punta a punta | ensayo sintetico + verificar.py | si | PASS: exit 0 en 327,9 s; verificador COINCIDE (0 fallas); C2 dio ROJO en el sintetico, como debia |
| lo subido es lo sellado | md5 desde la portatil sobre raw de GitHub y candado del runner | si | PASS: banco.py e0ff6e51, verificar.py 24ac3097, arnes.c 127688a6, cabecera 6199c452, sello c5fd1fd2 |
| entorno del runner | entorno.txt | si | python 3.12.3, numpy 2.4.6, scipy 1.18.0, sklearn 1.9.0, gcc 13.3.0, 4 nucleos |
| **la medicion sobre CWRU** | workflow | si | **NO MEDIDO**: el step de datos fallo a los 8 s con 404; compilar, autoprueba, medicion y verificador quedaron skipped |

## 4. Evidencia cruda

RESULTADO.txt del runner (commiteado por el runner en la rama):

    run=46630175891 dir=results/detector_f0_2026-12-01/intento_1 fuente=fbfc33e9f6fe71c3de2893b57eb4dd65717c092f job=failure entorno=success datos=failure cc=skipped prueba=skipped medicion=skipped verificar=skipped

md5_datos.log del runner:

    curl: (22) The requested URL returned error: 404

Misma URL desde la portatil, mismo minuto: `cwru_desde_portatil 206`. Lectura: el servidor de CWRU no le sirve los archivos a la IP del runner de Azure (o responde distinto a ese cliente); desde Argentina si. Es una hipotesis sobre la causa, no medida.

Borrado de /tmp: `antes=698 despues=0`; `tmpfs 3,9G 388M 3,5G 10% /tmp`. Detalle de autoprueba y ensayo en docs/agents/respuestas/evidencia/2026-12-01-01/.

## 5. Archivos generados

- main: evidencia/2026-12-01-01/SELLO-DETECTOR-F0.md, autoprueba.log, ensayo_sintetico.log; esta respuesta.
- rama titan/detector-f0-2026-12-01: .github/workflows/detector-f0.yml, tools/detector_f0/{banco.py, verificar.py, arnes.c, MD5-CWRU.txt, CORRER}, results/detector_f0_2026-12-01/intento_1/ (lo escribio el runner).

## 6. NO MEDIDO

- Todo veredicto de la fase 0 sobre CWRU (modo A, modo B, decision de producto). El intento 1 quedo gastado por la negativa a repetir.
- La causa exacta del 404 (geobloqueo, filtro de User-Agent o de IP).
- ensayo_sintetico_verificar.log no se commiteo (el sello lo nombra); su linea final fue VERIFICADOR: COINCIDE (0 fallas).
- CONTEXTO-motor.md no se actualizo en este turno.
- Quien genera un .bcf*.so por hora en /tmp: va a volver a llenarse (unas 3 semanas).
- ESP32 y microfono: esperando a Abraham. Ojo: CWRU es acelerometro; un microfono cambia el sensor y pide su propio banco.

## Siguiente paso propuesto

Intento 2 sin tocar el sello: correr el mismo banco.py (mismo md5) en brain-env, que ya revivio y comparte disco con la portatil donde estan los 30 .mat verificados, con las mismas versiones del sello instaladas en un venv. Alternativa: que el runner baje los datos con otro User-Agent o desde un espejo con md5 identico. Cualquiera de las dos lleva su propio CORRER/recibo.
