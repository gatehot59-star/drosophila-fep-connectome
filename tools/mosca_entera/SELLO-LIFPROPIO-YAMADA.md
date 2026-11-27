# H_LIFPROPIO · sello (2026-11-26)

**Fecha:** 2026-11-26, 22:58 (America/Buenos_Aires)
**Rama:** `titan/mosca-entera-2026-10-15` (cabeza leida: `bd37336be2c12dd13a4151b8b68c898e908ab949`). Se sella antes de escribir el instrumento: nada de esto corrio sobre el conectoma.
**Pedido:** Abraham, 26-nov: "Corre el LIF propio contra Yamada con los mismos 80 barajados", y despues "fija theta con el real y escribi el sello".
**No toca:** el sello 046 (`SELLO-MOSCA-ENTERA.md`), la enmienda 048, el sello 050 (`SELLO-UMBRAL-050.md`) ni el 054 (`SELLO-LIF-SHUFG-054.md`). Los veredictos de la 049, la 051 y la 055 quedan como estan.

## 0. Lo que este sello es y lo que no es

- **Sella completo un brazo:** LIFP, un LIF propio (espiga, reinicio, refractario) con theta fijado en el real y aplicado igual a los 80 nulos.
- **Sella la estructura de un segundo brazo, YAM (celda de laser excitable de Yamada), pero lo deja CONDICIONADO**, por una razon de costo medida abajo (seccion 7): con la escala de tiempo del instrumento, Yamada completo no cabe. YAM no corre hasta que una ENMIENDA-YAM, escrita antes de su instrumento y con su propio control, demuestre que una reduccion de la celda reproduce la celda completa.
- Pedirle a YAM los mismos 80 barajados esta sellado. Correrlo sin la enmienda no.

## 1. Pregunta

En la 051, UMB (tasa con umbral global, theta 0,000416816...) deja a MN9 en el real con r = 0,000145086 (puesto 269 de 321 activas) y 1 de 40 SHUF_G (k32) por encima: H_UMB_MN9 SIN_DECIDIR. El 054 dejo escrito que "una celda con espiga o con integracion en el tiempo seria otra hipotesis y otro sello". Pregunta: con una neurona propia que acumula, dispara y se reinicia (LIFP), y con theta calibrado una sola vez en el real, el cableado real lleva el azucar a MN9 por encima de los 80 barajados?

## 2. Brazo LIFP

Todo igual que UMB (`umb_entera.py`, blob `a2825421a41ee6fc7dfaadb424e5d8f23e434942`; `liq_entera.py`, blob `f75bed890c5c0a50055607c376d2e786ac1431b3`) salvo la celda: mismo W (signo x sinapsis [post, pre], radio espectral 0,9 en el real), mismo tau por root (`tau_por_root`, semilla 30), mismo azucar (20 sensores de Shiu presentes en v783), A = 1 constante, DT 0,02, T = 200 pasos, ventana de lectura pasos 151 a 200.

Estado por neurona: v (membrana), c (traza de espigas), ref (contador refractario). En cada paso t, con t0_i = DT / tau_i:

1. u = W c; u[azucar] += A.
2. Para las neuronas con ref = 0: v <- (1 - t0) v + t0 u. Las que tienen ref > 0 mantienen v = 0 y bajan ref en 1.
3. Espiga s_i = 1 si v_i >= theta y ref_i = 0. En las que espigan: v <- 0, ref <- 1.
4. c <- (1 - t0) c + t0 s.
5. Lectura r_i = media de c_i en la ventana. **Activa** = no estimulada con r > 0.

Sin ruido, sin semilla: es determinista. Refractario fijo de 1 paso (el minimo que impide dos espigas seguidas), no se calibra. El estado interno v puede ser negativo (la inhibicion hiperpolariza) y no se recorta.

- **Real:** la matriz de la 049.
- **Nulos:** los mismos 40 SHUF_W y 40 SHUF_G (k 0 a 39, `nulo()` de `liq_entera.py`, `default_rng([20261015, codigo, k])`), escalados con el factor G1 del real (0,9 / radio crudo del real, `matriz_g1()`), igual que en la 050.

