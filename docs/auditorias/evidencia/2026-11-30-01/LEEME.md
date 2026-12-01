# Evidencia de la auditoría 2026-11-30-01

- `celdas.txt`: las 640 semillas (4 tareas x 8 brazos x 20) del eje 2, extraídas con seis cifras significativas de `results/eje2_2026-11-29/intento_1/celdas/celda_<tarea>_<brazo>.json` en el commit `2fe330e7f55605e9e43f406ec53b63b85649a3f4` de la rama `titan/eje2-temporal-2026-11-29`. Las 32 celdas declaran `git_sha 17f0d039`, 2000 pasos y 20 semillas.
- `recalc.py`: recálculo independiente. Se corre con `python3 recalc.py` en la carpeta (numpy y scipy).
- `salida_recalc.txt`: su salida verbatim (sandbox de ClickUp, scipy 1.18.0).
- `eje1_calc.txt`: intervalo entre ensayos y estimación de precisión del instrumento alternativo del eje 1, a partir de los 12 AUC por ensayo de `results/eje1_2026-11-29/alt2_intento_1/` (rama `titan/eje1-aplicabilidad-2026-11-29`, commit `8f80ecd7`).
- `portatil_2026-11-30.txt`: lo re-medido en la portátil, con los datos sensibles omitidos a propósito.

El análisis pareado de `recalc.py` es exploratorio y no está sellado.
