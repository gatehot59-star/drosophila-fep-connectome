# 2026-12-07-001 · Kaggle sí da GPU: dos T4 por sesión en las dos cuentas, con 29,97 h y 28,47 h libres hasta el viernes 21:00 ART

**Evidencia:** docs/agents/evidencia/2026-12-07-001-sonda-gpu-kaggle/ · **Doc de ClickUp:** página con este título en el Doc «Topo inverso», nombrada en el chat.

## Veredicto

- **Sí, podemos usar GPU, en las dos cuentas.** fabiomurillohot y abrahammendieta autenticaron y corrieron la sonda en una sesión con **2 Tesla T4** de 15.360 MiB cada una: driver 580.178.04, CUDA 13.0, Python 3.13.16, torch 2.11.0+cu130, cupy 14.0.1, 4 CPU y 31,35 GiB de RAM.
- **Cuota de esta semana:** fabiomurillohot 0,03 h usadas de 30 (29,97 libres); abrahammendieta 1,53 de 30 (28,47 libres). Se renueva el 2026-12-12T00:00:00 UTC, el viernes 11-dic a las 21:00 ART.
- **Números:** producto 4096×4096 en fp32, 4,11 y 3,78 TFLOPS; en fp16, 27,07 y 26,17 TFLOPS. Escribir 12 GiB en una T4: OK. Producto float64 en GPU contra CPU: diferencia máxima 0,0.
- **Veredicto formal, con la regla fijada antes de correr:** abrahammendieta **PASA**. fabiomurillohot **NO PASA por un solo componente**: la cuota no se movió (0,03 h antes, después y a los 5 min), con una sesión de unos 45 s contra una resolución de 0,01 h = 36 s. Todo lo demás dio verde.
- **La quema de 240 s para resolverlo quedó en cola en Kaggle:** QUEUED desde las 17:54Z hasta por lo menos las 18:06:40Z, cuando se cerró este commit. El cobro en fabiomurillohot queda **NO MEDIDO**. El lanzador sigue poleando en el taller hasta las 18:18:55Z (fila 25 de trabajos_vivos).
- **Hay cola:** las dos sondas pasaron a RUNNING en menos de 25 s; la tercera sesión, lanzada 7 min después, esperó más de 12 min. La GPU está, pero no siempre al instante.
- **P100:** el torch de la imagen compila para sm_75 a sm_120, sin sm_60, así que una P100 no correría esos kernels. Es inferencia del arch_list; no se probó.

## Pedido

Abraham, 7-dic-2026 14:34 ART: «prueva la cunta kaggle, quiero saber si podemos usar gpu». Lo leí como probar si las cuentas andan y si una sesión con GPU corre de verdad, con cuánta cuota. El pedido no nombra la cuenta y hay dos: fabiomurillohot (Mojo Absoluto, la T4 del 1-nov) y abrahammendieta (los kernels del conectoma, según MANIFIESTO-KAGGLE.md). Probé las dos, cada una con su sonda neutra, sin compartir nada entre ellas.

## Herramientas y máquina

- **brain-env:** kaggle CLI 2.2.4 y kagglesdk 0.1.37 por /workspace/kaggle-cli/kaggle_account.py, que toma el token de cada cuenta del pool /workspace/kaggle.json. Ningún token se imprimió. Ahí corrieron el lanzador, el lector y el control negativo. MemAvailable 993.716 kB a las 17:39:25Z. El bootstrap y el doctor de Tierra dieron rc 0 (BOOTSTRAP_READ, host 6c09d8604b07, 2 CPU).
- **Kaggle:** tres kernels nuevos, privados, sin internet, NvidiaTeslaT4, tope de 600 s: fabiomurillohot/sonda-gpu-20261207, abrahammendieta/sonda-gpu-20261207 y fabiomurillohot/quema-gpu-20261207. **Gastaron cuota de GPU,** por pedido de Abraham.
- **Sandbox de ClickUp:** escribir, compilar y probar los scripts (sin torch ni GPU).
- **Nexus:** lectura de proyectos (este repo figura como anterior: esto es una medición del entorno, no un cambio del proyecto, así que sigue el protocolo viejo); trabajos_vivos 23, 24 y 25; reportes.
- **GitHub:** este commit, por el conector de ClickUp.

