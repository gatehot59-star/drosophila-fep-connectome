# CONTEXTO VIVO · motor / DualBrain / línea embebida

**Última actualización: 2026-11-29 17:20 (America/Buenos_Aires)** · Reescrito desde el del 24-ago, que quedó vencido: **se sobreescribe, no se acumula.**

**Fuentes de esta versión:** el contexto anterior (24-ago) más lo que cinco lectores leyeron **enteros** de `docs/agents/respuestas/` del 2026-10-11 al 2026-10-14 (unos 125 archivos), del 2026-11-01 al 11-07 (32) y de `dualbrain` en noviembre. Las cifras de octubre y noviembre son las que esos lectores citaron con su archivo; **quien reescribió no re-abrió cada fuente.** Quedan sin leer las 78 respuestas que viven sólo en ramas. Hermanos: `CONTEXTO-drosophila-fep.md` (**también atrasado**: sus propias respuestas 11-03-011 y 11-03-012 lo dicen), `CONTEXTO-ENTORNO.md`, `MANIFIESTO-KAGGLE.md`.

**Por qué existe aparte:** el motor es el activo monetizable; los papers son su test suite, no al revés.

---

## 0. Lo que cambió desde el 24-ago, en cinco líneas

1. **El brazo S ya corrió, tres veces, y la analogía del 96 % fijo quedó retirada.** El contexto del 24-ago decía que W «nunca se testó» y que S «no corrió»: era cierto el 24-ago y dejó de serlo el 11-oct (§3.2).
2. **En tareas genéricas paga la sparsity, no la mosca. En la función propia (escape, aterrizaje) el cableado real sí paga contra sus barajados**, con una salvedad de lateralidad (§3.3).
3. **La τ líquida no hace falta en general, pero entrenada paga en el escape** (§3.4).
4. **El «motor» se partió en tres cosas medidas por separado:** el cableado (SparseLTC), la compuerta (DualBrain/DBC3) y el C embebido (§1).
5. **La línea embebida avanzó en el espejo, no en el motor canónico:** `dbc3_motor.h` **sigue fuera de `main`** (§6).

---

## 1. Los tres motores, y NO son el mismo

| Motor | Archivo | Qué es | ¿Entrena? |
|---|---|---|---|
| **SparseLTC** | `src/motor.py` (702 líneas, md5 `480539069ec00f317eec525e6fa81324`), `src/scriptR.py` | 138.639 neuronas reales, τ por neurona, esparsa | **No.** Cero torch, cero Adam, cero backward |
| **`LiquidCell` denso** | `hm_sweep.py`, `tres_brazos.py`, `brazo_w.py`, `ab_gate.py`, `ab_cell.py` | 8 unidades, densa, Adam | Sí |
| **DualBrain embebido** | `esp32c.py` genera C99 (`c/dualbrain.c`, `c/dualbrain.h`) | 704 B de RAM **en x86**; **1.336 B de `.text` en ESP32 y ESP32-S3 a `-Os`** (1.796 B a `-O2`), medido con `xtensa-esp32-elf-gcc` 16.1.0 | Vía lenta sí, rápida no |

**Límites vigentes de lo embebido:** no hay `.elf`, no hay linkeo, **no hay RAM en target** (los 704 B son de x86) y el throughput es derivado del conteo de MAC. **Nada corrió en hardware.**

**El escape no usa DualBrain** (11-oct-016): las 26 neuronas operan con la ecuación de SparseLTC en numpy.

---

## 2. Especificación de SparseLTC (verbatim del código, sin cambios medidos desde agosto)

```
z ← (1−τ)·z + τ·f(Wᵗz + s)
```

