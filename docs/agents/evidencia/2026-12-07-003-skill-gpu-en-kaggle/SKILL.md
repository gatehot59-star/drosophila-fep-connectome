---
category: Code & Development
description: 'Usar antes de correr algo con GPU en Kaggle o de concluir que no hay GPU: receta medida desde brain-env y sus trampas.'
name: GPU en Kaggle
source: https://app.clickup.com/90171457413/ai/skills/1dfutbf2yrh
---

La fuente de esta receta es `docs/agents/KAGGLE-GPU.md` en `gatehot59-star/drosophila-fep-connectome` (main), medida el 2026-12-07; la evidencia está en las respuestas 2026-12-07-001 y 2026-12-07-002 de `docs/agents/respuestas/`. Leé ese archivo antes de lanzar algo caro. Si contradice a esta skill, manda el archivo, y avisale a Abraham que la skill quedó vieja.

Por qué existe: el 7-dic una instancia de Brain concluyó que «Kaggle no deja usar la GPU» mientras sus propios kernels imprimían «GPU: Tesla T4». La GPU estaba. Lo que confundía era una cola larga en una de las cuentas y no mirar adentro del kernel.

## Receta

1. **Corré desde brain-env**, el shell de Python que da el gateway MUDH (servicio build). El servicio kaggle del gateway sólo busca y baja datasets, competencias y modelos: no lanza kernels. El sandbox de ClickUp no tiene red, así que de ahí tampoco.
2. **Elegí la cuenta con el envoltorio.** Toma el token del pool `/workspace/kaggle.json` y lo pasa por variable de entorno; `/root/.kaggle` no existe.

   ```plain
   python3 /workspace/kaggle-cli/kaggle_account.py fabiomurillohot <comando de kaggle>
   python3 /workspace/kaggle-cli/kaggle_account.py abrahammendieta <comando de kaggle>
   ```

   fabiomurillohot es para Mojo Absoluto; abrahammendieta, para el trabajo propio de Abraham. No mezcles proyectos entre cuentas y no imprimas tokens.
3. **En la metadata del kernel** (kernel-metadata.json): `"enable_gpu": true`, `"machine_shape": "NvidiaTeslaT4"`, `"is_private": true`, y un `id` de la forma `cuenta/slug` donde el slug es el `title` en minúsculas con guiones. Si no coinciden, Kaggle devuelve 403 y parece un problema de permisos.
4. **Lanzá, poleá y bajá:**

   ```plain
   ... kernels push -p <carpeta> --accelerator NvidiaTeslaT4 -t 600
   ... kernels status <cuenta>/<slug>             (cada 15 a 20 s)
   ... kernels output <cuenta>/<slug> -p <carpeta>
   ... kernels pull <cuenta>/<slug> -p <carpeta>  (la fuente que corrió; viene con el nombre del slug)
   ... quota --csv
   ```

   El `-t` pone un tope de segundos de corrida, para que un kernel colgado no se coma la cuota.
5. **Confirmá la GPU adentro del kernel:** que imprima `nvidia-smi` y `torch.cuda.is_available()`. Un COMPLETE sólo dice que terminó, y una corrida en CPU termina igual. La sonda `docs/agents/evidencia/2026-12-07-001-sonda-gpu-kaggle/sonda_gpu.py` sirve de primer paso y de control.

## Antes de decir «no hay GPU»

- **QUEUED no es un error.** El 7-dic una sesión de fabiomurillohot quedó en cola más de 30 min mientras la misma sonda en abrahammendieta arrancaba en 17 s. Probá la otra cuenta y declaralo; la causa de esa cola no está medida.
- **La cuota no ve sesiones cortas:** su resolución es 0,01 h (36 s). Que no se mueva después de una corrida de 45 s no prueba nada.
- **No detectes Kaggle porque exista la carpeta /kaggle/working:** también existe en el taller y no se puede escribir. Usá `os.access` con `W_OK`.
- **La web de Kaggle por navegador no está medida.** Si algo falla por ahí, no lo generalices a la API.

## Qué da, medido el 7-dic

Cada sesión NvidiaTeslaT4 trae **dos Tesla T4** de 15 GB, con CUDA 13.0, Python 3.13, torch 2.11.0+cu130, cupy 14, 4 CPU y 31 GiB de RAM: unos 4 TFLOPS en fp32 y 27 en fp16 por T4. Hay 30 h de GPU por semana por cuenta, y se renuevan el sábado 00:00 UTC (viernes 21:00 ART). El torch de la imagen no incluye sm_60, así que no pidas P100 (inferido del arch_list, no probado).

## Qué no está medido

Dos sesiones a la vez en la misma cuenta, sesiones largas (tope de 9 a 12 h), TPU y el uso por la web. Si tu tarea depende de eso, medilo con una sonda chica antes de lanzar lo caro.