## Qué se midió

| Afirmación | Instrumento | ¿Podía dar rojo? | Veredicto |
|---|---|---|---|
| Las dos cuentas autentican | quota --csv y kernels list, rc | Sí: el mismo CLI dio rc 1 y 404 ante un kernel ajeno en el mismo log | medido, bien |
| Hay cuota de GPU | campo de quota --csv | Sí | 29,97 h y 28,48 h antes de correr |
| La sesión trae GPU usable | sonda: nvidia-smi rc 0, torch.cuda, al menos 1 GPU, diferencia float64 menor a 1e-9, fp32 mayor a 1 TFLOPS | Sí: el mismo archivo en el taller dio SIN_GPU_USABLE (sin nvidia-smi, cuda False con torch 2.14.1+cu130) | medido, bien: 2 T4 en las dos |
| Kaggle corrió exactamente la sonda | md5 de la fuente bajada con kernels pull | Sí: con md5 distinto las pruebas dan NO_PASA | medido, bien: d548d886… en las dos |
| El veredicto no es el relato del kernel | leer_sonda_v2.py recalcula la regla desde el JSON crudo y lo coteja con la línea SONDA_JSON del log de Kaggle | Sí: 11 de 11 pruebas con cada guardia en rojo cuando debe | medido, bien |
| La sesión se cobró | GPU usada antes, al bajar la salida y a los 2 y 5 min | Con 45 s de sesión, no del todo (36 s de resolución) | abrahammendieta +0,01 h, verde débil; fabiomurillohot +0,00 h, NO MEDIDO |
| Memoria | reservar y escribir 12 GiB en cuda:0 | Sí | OK, pico 12,1 GiB |

## Evidencia cruda

Verbatim en la carpeta de evidencia: lanzar.log (cuota antes, push, RUNNING y COMPLETE, MD5_PULL, cuota después), cuota_tardia.log, out_fabio/sonda_gpu.json y out_abraham/sonda_gpu.json (lo que escribió cada kernel), control_taller/salida.txt (el control con su PermissionError) y pruebas_lector.log. Las líneas que deciden:

```plain
2026-12-07T17:46:31Z OUT resource,used,remaining,total,refreshAt
GPU,0.03h,29.97h,30.00h,2026-12-12T00:00:00
2026-12-07T17:46:35Z OUT resource,used,remaining,total,refreshAt
GPU,1.52h,28.48h,30.00h,2026-12-12T00:00:00
2026-12-07T17:47:37Z FINAL fabiomurillohot "kernelworkerstatus.complete" seg_desde_push=46.1
2026-12-07T17:47:39Z FINAL abrahammendieta "kernelworkerstatus.complete" seg_desde_push=48.2
2026-12-07T17:47:43Z MD5_PULL fabiomurillohot sonda-gpu-20261207.py d548d8863cadc253442280ce73c5161d
2026-12-07T17:47:49Z MD5_PULL abrahammendieta sonda-gpu-20261207.py d548d8863cadc253442280ce73c5161d
|   0  Tesla T4                       Off |   00000000:00:04.0 Off |                    0 |
|   1  Tesla T4                       Off |   00000000:00:05.0 Off |                    0 |
```

La lectura v2: abrahammendieta PASA, fabiomurillohot NO_PASA, control_rojo_ok true (control tomado de stdout), fuente_igual y json_igual_al_log true en las dos, cuota [1.52, 1.53, 1.53] y [0.03, 0.03, 0.03].

## Errores propios