## 3. Calibracion de theta: UNA vez, en el real, y fijo para todos

- Objetivo N* = 321 (el K del LIF de Shiu real de la 049, `lif_real.json`, md5 f6383d18a0e05efb65696175949df9fa). Mismo procedimiento que 050 seccion 3: Activas(0) <= N* => theta = 0 y estado NO_ALCANZA; si no, hi = 1 duplicado hasta 8 mientras Activas(hi) > N*; biseccion de 24 pasos entre 0 y hi; theta = el mas chico probado con Activas <= N*.
- **CALIB_REAL:** |Activas - 321| <= 32 en el real. Si no, todo queda NO_MEDIDO (instrumento).
- theta del real se guarda en el JSON del real y se aplica **sin recalibrar** a los 80 nulos. No hay lectura con theta recalibrado por grafo en este sello: es otra hipotesis y otro sello.
- Caveat declarado: Activas(theta) en un LIF con reinicio puede no ser monotona. La biseccion supone que lo es; si el real no queda en +/-32, es CALIB_REAL en rojo y no se retoca.

## 4. Lecturas por grafo

- r_MN9: r de MN9 (indice 138332 en v783) en la ventana.
- J: Jaccard entre las K = 321 neuronas no estimuladas de mayor r positiva (empates por indice) y S_LIF de la 049.
- Descriptivas, no deciden: Activas de cada nulo con theta fijo, n1 y D1+ de cada grafo (como en el 054), y la latencia de MN9 (primer paso con espiga, en el estilo de la enmienda 048).
- **Desbocado:** un nulo con mas de 10 veces las 321 activas.

## 5. Hipotesis y bandas (fijadas antes de ver)

Las bandas son las de 050, la misma vara que frenó a UMB.

- **H_LIFP_MN9:** r_MN9 real > 0 y mayor que los 40 de cada familia: SOSTENIDA. r_MN9 real <= 0, o 5 o mas nulos de alguna familia iguales o mayores: REFUTADA. Resto: SIN_DECIDIR.
- **H_LIFP_CONJUNTO:** J real contra los 40 de cada familia, mismas bandas sin la condicion de signo.
- **H_LIFP_GANA:** J(LIFP real) - J(UMB real). J(UMB real) = 0,33195020746887965 (`results/mosca_umbral_2026-10-16/actions_correr/umb_real.json`, blob `7c5eab628365a5454ea412768720825faf4b73f8`). >= +0,05 SOSTENIDA; <= 0 REFUTADA; resto SIN_DECIDIR.
- **H_LIFP_K32 (descriptiva):** r_MN9 y Activas de SHUF_G k32, con theta fijo, contra el real.
- No se agregan nulos ni ensayos despues de ver.

## 6. Controles

- **PIN:** md5 de parquet (3d802fd542b5d18570ba1ba0bb0abed9), anotaciones (719904abad876c68ace1b5690c9b9b63), Completeness (031a4b6eac490bda17c75b65ccaa7906) y `lif_real.json`. Si no coinciden, aborta.
- **CALIB_REAL:** seccion 3.
- **CTRL_UMB051:** el mismo trabajo reejecuta `simular_umb` sobre el real con theta = 0,00041681528091430664 y tiene que dar r_MN9 = 0,00014508600398914338 y J = 0,33195020746887965, con tolerancia relativa 1e-9. Si no, todo NO_MEDIDO: el instrumento no es el de la 051.
- **CTRL_TASA049:** TASA real con tau 30 da J = 0,3659574468 (+/- 1e-9), como en la 050.
- **CTRL_DISTINTA:** LIFP no es UMB con otro nombre. En el real, con su theta calibrado, el ranking top-321 de LIFP tiene J < 1 contra el top-321 de UMB y max|r_LIFP - r_UMB| > 0. Si J = 1 y r identico, los dos brazos son la misma funcion: NO_MEDIDO.
- **CTRL_CELDA (en la prueba, no en el sello numerico):** en un grafo chico de 3 neuronas, la prueba debe mostrar que (a) con entrada bajo theta no hay espiga, (b) con entrada sobre theta hay espiga y reinicio, (c) dos entradas subumbral seguidas suman y una espaciada no, (d) un mutante sin reinicio da distinto. Cada una tiene que poder dar rojo.
- Un nulo sin resultado (caida, tiempo) es NO_MEDIDO y se cuenta aparte; un veredicto sobre los 40 se lee solo si ningun valor faltante lo cambiaria.

