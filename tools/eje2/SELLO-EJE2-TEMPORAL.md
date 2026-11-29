# SELLO-EJE2-TEMPORAL · eje 2 del banco: tareas temporales sobre el reservorio recurrente, 2026-11-29

Se sella ANTES de escribir el código y de correr nada. Es una propuesta de BRAIN, aprobada por Abraham con «eje 2»; los umbrales los fijé yo por analogía con tu sello de la respuesta 2026-10-11-008 (Welch con p <= 0,05 por tarea, 3 de 4) y se pueden enmendar ANTES de correr.

## Pregunta

Las cuatro tareas del banco de agosto no piden memoria temporal larga y el reservorio con el motivo de escape empató con su shuffle en 4 de 4 (respuesta 2026-10-11-008). El eje 2 pregunta: **con tareas que sí piden recordar entradas pasadas, ¿el cableado real de la mosca rinde mejor que su shuffle, y la τ líquida mejor que la τ fija?**

## Origen de las tareas (qué es y qué no es de ITMO)

El PRE 111, 035313 (2025) de Danilenko, Kovalev, Citrin y colaboradores evalúa un reservorio con retardo en una tarea XOR retardada y en Iris (leí el texto del PDF, no solo el resumen). **No sé su definición exacta de XOR retardado**, así que las tareas de abajo son mi definición estándar de reservorio, no una réplica de las de ellos. La memoria por retardo único es una componente de la capacidad de memoria lineal de Jaeger (2001), no la capacidad completa.

## Tareas (secuencias de 40 pasos, 2 canales de entrada: el valor y la marca t/40; la salida es un escalar)

| Tarea | Entrada u_t | Objetivo y_t | Máscara | Predictor trivial (MSE de salida cero) |
|---|---|---|---|---|
| Rec4 | uniforme en [-1, 1] | u_(t-4) | t >= 4 | 1/3 |
| Rec10 | uniforme en [-1, 1] | u_(t-10) | t >= 10 | 1/3 |
| Xor14 | ±1 equiprobable | u_(t-1) * u_(t-4) | t >= 4 | 1 |
| Xor28 | ±1 equiprobable | u_(t-2) * u_(t-8) | t >= 8 | 1 |

## Brazos y semillas

Los del banco recurrente, sin tocar: A (techo, todo entrenable), F (memoria sin liquidez), RB, RW, RS (reservorio con ruido, con la mosca y con su shuffle, τ fija) y LB, LW, LS (lo mismo con τ líquida). Mismo motivo de 26 neuronas (md5 3d802fd5…), mismo entrenamiento (Adam 1e-3, batch 64, 2000 pasos, clip 1,0) y misma evaluación. **20 semillas por celda** (en la respuesta 008 eran 10). 4 tareas x 8 brazos = 32 celdas.

## Controles que tienen que pasar para que haya veredicto

1. **Humo de los generadores:** para cada tarea, el objetivo es exactamente la relación de la tabla sobre la entrada generada, la máscara empieza donde dice la tabla y el predictor trivial coincide con su valor teórico a 3 %.
2. **Equivalencia con el banco anterior:** la celda Gated con RW y 2 semillas, corrida con este código, reproduce las dos primeras semillas de `results/brazo_s_recurrente_2026-10-11/celdas/celda_Gated_RW.json` con diferencia relativa <= 1e-3.
3. **La tarea tiene que ser resoluble:** el techo A tiene que tener MSE <= 0,5 veces el predictor trivial en al menos 3 de 4 tareas. Si no, **no hay veredicto** sobre el cableado ni sobre la τ: se declara «TAREAS NO RESUELTAS POR EL TECHO».

## Reglas de veredicto (t de Welch por tarea con p <= 0,05, como en la 008; se reportan también Holm y la permutación)

- **T1 · piso (RW contra RB):** si RW no le gana a RB en al menos 3 de 4, el cableado congelado no aporta nada sobre el ruido en estas tareas.
- **T2 · cableado (RW contra RS y LW contra LS):** gana en >= 3/4, «LA MOSCA PAGA en tareas temporales»; empata en >= 3/4, «PAGA LA SPARSITY, NO LA MOSCA»; pierde en >= 3/4, «EL CABLEADO REAL RINDE PEOR QUE SU SHUFFLE»; si no, MIXTO.
- **T3 · τ líquida sobre el cableado (LW contra RW):** gana en >= 3/4, «LA τ LÍQUIDA PAGA sobre el cableado de la mosca»; si no, «NO PAGA en estas tareas».
- **T4 · memoria líquida (A contra F):** gana en >= 3/4, «la liquidez de la memoria paga»; si no, no.
- Informativos sin regla: LS contra RS.

## Lo que este sello no decide

Nada sobre la mosca viva ni sobre el 7/7. Un empate no prueba equivalencia: con 20 semillas la potencia no está calculada (NO MEDIDO). El motivo es el mismo de 26 neuronas sin aristas inhibitorias, así que el signo no se prueba. Se corre en Actions x64, repo público, sin costo.

## Qué sigue según el resultado

- **LA MOSCA PAGA:** hay un positivo genérico en tareas temporales; se sella el siguiente falsador (más semillas y un nulo que conserve Dale).
- **PAGA LA SPARSITY:** el banco genérico queda con dos familias de tareas en empate y el positivo sigue sosteniéndose solo en la función propia (escape).
- **τ líquida PAGA o NO PAGA:** se escribe tal cual, sin tocar umbrales.
