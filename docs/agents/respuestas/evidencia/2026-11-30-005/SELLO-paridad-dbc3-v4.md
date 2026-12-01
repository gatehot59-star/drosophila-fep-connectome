# SELLO · Paridad del `dbc3.h` v4.0 original contra PyTorch

Escrito el 2026-11-30 a las 22:50 ART, **antes** de compilar o correr nada con ese header. Los umbrales son míos.

## Sujeto

`dbc3.h` ("DualBrain Cortex v4.0 Universal Motor"), extraído de la celda 4 del notebook privado de Kaggle `abrahammendieta/notebook3d0a395d2b` (última corrida 2026-02-28).

- ipynb: 94.383 B, md5 `29f8cae355edbe25c1656775c3d71e6d` (el mismo md5 que registra `docs/traspaso/2026-10-11/KAGGLE.md` de mojo-absoluto).
- `dbc3.h` extraído: líneas 111 a 872 de la celda, 762 líneas, 28.013 B, md5 `a4d098426a6618adba35066dffea1b9c`, blob de git `30fe00097fc401099aac225a1714b7dfbd0c920e`.
- `example.c` extraído: líneas 876 a 1026, 150 líneas, 4.457 B, md5 `c12de0b3dc43d3a0ccbbb97168ee631e`.

## Referencia (no la produje yo)

Salida del kernel `abrahammendieta/dbc3-live-serious-benchmark-2026-10-02` (cuda, torch 2.11.0+cu128), bajada de Kaggle el 2026-11-30:

- `dbc3_weights_DelayedClass.bin`: 27.552 B, md5 `f7e5019c231caeae017a8526f382d89d`.
- `dbc3_trace_DelayedClass.npz`: `input` (1,25,36) md5 `fdae9fa9e0f58f07637f0da02d9734bd`; `logits` (1,25,12) md5 `790ee5553c0969f018dee4f8a3ccb242`; `final_hm` (1,20) md5 `6c9271d99cb2902c132ed0fe87c539d3`.

## Configuración

`DBC3_CFG_MEDIUM` del propio header (d_in 36, d_out 12, h_m 20, h_r 36). Compilador: gcc 8.3.0 de la portátil, `-std=c99 -O2 -Wall -Wextra`, con libm.

## Criterio

**PASS** sólo si se cumplen todas:

1. `dbc3_weight_count(MEDIUM) == 6888` y `dbc3_weight_count(PROD) == 7560`.
2. `dbc3_init` devuelve un código no negativo.
3. En los 25 pasos, error absoluto máximo de logits menor que `1e-5`.
4. Error absoluto máximo de `h_m` final menor que `1e-5`.
5. Ningún NaN.

Cualquier otra cosa es **FAIL**, y se informa el número.

## Controles que tienen que dar rojo

Cada uno debe dar error de logits mayor o igual que `1e-2`; si alguno pasa, el instrumento no sirve y el resultado es **NO MEDIDO**:

- N1: la entrada barajada (`input_barajado.bin` del 28-nov).
- N2: logits esperados en cero (`logits_cero.bin` del 28-nov).
- N3: el vector de pesos rotado un float.

## Control de los datos

El header reconstruido en octubre (`dbc3_motor_reconstructed.h`, md5 `6199c45246ad48e2ff4261654f705069`) con los mismos archivos tiene que reproducir lo documentado el 20-oct: logits `1.90734863e-06`, `h_m` `9.53674316e-07`. Si no lo reproduce, los datos no son los de entonces y se dice.

## Lo que esta prueba no puede decir

- Nada sobre un microcontrolador: corre en x86.
- Nada sobre la configuración PROD de 48 entradas con pesos entrenados: no hay pesos de 48 a mano.
- Nada sobre los bloques y el enjambre, que están escritos contra la interfaz vieja (`dbc3_motor.h`).
- No dice que este archivo sea el `dbc3_motor.h` de la versión 3: es su sucesor, con otro nombre y otra interfaz.
