# ESTADO al 2026-11-29 · conectoma de la mosca (LEER PRIMERO)

**Actualizado el 2026-11-30** por la auditoría `docs/auditorias/2026-11-30-01-jornada-del-29-nov-mapa-ru-ua-de-y-ejes-1-y-2.md`: se agregó la sección 7 y tres puntos en la 6. El resto no se tocó.

**Qué es este archivo:** un anexo de estado, **no reemplaza** a `CONTEXTO-drosophila-fep.md`. El largo sigue siendo la fuente histórica, tiene las anclas que usa el parche automático del workflow, y su última actualización es del **2026-11-03 06:24 UTC** (commit `2beeae08`), **antes** de que se abriera A1 y de G1-A. Convención del proyecto: **cero filas de VALIDADO o REFUTADO borradas**; por eso no se sobreescribió.

**Fuentes:** el inventario de los cuatro contextos (a1), más lo que lectores leyeron enteros de `docs/agents/respuestas/`: 2026-10-11 a 10-14 (unos 125 archivos) y 2026-11-01 a 11-07 (32). **El autor de este anexo no re-abrió cada fuente.** Sin leer: las 78 respuestas que viven sólo en ramas.

## 1. Paper 1 y anatomía

| Qué | Estado | Números |
|---|---|---|
| Jerarquía de dos saltos | **REFUTADA** | el nulo anatómico absorbió el 100 %; signo invertido en 3 de 4 clases; spread 323× a 2,4× |
| Co-localización controlada | SOSTENIDA | gustativa 10 motoras contra 101,6 esperadas (z=−78,9); mecanosensorial 64 contra 98,6 (z=−21,7) |
| Control regional de las salidas | SOSTENIDA, acotada | sólo las descendentes siguen fuertes (×3,69/×3,21 y ×3,29/×2,61) |
| F01, F06, F07 | corregidos según la respuesta 10-13-006 (PR #27 mergeado) | |
| **F05 `Z_CP=+14,8σ`, Tabla 8** | **SIN DECIDIR, no reproducible** | reproducir con 100 o más realizaciones o retirar la amplificación del título (decisión tuya) |
| Tabla 7 de reciprocidad | SIN DECIDIR | la reconstrucción da 8/8 pero el instrumento dio FAIL por el control negativo; PR #26 |
| Paper 2 y Paper 3 | sólo esqueleto | Paper 3: la pregunta general ya la respondió BANC (10-14-044); acotar al nulo regional |
| Zenodo | v2 publicada | un token debe revocarse (pendiente) |

## 2. El banco: cableado real contra sus barajados

| Hipótesis | Estado | Números |
|---|---|---|
| H_CABLEADO_R2 / CE / NÚCLEO | SOSTENIDAS | real 0,9465 contra SL media 0,666 y T media 0,760; Holm 0,039 |
| H_TOPO_NUEVO (tarea propia de la mosca) | SOSTENIDA | 6/6 contra 300 SL y 300 T, 0 igualan, Holm 0,0399 |
| H_SUPERA_R2 / H_SUPERA_CE | SIN DECIDIR | +0,85 [+0,08; +1,51] y +0,86; no superan el margen de un punto |
| H_ESCALA | **REFUTADA** | cerebro entero menos R2 = +0,01 [−0,01; +0,04]; 99,913 % de predicciones iguales |
| H_TAU | SOSTENIDA | +1,78 [+1,45; +2,13], 60/60 |
| H_TAU_JUSTO | SIN DECIDIR | +1,19, piso del IC bajo el margen; la regla no tuvo perilla |
| H_CONSENSO del núcleo | **REFUTADA** | 0,8894 contra 0,9353: pierde 4,59 |
| H_DEBILES | INVÁLIDA | Actions perdió 2 de 60 celdas (t3c3, t8c0); sin relanzar |
| H_TOPO_FIEL | **REFUTADA** | pierde 5,41; looming frontal −85 a −88 |
| H_FRENO | **REFUTADA** | siete mecanismos descartados; contralaterales 0,4 a 0,9 %, bilateral menos de 0,1 % |
| H_RIVAL | **REFUTADA** | ridge le gana por 4,79 a 5,03 puntos (comparación asimétrica: 22.560 entradas y 2.400 ensayos) |
| H_LECTOR_CERCA / PAGA / CABLEADO, H_TAU_LIBRE | SOSTENIDAS | 240 rasgos pierden 0,29; +4,74 por entrenar; p 1/41 en cuatro combinaciones |
| H_PARES_DATOS | SOSTENIDA, agregada | la mosca necesita 96 ejemplos, crudo 192, PCA 384, proyección 2.400 |
| H_PARES robustez y reservorio | propuestas, sin sellar | |
| H_COMPARADOR (BANC, DNp06 izq/der) | NO MEDIDA | sigue siendo "la pregunta anatómica independiente" (11-01-001) |
| Brazo S (generico) | **ya corrió tres veces** | empate 4/4: paga la sparsity, no la mosca (10-11-008) |

## 3. Mosca entera contra Shiu

CONJUNTO SOSTENIDA (172/321, J=0,366; mejor de 80 barajados 103). **MN9 no decide** (sin umbral REFUTADA; con umbral SIN DECIDIR por el nulo k32). H_ENTERA_LIQ **REFUTADA** (degenerada, max|dr|=4,55e−07). H_ENTERA_LAT SIN DECIDIR (+0,008). H_UMB_GANA REFUTADA (−0,034). Lo que falta: una tarea temporal.

## 4. Topo inverso y mecanismo (noviembre)

| Qué | Estado | Números |
|---|---|---|
| H_REUSO_ESTRICTO / CIERRE | SOSTENIDAS | FlyWire 880/996 = 88,35 %, BANC 622/753 = 82,60 %; 200 nulos; Holm 0,0199. No prueba causalidad ni ahorro (11-01-005) |
| H_MECANISMO | **MIXTA** | silenciar X sube D 40 a 237 %, pero el freno directo S→X explica sólo 23 a 49 % (11-02-004) |
| H_MECANISMO_DNp04 | SOSTENIDA sólo en el modelo | cortar DNp04→PVLP010 devuelve 40,6 %; silenciar PVLP010 74,6 % |
| Freno Efectivo 7/7 | **descriptivo**, no validación | ajuste retrospectivo; permutación p≈0,14; una línea base llega a 6/7 |
| **009-A1 (16 relevos), ya corrida** | abierta el 3-nov | **freno activo en 17 de 22**; P_T1_B NO INFORMATIVO en B; P_T2_B SIN DECIDIR (pasa 1 de 4 hubs); verificador independiente sin diferencias |
| **G1-A** | SOSTENIDA en ambas moscas | OR 2,32 [1,33; 4,05] FlyWire, 2,99 [1,50; 5,98] BANC; **es homofilia de cableado, no un veto** |
| G1 funcional contra G0 | NO MEDIDA | G1-F en el LIF y control geométrico siguen pendientes |

## 5. Abiertos en GitHub

PRs #28 (auditoría de Tao), #26 (Tabla 7), #25 (latencia DBC3, draft), #12 (H4), #3 (auditoría del release), #2 (nulo anatómico), #1 (release inicial). Issues #15, #14, #13 (cadena H4), #5 (tres factores), #4 (competidor PLOS "Cascades and convergence").

## 6. Lo que espera a Abraham

1. Decidir F05 / Tabla 8 (reproducir o retirar).
2. Cerrar T1 de A1 (nueva entrada B o experimento A con regla previa) y alcance de G1-F.
3. Autorizar F0-1 a F0-6 del banco (sello `titan/fase0-banco-2026-11-29`).
4. Pegar la sección 15 corregida del Doc maestro.
5. Revocar el token de Zenodo; resolver el PR #26 y el #28.
6. **Cerrar el acceso remoto a Chrome** (respuesta 11-29-008): al 30-nov 21:08 ART sigue abierto, y decidir si la 007 y la 008 siguen en un repo público.
7. Decidir si se sella un intento 2 del eje 2 (borrador en la auditoría 2026-11-30-01, sección 2.3).
8. Antes de aplicar el instrumento del eje 1 a los 17 relevos: medir precisión y cobertura, no sólo AUC.

## 7. Banco, ejes 1 y 2 (29 y 30-nov; agregado por la auditoría 2026-11-30-01)

| Qué | Estado | Números y dónde |
|---|---|---|
| Eje 1, método de fase tipo Rosenblum sobre los relevos de A1 | **NO_APLICA** | 16 de 386 relevos con CV ≤ 0,5 (4,1 %); el umbral 0,5 es convención propia. Respuesta 11-29-022, rama `titan/eje1-aplicabilidad-2026-11-29` |
| Eje 1, instrumento alternativo (correlograma cruzado), intento 1 | SIN_DECIDIR | AUC 0,6005 (11-29-023) |
| Eje 1, instrumento alternativo, intento 2 | VÁLIDO **por la letra del sello**, con tres reservas | AUC 0,6648; régimen A 0,6719 (85,3 % de los positivos), régimen B 0,6246; la cláusula del IC no podía fallar; precisión estimada cerca de 6 % al 50 % de cobertura, no medida. No dice nada todavía del 7/7 ni de los 17 relevos (11-29-024 y auditoría 11-30-01, sección 3) |
| Eje 2, tareas temporales sobre el reservorio recurrente, intento 1 | **SIN VEREDICTO** | control de resolubilidad 2 de 4 (Rec10 0,626 y Xor28 0,879 del trivial). El banco no tiene control positivo de cableado; el brazo A no es techo (los reservorios le ganan 4 a 5 veces en Xor14). Respuesta 11-30-001, rama `titan/eje2-temporal-2026-11-29`, run `46320313761` |
| Deriva externa de BANC | REGISTRADA | `banc_888_meta.feather` cambió en origen el 11-nov: sha256 `60a7c225…` contra el pinneado `86ccf5df…` (11-29-022) |
| Fase 0 del banco (F0-1 a F0-6) | sellada, **nada corrido** | `tools/fase0/SELLO-FASE0-BANCO.md`, blob `4cc0dd34` |

## NO MEDIDO

Que cada cifra coincida con su fuente; las 78 respuestas de ramas; si el parche automático del contexto largo se va a reanudar. De la sección 7: ver la sección 8 de la auditoría 2026-11-30-01.