1. **Pesos complejos:** `|w|` del conectoma, `arg(w)` = signo E/I **por neurona presináptica**. Ley de Dale exacta: 0 de 138.005 neuronas con salidas de los dos signos (96.672 excitatorias puras, 41.333 inhibitorias puras). Radio espectral 0,99.
2. **τ compleja heterogénea:** `Re(τ)=0,119`, `Im(τ) ~ U(0,01·0,15)`. Guard derivado: `|Im(τ)| < 0,473116`.
3. **Activación:** `bounded_complex_tanh`, preserva la fase.
4. **τ regional:** 11 valores **hardcodeados** en `CFG`, suman 139.255 contra 139.244 neuronas reales: **andamio sintético, no medición.** Sigue sin respaldo empírico.

**Procedencia:** los dos guards nacieron de auditar un Complex-valued LTC ajeno (polos de `complex_tanh`, τ sin validar). El motor complejo es un **instrumento** (su línea 2 dice «implementación de referencia»), no un hallazgo. Lo propio no es la matemática (LTC de Hasani, MIT, AAAI-21): es de dónde salen los pesos y que no entrena.

---

## 3. Medido

### 3.1 A favor, lo más limpio: la ablación del gate (sin cambios)

`results/dualbrain_bench.log`, iso-run, iso-arquitectura, 10 semillas: **el gate multiplicativo mejora el error 21,85× a 108,11× en 4 de 4 tareas** (p de 4,9e−3 a 1,56e−105). Nada sobre el conectoma ni sobre biología. Publicable sin ningún brazo nuevo.

**Y su par en contra:** el gate **vectorial** gana a la escalar en 2 de 4 (CR 8,34×, LinScale 3,85×) y empata 2 de 4. En MultiCue, en la configuración del bench (`h_r=30 h_m=5`), DualBrain pierde contra GRU, LSTM y MinGRU (0,42×, 0,25×, 0,59×). El 1,18× sobre LSTM es sólo en el óptimo del barrido (`h_m=10 h_r=22`). **Todo claim sobre MultiCue lleva el reparto.** Nicho: modulación por **una** referencia retenida.

### 3.2 El brazo S: tres corridas, mismo veredicto en tareas genéricas

| Corrida | Sustrato | Resultado |
|---|---|---|
| 23-ago (Kaggle, 122,3 min) y 2-oct (brain-env, 558,6 min, mismos números a seis decimales) | MLP feedforward: el motivo de 26 neuronas como segunda capa | W y S indistinguibles en **4 de 4** (no 3 de 4: el p de agosto era una aproximación normal; la t de Welch da 0,0646 y la permutación exacta 0,0570 en LinScale) |
| **11-oct (Actions, run `38143998992`, 37/37 jobs), 10-11-008** | **Reservorio recurrente** de SparseLTC, motivo de 26 neuronas congelado | **RW contra RS empate 4 de 4** (p 0,99 / 0,86 / 0,38 / 0,96), con τ fija y con τ líquida; **RW no le gana a un reservorio de ruido (0 de 4)**. Veredicto del `run.log`: «PAGA LA SPARSITY, NO LA MOSCA» |

**Consecuencia:** la analogía del 96 % fijo (W debe superar a B en al menos 3 de 4) **se retira en los dos sustratos.** El brazo W de agosto había corrido en el motor denso, no en SparseLTC; la versión recurrente que lo corrige es la del 11-oct.

**Lo único vivo del S genérico:** en MultiCue la mosca tiene 0,42× el error de su shuffle con τ fija y 0,65× con τ líquida (p 0,38 con 10 semillas). **Sellado el 29-nov (F0-1) para correr con 50 semillas.**

### 3.3 En la función propia el cableado sí paga, con una salvedad

