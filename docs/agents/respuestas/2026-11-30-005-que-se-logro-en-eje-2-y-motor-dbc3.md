# 2026-11-30-005 · Qué se logró en el eje 2 y con el motor DBC3

## Pedido

Informar qué se logró con el eje 2 y con la búsqueda del motor original de DBC3.

## Herramientas y máquina

- GitHub: lectura del contexto vivo, commits y evidencia disponible.
- Búsqueda de Kaggle ejecutada desde la portátil mediante el gateway del host.
- Compilación y paridad del C v4.0 ejecutadas en la portátil, con GCC 8.3.0.
- No se usó GPU ni cuota de Kaggle para la paridad.

## Qué se midió

### Eje 2

El intento 1 del eje temporal ejecutó la matriz sellada de 32 celdas. El humo de controles pasó, pero sólo 2 de las 4 tareas superaron el control de resolubilidad. Veredicto correcto: SIN VEREDICTO, no éxito ni refutación del eje.

### Motor DBC3

El barrido inspeccionó 166 kernels de las dos cuentas de Kaggle y encontró el motor C v4.0 completo dentro de un notebook privado de febrero, con `dbc3.h`, configuración, pesos, paso recurrente, votación y carga.

La paridad contra pesos entrenados y una traza PyTorch pasó en la portátil:

- configuración MEDIUM: 6.888 parámetros;
- configuración PROD: 7.560 parámetros;
- error máximo de logits: 9,5367432e-07;
- error máximo de h_m: 4,7683716e-07;
- NaN: ninguno.

Los tres controles negativos produjeron diferencias grandes, como debían: entrada barajada 6,3310486; logits en cero 4,9801269; pesos rotados un float 5,1083216.

## Evidencia cruda y trazabilidad

- El sello previo de paridad quedó en `docs/agents/respuestas/evidencia/2026-11-30-005/SELLO-paridad-dbc3-v4.md`, commit `7c8598fb`.
- La herramienta de barrido quedó en `docs/agents/respuestas/evidencia/2026-11-30-005/sweep2.py`, commit `5850ae51`, autoprueba 12/12 PASS.
- El contexto vivo registra que la paridad positiva pasó y que los controles negativos dieron FAIL esperado.
- El intento 1 del eje 2 está documentado en `docs/agents/respuestas/2026-11-30-001-eje-2-intento-1-sin-veredicto-dos-de-cuatro-tareas-no-resueltas.md`.

## Archivos generados

Este recibo queda en `docs/agents/respuestas/2026-11-30-005-que-se-logro-en-eje-2-y-motor-dbc3.md`.

## NO MEDIDO

- El motor no fue integrado todavía en `dualbrain`.
- No hubo compilación, linkeo, ejecución ni medición de RAM en un ESP32 físico.
- La extracción de `example.c` quedó truncada y no compila; el header sí pasó.
- La paridad y sus logs completos todavía deben copiarse formalmente al repositorio como evidencia reproducible.
- No está decidido si el v4.0 reemplaza al header reconstruido de octubre o convive como versión histórica.
- El eje 2 necesita un intento 2 con un control positivo de cableado y criterios revisados.

## Método

Acción delicada: no. Documento y evidencia de estado; no se tocó código de producto ni se lanzó una nueva corrida.
Máquina: portátil para las mediciones históricas; GitHub para el registro.
Artefactos: este archivo más los archivos enlazados arriba.