1. **La sonda daba por hecho que /kaggle/working sólo existe en Kaggle.** En el taller existe y no se puede escribir: el control imprimió su JSON y murió con PermissionError (rc 1). Su veredicto sale de esa línea SONDA_JSON. quemar_gpu.py ya elige destino con os.access.
2. **El lector v1 buscaba la fuente bajada como sonda_gpu.py;** Kaggle la nombra con el slug. v1 dio INVALIDO en las dos, un falso rojo. v2 corrige sólo dónde busca, con la misma regla; pruebas_lector.py reproduce los dos falsos rojos de v1.
3. **Mandé dos sentencias SQL en una llamada al Nexus** y sólo corrió la primera. Lo vi al releer y repetí el INSERT solo.
4. **Puse «la cuota sube» en la regla sin hacer la cuenta:** 45 s de sesión contra 36 s de resolución.
5. **lanzar_quema.py rotula push_fallo si el sondeo se agota en cola,** aunque el push haya andado. Si su log termina así, la causa es la cola.

## Lo que contradice al inventario (no corregido)

00-ENTORNOS-Y-CAPACIDADES.md dice credencial en /root/.kaggle/kaggle.json, «GPU T4/P100» y cuota de agosto. Medido hoy: /root/.kaggle no existe (el camino es el pool /workspace/kaggle.json con los envoltorios kaggle-abraham y kaggle-fabio); cada sesión NvidiaTeslaT4 trae dos T4; el torch de la imagen no cubre sm_60. No lo corregí en los cuatro repos porque figuran como anterior en el Nexus y tocarlos es reanudarlos bajo el Flujo, algo que no se pidió.

## NO MEDIDO

- El cobro en fabiomurillohot (la quema seguía en cola al commit).
- Dos sesiones GPU a la vez en la misma cuenta.
- Los tiempos de cola en general: hay tres muestras.
- GPU con internet, TPU, sesiones largas y la P100.
- A quién se atribuye el +0,01 h de abrahammendieta: esa cuenta tuvo otros kernels hoy.
- El arranque del Flujo Pirámide (herramientas/arrancar.py no está en el taller).
- **La verificación de este commit bajando los archivos de vuelta:** no llegó a correr en este turno.

## Archivos

Commiteados en este commit, con md5 medido en el taller: sonda_gpu.py (4.224 B, d548d886…), lanzar.py (3.983 B, 46fb6be3…), leer_sonda.py (3.833 B, 5b2c8dda…), leer_sonda_v2.py (5.023 B, 2315c91f…), pruebas_lector.py (4.735 B, 2e387fcf…), pruebas_lector.log (1.006 B, c1da2c53…), lanzar.log (5.339 B, ee3a67f9…), cuota_tardia.log (372 B, fbc8680a…), control_taller/salida.txt (870 B, a2e327a5…), out_fabio/sonda_gpu.json (790 B, 2c323262…), out_abraham/sonda_gpu.json (790 B, aca45eab…), fabio/kernel-metadata.json (373 B, 523185d4…), abraham/kernel-metadata.json (373 B, 90d31b50…), quema/quemar_gpu.py (2.135 B, 859a510a…), quema/lanzar_quema.py (3.654 B, c6e9aba5…), quema/kernel/kernel-metadata.json (374 B, fbcdbbc1…).

Sólo en el taller, en /workspace/sonda-gpu-20261207/: los logs crudos de Kaggle (dcc676dc… y 6d4bfe02…), sus stdout decodificados (403ba0b6… y 970d5c1b…), el stderr (76a6cae7…), decodificar_log.py (aa296971…), lectura_v1.stdout (398af09d…), lectura_v2.stdout (9f04e246…) y vigilar_quema.py (ec43c432…, escrito en el sandbox, no lanzado).

```plain
--- METODO PROMETEO ---
Accion delicada: NO (medicion; gasto de cuota de GPU pedido por Abraham)
Modo aplicado:   LIGERO, con control negativo y pruebas del lector
Maquina:         Kaggle (2 T4 por sesion) + brain-env + sandbox
Rubrica:         sin rubrica (entrega chica)
N/A declarados:  -
Review externo:  ninguno
Instrumento:     sonda_gpu.py d548d886, kaggle quota --csv, control SIN_GPU_USABLE, 11 de 11 pruebas
Artefactos:      este archivo + pagina del Doc Topo inverso nombrada en el chat
```
