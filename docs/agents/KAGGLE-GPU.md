# Kaggle con GPU desde Brain · cómo se usa (medido el 2026-12-07)

**Por qué existe:** una instancia de Brain concluyó que «Kaggle no deja usar la GPU». Medido el 7-dic: la GPU anda por la API en las dos cuentas, y los kernels de esa misma instancia corrieron en una Tesla T4 (respuestas/2026-12-07-002). Esta es la receta que funcionó y las trampas que hacen creer que no.

## La receta

1. **Dónde:** en brain-env, por el gateway MUDH, servicio build (herramienta python). El servicio kaggle del gateway sólo busca y baja datasets, competencias y modelos: **no empuja kernels**. El sandbox de ClickUp no tiene red.
2. **Credencial:** el pool /workspace/kaggle.json, una lista con las dos cuentas. /root/.kaggle no existe. La cuenta se elige con el envoltorio, que pone KAGGLE_API_TOKEN y KAGGLE_USERNAME (kaggle CLI 2.2.4). Nunca imprimir el token.

```plain
python3 /workspace/kaggle-cli/kaggle_account.py fabiomurillohot <comando de kaggle>
python3 /workspace/kaggle-cli/kaggle_account.py abrahammendieta <comando de kaggle>
```

3. **Metadata** (kernel-metadata.json en la carpeta del kernel): enable_gpu true, machine_shape NvidiaTeslaT4, is_private true, y un id cuenta/slug donde el slug es el title en minúsculas con guiones. Ejemplo que corrió: docs/agents/evidencia/2026-12-07-001-sonda-gpu-kaggle/fabio/kernel-metadata.json.
4. **Empujar, polear, bajar:**

```plain
... kernels push -p <carpeta> --accelerator NvidiaTeslaT4 -t 600
... kernels status <cuenta>/<slug>        (cada 15 a 20 s, hasta COMPLETE, ERROR o CANCEL)
... kernels output <cuenta>/<slug> -p <carpeta>
... kernels pull <cuenta>/<slug> -p <carpeta>   (la fuente que corrió; Kaggle la nombra con el slug)
... quota --csv
```

5. **Cuota:** 30 h por semana por cuenta; se renueva el sábado 00:00 UTC (viernes 21:00 ART).

## Qué da

Cada sesión NvidiaTeslaT4 trae **dos Tesla T4** de 15.360 MiB: driver 580.178.04, CUDA 13.0, Python 3.13.16, torch 2.11.0+cu130, cupy 14.0.1, 4 CPU y 31 GiB de RAM. Por T4, unos 4 TFLOPS en fp32 y 27 en fp16 (producto 4096×4096). El torch de la imagen compila para sm_75 a sm_120: **una P100 (sm_60) no sirve con ese torch** (inferido del arch_list, no probado).

## Las trampas que hacen creer que «no hay GPU»

- **COMPLETE no prueba GPU.** El kernel tiene que imprimir nvidia-smi y torch.cuda.is_available(); sin eso, una corrida en CPU se ve igual. Primer paso recomendado: la sonda docs/agents/evidencia/2026-12-07-001-sonda-gpu-kaggle/sonda_gpu.py.
- **QUEUED no es error.** El 7-dic una sesión de fabiomurillohot quedó en QUEUED 69 de 69 lecturas (17:54Z a 18:19Z, y seguía así a las 18:27Z) mientras la misma sonda en abrahammendieta pasó a RUNNING en 16,7 s. Si una cuenta queda en cola, probar la otra. La causa de esa cola no está medida.
- **La cuota no ve sesiones cortas.** Resolución 0,01 h = 36 s: sesiones de 30 a 45 s no la movieron. No sirve de testigo para una corrida corta.
- **/kaggle/working existe también en el taller** y no se puede escribir: no sirve para detectar si estás en Kaggle; usar os.access con W_OK.
- **El 403 puede ser el slug, no el permiso** (MANIFIESTO-KAGGLE.md).
- **La web de Kaggle por navegador no se midió.** Todo lo de acá es la API desde brain-env.

## NO MEDIDO

Dos sesiones GPU a la vez en la misma cuenta; sesiones largas (tope de 9 a 12 h); la P100; la TPU; el uso por la web. GPU con internet prendido: no en sondas propias, sí en los kernels de la otra instancia (enable_internet true y T4).