## 7. Brazo YAM (condicionado)

**Celda:** Yamada de 3 variables por neurona (G, Q, I): dG/dt = gamma (A - G - G I), dQ/dt = gamma (B - Q - a Q I), dI/dt = (G - Q - 1) I, con A = 6,5, B = 5,8, a = 1,8, gamma = 0,01. Medido en `docs/agents/evidencia/2026-11-26-01-yamada/` de mojo-absoluto (script y salida cruda, md5 en la respuesta 2026-11-26-01): umbral de patada I0* = 1,4988; ventana de suma (dos patadas de 0,7 I0*) D* = 109,22 vidas de foton; tras una espiga no responde de 60 a 200 y responde 93,7 % a 400.

**Por que queda condicionado (cuenta, no estimacion de ruta):** igualar la ventana de suma con tau_i (tau_i = 109,22 vidas de foton) da una vida de foton de 5,5e-4 a 1,65e-3 contra DT 0,02, es decir 12 a 36 vidas de foton por paso. La intensidad I tiene escalas de 0,3 a 0,02 vidas de foton durante la espiga, asi que hacen falta del orden de 10^2 a 10^3 subpasos por paso. Con 138.639 neuronas y 200 pasos son 10^9 a 10^10 neurona-subpasos por grafo, por 81 grafos. Eso NO esta medido y es del orden de decenas de horas en numpy. Con eso, YAM completo no corre.

**Lo que debe existir antes de correr YAM** (ENMIENDA-YAM, antes de su instrumento):
1. Una reduccion de la celda (tabla de respuesta precalculada o eliminacion adiabatica de I) que corra en tiempo del orden de LIFP.
2. Su control contra la celda completa sobre una celda aislada, sin conectoma: umbral de patada, ventana de suma y recuperacion refractaria dentro del 10 % de 1,4988 / 109,22 / 93,7 % a 400.
3. La regla de entrada fijada: la parte excitatoria (W+) entra como patada de intensidad proporcional al peso; la inhibitoria (W-) resta ganancia G en proporcion al |peso|; la escala tiempo-fisico/vida-de-foton igualando D* con tau_i. Si la reduccion no pasa el control, YAM se declara NO_MEDIDO y no se corre.
4. Su propio theta equivalente fijado con el real, el mismo N* = 321 y la misma tolerancia.

**Hipotesis de YAM, ya fijadas (aplican solo si corre):** H_YAM_MN9 y H_YAM_CONJUNTO con las bandas de la seccion 5; H_YAM_VS_LIFP: r_MN9 real de YAM contra LIFP no decide nada por si solo; se reporta J(YAM real) - J(LIFP real) con las bandas de H_LIFP_GANA. YAM no rescata ni refuta a LIFP.

## 8. Lectura conjunta fijada

- **H_LIFP_MN9 SOSTENIDA:** con un LIF propio y theta fijo, el cableado real lleva el azucar a MN9 mejor que 80 barajados; si ademas H_LIFP_CONJUNTO es SOSTENIDA se puede sellar la destilacion.
- **REFUTADA con r_MN9 real = 0:** MN9 no se enciende ni con espiga y reinicio; el reflejo del LIF de Shiu depende de algo que la tasa y esta espiga no tienen.
- **REFUTADA por nulos iguales o mayores:** theta fijo deja a nulos mas excitables prender MN9 sin el cableado real; no es especifico (la 051 ya mostro que SHUF_G prende una mediana de 924 contra 134 con theta del real fijo).
- **SIN_DECIDIR:** 80 nulos no lo resuelven; no se agregan despues de ver.
- **Si H_LIFP_GANA es REFUTADA (J(LIFP) <= J(UMB)):** la espiga y el reinicio no agregan nada medible sobre el umbral con esta lectura; ver el riesgo 1 de la seccion 10.