- **Escape simple, lazo cerrado (10-11-010):** W 1,000 contra S 0,5102 de acierto, p 0,0398; supervivencia 1,000 contra 0,6605, p 0,0348. **Pero contra SL, el shuffle que conserva lateralidad, empata** (p 0,7463 / 0,8060): la ventaja se explica por lateralidad.
- **Escape difícil (10-11-011, 10-13-013):** W 0,8177 contra SL 0,6819 (p 0,0348), S 0,5973 y B 0,4023.
- **Tarea de la mosca sellada (10-12-015, resultado 10-12-018):** 46 neuronas, 187 aristas, DNp06 y giro bilateral. **PAGA 6/6 contra 300 SL y 300 T, 0/300 igualan, Holm 0,0399.** La regla era la mosca idealizada.
- **Factorial 3 (10-13-010):** R2 (33.489 neuronas, 4.031.897 aristas) 0,9353 contra regla 0,9268 (+0,85, IC90 [+0,08; +1,51], **sin superar el margen de un punto**); 50 SL media 0,6659 (máx 0,7955) y 50 T media 0,7598, Holm 0,0392. **El cerebro entero da lo mismo que R2** (10-14-001: 99,913 % de predicciones iguales; H_ESCALA refutada).
- **Regla, no cerebro:** la mosca da el plano y el cableado de 1.504 neuronas alcanza al diseño; contra un ridge de 22.560 entradas pierde 4,79 a 5,03 puntos (10-14-034, comparación asimétrica). H_TAU +1,78 (60/60), H_TAU_JUSTO +1,19 **sin decidir** (la regla no tuvo perilla).

### 3.4 La τ líquida

- **Dentro de la memoria de DualBrain (10-11-008):** A (líquida) contra F (τ constante por unidad): empate en Gated, LinScale y CR; **gana sólo en MultiCue**, 0,263× el error, p 0,0011, Holm 0,0044. F entrena 128 parámetros menos.
- **En el reservorio congelado:** LW contra RW y LS contra RS, empate 4 de 4: **no agrega nada.**
- **Entrenada en el escape:** plena 0,9826 contra fija entrenada 0,8263, 4 de 4 semillas (10-11-012); 0,9854 contra 0,9453 en la 014. **Pero sólo la semilla 0 está firmada** (W 0,9802 contra 69 SL, p 0,014; peor semilla p 0,37, 10-11-015). Con «mitad de parámetros» (diagonal) la líquida pierde (0,9216 contra 0,9443, 10-11-013).
- **Sobre mosca entera (10-14-049):** LIQ es degenerada: tasa y líquida terminan en el mismo punto fijo (Δ 3,2e−10).
- **¿Es necesaria?** Congelada y en la mayoría de las tareas, no. Entrenada y en el escape, paga. Sirve para integrar varias señales con distinto ritmo.

### 3.5 SparseLTC con DBC3 y mosca entera

- **Escape/aterrizaje con DBC3 (10-12-003):** acierto 1,0000 en 4 de 4, **pero W no supera a SL** (p 0,3752): empate con LSTM.
- **Memoria dura a 120 pasos (10-12-004):** DBC3 0,658 a 0,743, LSTM 0,658 a 0,672, **máquina de estados 0,7663**. Ninguna red aprende; una máquina de estados gana.
- **Mosca entera con SparseLTC contra Shiu (10-14-049, -051, -053, -055):** CONJUNTO sostenida (172/321, J=0,366; mejor de 80 barajados 103). **MN9 no decide:** refutada sin umbral, SIN_DECIDIR con umbral por el nulo k32 (J=0,332); el LIF de Shiu no llega a MN9 en ningún SHUF_G. D_LAT +0,008 sin decidir.

---

## 4. Refutado, y los falsos refutados

