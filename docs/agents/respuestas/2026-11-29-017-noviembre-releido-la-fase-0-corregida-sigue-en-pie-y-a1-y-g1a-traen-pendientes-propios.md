# 2026-11-29-017 · Noviembre releido: la fase 0 corregida sigue en pie (nada de lo que quedaba abierto se resolvió en noviembre) y A1 y G1-A traen pendientes propios

## 1. Pedido

«Relee noviembre»: cerrar la reserva de la 016 («no releí noviembre»).

## 2. Herramientas y máquina

Tres lectores leyeron **enteros**: 16 archivos de `2026-11-01` y `-02`, 16 de `2026-11-03`, `-04` y `-07` (conectoma), y todos los archivos de noviembre de `dualbrain` (respuestas y estado). No leí los `2026-11-29`. Yo no re-abrí las fuentes: las cifras son las que citaron los lectores. Sandbox. **Nada corrió ni se selló.**

## 3. Resultado sobre la fase 0 corregida

| Paso de la 016 | Noviembre dice |
|---|---|
| F0-1 MultiCue con 50 semillas | NO APARECE en noviembre |
| F0-2 Relanzar t3c3 y t8c0 de H_DEBILES | NO APARECE en noviembre |
| F0-3 H_TAU_JUSTO | NO APARECE en noviembre |
| F0-4 Firmar la τ líquida entrenada con más semillas | NO APARECE en noviembre |
| F0-5 Un S que conserve Dale | NO APARECE (lo más cercano: «el signo es una convención basada en neurotransmisor predicho», 11-01-001) |
| F0-6 Brazo D | NO APARECE en el conectoma; en dualbrain aparece la ablación histórica del gate (108,11×) y que en `dbc3-live` el gate vectorial perdió 9,32 pp contra sin gate, pero **no** como brazo D con h_r=26 h_m=8 (dualbrain 2026-11-10-05) |
| H_COMPARADOR | No corrió: «H_COMPARADOR sigue siendo la pregunta anatómica independiente» (11-01-001) |
| 40 nulos de τ compleja | NO APARECE |
| F05 / Tabla 8 / Z_CP | NO APARECE |

**Conclusión: la fase 0 corregida de la 016 no cambia.** Lo que queda abierto lo confirman 11-03-011 y 11-03-012: el `CONTEXTO-drosophila-fep.md` sigue atrasado y falta pegar la sección 15 corregida.

## 4. Lo que noviembre agrega

**A1 (11-03-012).** El sobre se abrió con tu autorización. «Freno activo en 17 de 22» (12 de 16 relevos y 5 de 6 hubs). P_T1_B **NO_INFORMATIVO_EN_B** (R01 y R03 pasan, R02 no informa). P_T2_B **SIN_DECIDIR** (pasa 1 de 4 hubs, CB0534). F_R01 sostenida en 3/3 contrastes; F_C sostenida sólo en H4b. Verificador independiente: K1 0 celdas, K2 0 diferencias, K3 0 diferencias. Para cerrar T1 hay que elegir entre una nueva entrada B sellada para R02 y los otros no informativos, o el experimento A con regla previa para el BCa degenerado.

**G1-A (11-07-002).** Sostenida en FlyWire (OR 2,32 [1,33; 4,05]) y BANC cerebro (OR 2,99 [1,50; 5,98]), Holm 0,001998 en ambas. **Pero no es un veto**: «los controles dicen que no es un veto: es una regla de cableado con los dos signos». Interpretación vigente: homofilia de cableado. Sigue: G1-F en el LIF y control de geometría y neuropilo.

**H_MECANISMO (11-02-004/006).** Mixta: P1 a P4 pasan 16/16, pero el freno directo S→X explica sólo 23 a 49 %. DNp04→PVLP010 aporta 40,6 % en LC4; sostenida en el modelo, no en la mosca. 11-02-008: el 7/7 del Freno Efectivo es descriptivo, no validación independiente.

**Apuesta de producto (11-03-002).** Verificación de conectoma por entrega, USD 1.000, declarada como hipótesis comercial no validada.

**Dualbrain en noviembre.**
- `dbc3_motor.h` **falta en main**; existe byte a byte en la rama `titan/reconstruct-dbc3-backend-contract`. El PR de reconstrucción sigue **abierto, sin mergear**. El benchmark `dbc3_benchmark.py` sí está en main, pero no genera el export; el export real se recuperó de Kaggle y la paridad del espejo dio error de logit 1,1324883e−6, no contra el `dbc3_motor.h` canónico.
- HLC-4 v2.1: el mutante con cero cómputo dio SOSTENIDA 20/20; no demuestra proto-cristal. La v3 se probó sólo con servidor falso (14/14).
- E0 y E0b: selftests 44/44 y 28/28, kernels reales sin leer. E1p1: corrió en T4, FAIL sólo por repetibilidad del un-disparo; con la configuración F el servidor repitió byte a byte (1.392 registros).
- Acervo: 40 JSONL validados; ninguna descarga real corrió. PR-SONDA-1: completo, sin sellar.
- Refutadas: BitNet como cristal exacto (2,54 % de sumas exactas), comparar pesos contra la solución analítica, poda de expertos como ahorro de cómputo (queda más del 99,8 %).

## 5. Pendientes que esperan decisión tuya (las que noviembre declara)

- Cerrar T1 de A1: nueva entrada B o experimento A.
- G1-F en el LIF y control de geometría; réplica de G1-A en Actions x64; medir BANC en el modelo.
- Reescribir `CONTEXTO-drosophila-fep.md` y pegar la sección 15 corregida.
- Dualbrain: sellar `e1p2_coder.sh`, QA y cuota; decidir el runtime de la sonda; revisar el PR de DBC3 y decidir si `dbc3_motor.h` entra a main; limpiar procesos huérfanos y renovar el token de brain-env.

## 6. NO MEDIDO

- Ramas (78 respuestas) y PRs distintos del de reconstrucción.
- Cifras: son las que citaron los lectores; no re-abrí las fuentes.
- Que los seis pasos de la fase 0 no choquen con los sellos de A1, G1-A y HLC.