## 9. Expectativa escrita antes de ver

Apuesta: **H_LIFP_MN9 REFUTADA por nulos (50 %)**, SIN_DECIDIR (40 %), SOSTENIDA (10 %). La razon es que con theta fijo del real, los SHUF_G son mas excitables y alguno puede prender MN9 sin atajo; en la 051 el r_MN9 fijo de SHUF_G k32 era 0,00306 con 914 activas, 20 veces el del real. H_LIFP_CONJUNTO: SOSTENIDA (70 %). H_LIFP_GANA: REFUTADA o SIN_DECIDIR (75 % entre las dos). H_LIFP_K32: k32 con r_MN9 mayor que el real (80 %). CTRL_UMB051 PASA (95 %); CTRL_DISTINTA PASA (90 %); CALIB_REAL PASA (75 %, por la no monotonia).

## 10. Riesgos declarados antes de correr

1. **La lectura no mide acumulacion en el tiempo.** La entrada es constante (A = 1 en los 20 sensores) y la ventana es el estado estacionario (pasos 151 a 200). En ese regimen un LIF solo agrega a UMB una funcion estatica de la entrada y los efectos de la red recurrente. La memoria temporal de LIFP casi no se ejercita. Si LIFP sale parecida a UMB, es esto y no que la espiga no sirva. Una prueba de integracion temporal (pulsos, latencia) seria otro sello.
2. **theta fijo con el real puede desbocar nulos.** Es la lectura que pediste; el costo es que el veredicto puede ser REFUTADA por razones de excitabilidad y no de especificidad. Los Activas de cada nulo quedan en el JSON para leerlo.
3. **Unidades.** Los 7 mV de Shiu no se transfieren: W esta escalada a radio 0,9 y c es una traza adimensional en [0, 1]. theta esta en unidades de u, no de mV.
4. **Yamada es 3D rigido** y adiabatico solo con cuidado; la reduccion puede fallar su control. Es un resultado valido.
5. **Sin inhibicion natural en YAM.** El mapeo propuesto (W- resta G) es una eleccion mia, sin literatura que lo respalde; si el control de la ENMIENDA-YAM no la sostiene, YAM no corre.

## 11. Lo que este sello no cubre

Theta recalibrado por grafo, estimulos distintos del azucar, integracion temporal con pulsos, otros refractarios, destilacion, comparacion con Loihi o con hardware fotonico, y los SHUF_W 20 a 39 del LIF de Shiu.

## 12. Maquina y orden

- **Calculo:** Actions (ubuntu-latest, 4 vCPU, 16 GB) o Kaggle con la cuenta `fabiomurillohot`; brain-env tiene 7 GB de RAM con 1 GB disponible el 26-nov y el conector `build` del gateway no responde, aunque el contenedor esta arriba. Instrumento y prueba chica, en brain-env o el sandbox.
- **Costo estimado de LIFP (NO MEDIDO):** el real de UMB tardo 103 s para 27 simulaciones, unos 4 s cada una. LIFP agrega una operacion elemental por paso, asi que se espera del mismo orden: unos 27 + 80 simulaciones, del orden de 10 minutos.
- **Humo:** el real con otro estimulo (20 neuronas no sensoriales, semilla 99, como en la 050) y un solo nulo k 99 de cada familia, para tiempo, memoria y convergencia de la calibracion, sin mostrar el azucar a MN9.
- **Orden:** este sello, instrumento (`lifp_entera.py`, que importa `liq_entera.py` y `umb_entera.py` sin tocarlos) con su prueba que pueda dar rojo, humo, y recien despues CORRER. YAM, solo despues de su enmienda.

## 13. Auditor

Este sello y el instrumento deben pasar por un auditor con instancia fresca (OPUS-AUDITOR-CORPUS o ASTRA-AUDITOR-CORPUS) antes de CORRER: BRAIN implementa, el auditor no.