| Claim | Estado |
|---|---|
| «la analogía del 96 % fijo» | **RETIRADA** en feedforward y en reservorio recurrente (C1: 0 de 4). El brazo W de agosto sólo había probado el MLP |
| «la ventaja de τ compleja es del cableado» | **NO CONCLUYENTE.** p global 0,60 con 9 nulos, piso 0,20; hacen falta 40 (piso 0,0488). **No se corrió en octubre ni noviembre** |
| «la vía reactiva no necesita entrenarse» | refutado 4/4 pero **mal medido**: congeló pesos aleatorios, no cableados |
| «más memoria mejora MultiCue» | refutado: hay óptimo interior en `h_m=10` |
| «el gate vectorial es mejor» (genérico) | refutado como general: gana 2/4. **No confundir con la ablación gate/no-gate (4/4)** |
| zero-init, `LiquidRealCell`, bias de flujo (n=20, p 0,797) | refutados / nulos |
| «el circuito de escape detecta aproximación» | refutado: selectividad 1,04×, integrador con exclusión; 13.026 aristas, cero inhibitorias |
| «la topología explica la función» | refutado como detector; define ruteo y ganancia. Matiz de octubre: **en la tarea propia sí paga** contra barajados (§3.3) |
| H_ESCALA, H_CONSENSO, H_TOPO_FIEL, H_FRENO, H_RIVAL | refutadas; detalle en `CONTEXTO-drosophila-fep.md` y las respuestas 10-14-012, -022, -024, -034 |
| «memoria dura con DBC3», «entrada por tipos», «líneas etiquetadas» | refutadas (10-12-004, -005, -012) |
| El escape del dron `swarm` original | iba **108/108 hacia la amenaza**; el reflejo corregido, 108/108 hacia afuera (10-11-007). La integración del motivo real y BEEC v2 siguen pendientes |

**El motor nunca falló en ninguna corrida.** Las fallas fueron de interpretación, normalización, estimador, diseño de métrica y, desde esta versión, **de contexto vencido**.

---

## 5. El producto, en una línea

**Que el motor deje de necesitar entrenamiento para funcionar.** Topología cableada de fábrica: vía rápida por estructura, vía lenta con τ heterogénea, gate decidiendo cuál manda. Con **1.336 B de código en ESP32**.

- **Lo que la medición permite decir:** el cableado de la mosca **no paga en tareas genéricas** y **sí paga en su función propia** frente a sus barajados, en simulación. No gana a un lector entrenado.
- **El nicho del bench:** modulación por una referencia retenida, no fusión multi-referencia.
- **Apuesta comercial (11-03-002):** verificación acotada de conectoma por entrega, USD 1.000, **hipótesis no validada**.
- **La biblioteca de circuitos** (hoja de datos de los 74xx): 1 entrada de las 3 a 4 necesarias; motivos con inhibición, cero avance.
- Competidor medido: Liquid AI (entrenan; otro mercado). Citar: complex-valued RNN (2016), echo state networks.

---

## 6. Pendiente, verificado al 2026-11-29

**Sellado el 29-nov (`titan/fase0-banco-2026-11-29`, commit `caa2d0ef`, `tools/fase0/SELLO-FASE0-BANCO.md`, md5 `2f8b7c28487de47613eaeb159257be7f`), sin correr:**

| Paso | Qué | Estado |
|---|---|---|
| F0-1 | MultiCue con 50 semillas (S recurrente) | sellado, sin instrumento |
| F0-2 | Relanzar t3c3 y t8c0 de H_DEBILES (20 de 600 corridas) | sellado |
| F0-3 | H_TAU_JUSTO (regla con perilla) | sellado |
| F0-4 | Firmar la τ líquida entrenada con 10 semillas | sellado; **umbral a enmendar** |
| F0-5 | S que conserve Dale | sellado; **motivo con inhibición sin elegir** |
| F0-6 | Brazo D (DualNoGate `h_r=26 h_m=8` misma corrida) | sellado; **bloqueado** (`tres_brazos.py` fuera de git) |

**Otros pendientes:**

