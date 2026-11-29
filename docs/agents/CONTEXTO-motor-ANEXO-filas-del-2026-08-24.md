# ANEXO a CONTEXTO-motor.md · filas del contexto del 24-ago que la reescritura del 29-nov no conservó

**Por qué existe:** la reescritura del `CONTEXTO-motor.md` (commit `14d7752a`, 29-nov) condensó el archivo y **dejó afuera filas**. La convención del proyecto es **cero filas de VALIDADO o REFUTADO borradas**. Esta es la lista de lo que falta, tomada de la versión del 24-ago (commit `87c407de`, que sigue en el historial). **No está recotejada contra las respuestas de octubre y noviembre.**

## Refutado o nulo que no estaba en la reescritura

| Claim | Estado del 24-ago |
|---|---|
| «`motor.py` implementa los cinco estados del producto» (mío) | **REFUTADO**: `grep` de los cinco estados = 0; sí tiene las métricas del paper (`rdi`, `region_profile`, `phase_coherence`). Mezclé producto y paper |
| «el bias entra a un `tanh` y un `LayerNorm`, no puede importar» (mío) | **CONFIRMADO a n=20**: efecto nulo (d=−0,082, p=0,797); el d=1,10 con n=6 era muestra chica |
| `enc`: `F.gelu` en el forward contra `GELU` en el `Sequential` | NULO: mismo cálculo, otro lugar (resp 019) |
| `react`, defaults `h_r=24 / h_m=8` | IDÉNTICOS (resp 019) |
| cabezas `actor`/`critic`/`log_std` a `head` | cambio de propósito, no de arquitectura |

## Medido a favor que no estaba

| Qué | Número | Fuente |
|---|---|---|
| Tests del motor complejo | 8 en verde, 0 en rojo, incluido el control del control (el método uniforme rompe el grado en 106.948 nodos) | `results/motor_ltc_complejo.log` |
| Validación del instrumento | los 4 brazos de control de `ab_cell.py` reprodujeron los 4 MSE de `ab_gate.py` a 6 decimales, desde un script escrito de cero | resp 024 |
| Gate escalar se satura abierto | `gmean` 0,970 / 0,970 / 0,964 en 3 de 4 tareas (aprende a no gatear); excepción `Gated` 0,226. El vectorial nunca colapsa a escalar | resp 023 |
| Regularidad propuesta (HIPÓTESIS ajustada a 4 puntos) | el gate vectorial gana donde la tarea es lineal en x con una referencia; la falsaría `|x|*c` con 2 refs y `x*c` con 3 refs | |
| Escape compilado | ganancia 40× contra detector vecino no cableado (LC4+LPLC2 = 0,704, LC6 = 0,017) | motor propio |
| Compilación a ESP32 | `-Os` gana a `-O2` por 460 B (34 %); ESP32 y ESP32-S3 dan el mismo tamaño; el código en target es 1,87× más chico que los 2.496 B de x86; el instrumento puede dar rojo (`int x = "roto"` da `DIO_ROJO_OK`) | resp 039 |
| Barrido de h_m | el 4,05× publicado es el **peor punto** de la curva; 3,44× de mejora, Welch p = 8,59×10⁻¹⁰ | `results/hm_sweep.log` |

## El hallazgo cross-run, con su alcance corregido (resp 047)

El brazo más congelado (42,5 % entrenable) le gana a un modelo 100 % entrenado sin estructura por 3,2× a 35× en 4 de 4. **Es ISO-ARQUITECTURA en 2 de 4** (`Gated`, `LinScale`: `h_r=26 h_m=8` en las dos corridas) **y cross-arquitectura en 2 de 4** (`MultiCue`, `CR`: 30/5 contra 26/8); **entre corridas en las cuatro**, así que el brazo D sigue haciendo falta y, **hasta que corra, no se cita como resultado**. El claim publicable hoy sobre el gate es la ablación (21,85× a 108,11×).

## Pendientes del 24-ago que no estaban

- El punto `h_m=16` del barrido **no está pareado en presupuesto** (1593 contra 1400 parámetros, +13,8 %); se cita sin tabla compartida.
- `paper_db.py` y `dualbrain_src.py` son copia byte-idéntica (md5 `8a42246b54157cbee67fe99110a7be40`), del kernel `titan-paper-dualbrain`.
- `dualbrain_bench.json` (31.527 B, md5 `1025d60b4e9521d7e4a21ed282935049`) no está commiteado; las 10 semillas individuales viven allí, no en el log.
- Un proyecto hermano usa `n_syn = sqrt(size_src × size_dst)`, que se equivoca 316.852× entre el mejor y el peor par; existe una tabla medida de 95 pares que lo reemplaza.
- Lección de método: `echo "$?"` dio `exit=0` sobre una compilación fallida; usar `if <cmd>; then ... else ... fi`.
