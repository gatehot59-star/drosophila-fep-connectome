# SELLO-FASE0-BANCO · seis pasos del banco del cableado, sellados antes de correr (2026-11-29)

Sellado el 2026-11-29 por pedido de Abraham («SELLA»). Este documento fija criterios de veredicto. **No escribe ni corre ningún script.** El instrumento de cada paso se construye después, con humo ciego, y cualquier enmienda se sella antes del CORRER. Correr requiere tu línea «Autorizo correr F0-n».

## Reglas comunes

1. Tres estados por afirmación: PASS (SOSTENIDA), FAIL (REFUTADA) y NO MEDIDO / SIN_DECIDIR. Un paso que no puede dar rojo no entra.
2. Margen M = 0,01 (un punto) donde el paso compara contra una regla o un rival, como en los factoriales 2 a 4. IC90 por bootstrap pareado. Corrección de Holm dentro de cada hipótesis.
3. Welch con p <= 0,05 por tarea para los brazos de las tareas genéricas, como en la 2026-10-11-008.
4. Semillas nuevas listadas en el agregador antes de correr; ninguna semilla ya usada en el mismo brazo.
5. Corridas en GitHub Actions x64 (repo público, sin costo). Cada corrida commitea su propio resultado.
6. Ningún número de humo decide nada. Todo agregador se prueba con casos sintéticos, algunos inválidos a propósito.
7. Todo resultado es contra el modelo (SparseLTC, LIF de Shiu), no contra la mosca viva.

## F0-1 · MultiCue con 50 semillas

- Reutiliza `tools/brazo_s/brazo_s_recurrente.py` (md5 f8b10037e70dfe897ff2d841077419b4) y su agregador, sólo la tarea MultiCue, brazos RB, RW, RS, LW y LS.
- 50 semillas por brazo: las 10 de la 10-11-008 más 40 nuevas.
- Hipótesis H_MULTICUE_MOSCA: con 10 semillas RW/RS = 0,42 (tau fija) y LW/LS = 0,65 (tau líquida), p de Welch 0,38.
- SOSTENIDA si en tau fija y en tau líquida el cociente real/shuffle < 1 con p <= 0,05. REFUTADA si en las dos p > 0,10. SIN_DECIDIR en cualquier otro caso.
- Control que debe dar rojo: dos mitades de 25 semillas de RS entre sí deben dar p > 0,05; A y B deben reproducir agosto a seis decimales en la media.

## F0-2 · Las dos celdas perdidas de H_DEBILES

- Relanzar exactamente t3c3 y t8c0 con el código sellado (`titan/debiles-2026-10-14`, código c9ec855, sello 987b73c), sin agregar celdas ni cambiar la grilla de 600 corridas.
- Condición para correr: REAL_R2_IGUAL = 0,9465 y REAL_NUCLEO_IGUAL = 0,9135 por el camino nuevo.
- Criterios heredados de `tools/debiles/SELLO-DEBILES.md`: E1 = mezcla menos R2 decide H_DEBILES_ESPECIFICAS; E2 = mezcla menos núcleo decide H_DEBILES_SUMAN; M 0,01.
- Si una de las dos celdas vuelve a perderse, el resultado es NO MEDIDO, no un recorte de la grilla.

## F0-3 · H_TAU_JUSTO

- La regla (REGLA_TAU) recibe una perilla equivalente a la que tuvo el cableado, elegida por validación cruzada con el mismo presupuesto (10 sorteos) y los mismos datos.
- Comparación: R2 menos REGLA_TAU_CV, IC90.
- SOSTENIDA si el piso del IC90 >= +1,0 punto. REFUTADA si el techo del IC90 < +1,0 punto. SIN_DECIDIR si el IC cruza +1,0.
- Control que debe dar rojo: la regla con la perilla fijada en el valor peor (tau 14) debe quedar claramente por debajo.

## F0-4 · Firmar la tau líquida entrenada

- Hoy sólo la semilla 0 está firmada (W 0,9802 contra 69 SL, p 0,014; peor semilla p 0,37).
- Brazos: W y SL con la líquida plena entrenada, 10 semillas de entrenamiento por red, y la líquida plena sobre S.
- SOSTENIDA si el agregado da p <= 0,05 y W supera a SL en al menos 8 de las 10 semillas. REFUTADA si el agregado da p > 0,10. SIN_DECIDIR si no.
- **Este umbral lo fijo yo por analogía con tus sellos; es el candidato más claro a enmienda antes de correr.**

## F0-5 · S que conserve Dale

- S_Dale: shuffle que conserva grado de entrada y de salida, el signo por neurona presináptica (ley de Dale) y la proporción E/I por clase.
- El motivo debe tener aristas inhibitorias; el de 26 neuronas tiene 0. **El motivo y su criterio de elección no están sellados**: se elige y se enmienda antes de correr. Si no existe un motivo documentado con inhibición, el paso queda NO MEDIDO.
- Regla de veredicto, igual que C2 de la 10-11-008: gana la mosca en >= 3 de 4 tareas = «paga la mosca»; empata en >= 3 de 4 = «paga la sparsity».

## F0-6 · Brazo D (DualNoGate en la misma corrida)

- **Bloqueado**: `tres_brazos.py` está fuera de git (uno de los 6 `.py` listados en `MANIFIESTO-KAGGLE.md`). Primero hay que recuperarlo desde Kaggle con su md5.
- Una vez recuperado: D con h_r=26 h_m=8, 10 semillas, en la misma corrida que el brazo C (42,5 % entrenable).
- El hallazgo entre corridas («C le gana a un modelo 100 % entrenado sin estructura por 3,2x a 35x») se cita sólo si C le gana a D con p <= 0,05 en al menos 3 de 4 tareas.
- No toca el claim de la ablación del gate (21,85x a 108,11x), que ya es iso-run.

## Qué NO fija este sello

- El código de ningún paso ni las semillas nuevas exactas.
- El umbral de F0-4 y el motivo de F0-5 (ver arriba).
- La potencia de ninguna prueba: NO MEDIDA.
- El orden de ejecución: propuesto F0-2, F0-1, F0-3, F0-4, F0-5, F0-6, no obligatorio.