1. **`dbc3_motor.h` falta en `main`**; existe byte a byte en `titan/reconstruct-dbc3-backend-contract`. El PR de reconstrucción está **abierto, sin mergear**. `dbc3_benchmark.py` sí está en main pero no genera el export; el export real se recuperó de Kaggle y la paridad del **espejo** dio error de logit 1,1324883e−6, **no** contra el `dbc3_motor.h` canónico (dualbrain 2026-11-27-03/04 y 11-28-01/02).
2. **40 nulos para la ventaja de τ compleja:** sin correr; sacado de la fase 0 por ser pregunta del motor complejo (instrumento).
3. **Regla de tres factores** (KC × MBON × dopamina): diseñada, **no implementada**, issue #5 abierto. La tarea es una elección del proyecto y va declarada. Aborto: si el brazo sin DA aprende igual, se cierra.
4. **Las 11 τ regionales**, sin medición.
5. **Señal real:** las cuatro tareas del bench son sintéticas; el barrido de Bode (31,2×) es sobre senoidales inyectadas.
6. **Embebido:** linkeo, ejecución y RAM en target sin medir.
7. **6 `.py` fuera de git** (`brazo_w.py`, `n21.py`, `esp32c.py`, `tres_brazos.py`, `nulls19b.py`, `paper_db.py`, 169.586 B en total, según el contexto de agosto): **no verifiqué si siguen así**; `brazo_w.py` figura en `/workspace/wrun/` de brain-env.
8. **Brazo S con signo negativo:** el motivo de 26 neuronas tiene 0 aristas inhibitorias; ahí no se puso a prueba Dale.
9. **Contexto hermano** `CONTEXTO-drosophila-fep.md`: atrasado; falta pegar la sección 15 corregida (11-03-003).
10. **Dualbrain / Líquido-Cristal:** HLC-4 v2.1 inválida por plantilla (cero cómputo dio SOSTENIDA 20/20), v3 probada sólo con servidor falso (14/14); PR-SONDA-1 sin sellar; E1p2 sin lanzar. Detalle en `dualbrain/docs/agents/estado/`.

---

## 7. Instrumentos y lecciones de método

| Archivo | Qué hace |
|---|---|
| `tools/brazo_s/brazo_s_recurrente.py` (md5 `f8b10037e70dfe897ff2d841077419b4`) y `agregar.py` | Brazo S recurrente, 9 brazos, 10 semillas, reglas escritas antes de correr |
| `ab_gate.py`, `ab_cell/equiv.py`, `ab_cell.py` | A/B de gate, transplante de pesos, celda única parametrizada |
| `results/dualbrain_bench.log` | 6 modelos, 4 tareas, 10 semillas, Bode y ablación del gate (98,3 min de CPU) |

1. **Antes de lanzar un A/B, probar si los brazos son la misma función** (20 s bajaron 6 brazos a 2).
2. **Escribir en una línea qué afirmación cambia según el brazo.** Si no menciona la propiedad que el brazo manipula, está mal armado (69,8 min de cuota).
3. **Si `sd(null)==0`, el test no puede fallar:** NO TESTEABLE, no «1,000×».
4. **Un contexto vivo vencido es una fuente de errores propios.** Esta versión existe porque el del 24-ago dio por «no corridos» brazos que ya habían corrido; dos entregas del 29-nov se apoyaron en él y hubo que corregirlas (015b).
5. **Dos números de la misma curva no son dos mediciones.** El 1,18× y el 4× en contra de MultiCue son el mismo modelo en `h_m=10` y `h_m=5`.
6. **Un log sin leer puede ser el mejor resultado que hay** (`dualbrain_bench.log` contuvo la ablación del gate).
7. **El p de un instrumento puede ser una aproximación:** el 0,046 de agosto era normal; Welch dio 0,0646.
8. Polling con `sleep 45-58`; el timeout del gateway está entre 45 y 75 s.

---

## 8. NO MEDIDO en esta reescritura

- Que cada cifra de octubre y noviembre coincida con su archivo fuente (las citó un lector).
- Las 78 respuestas de ramas y cualquier PR distinto del de reconstrucción de DBC3.
- El estado de las 6 `.py` fuera de git, de `notebookceb82767da` y de las cuotas de Kaggle.
- Que los seis pasos sellados no choquen con los sellos de A1, G1-A y HLC.
