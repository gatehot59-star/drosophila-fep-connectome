# SELLO H_LIFP_R09 y H_LIFP_AZAR (2026-11-27, 14:45 ART). Escrito ANTES de correr.

**Estado de estas dos lecturas: posteriores al resultado.** Las elegi despues de ver el CORRER del sello 2dc6359 (`LECTURA.md`, commit d0cbf4df: SOSTENIDA x3 con dos salvedades). No son confirmatorias de esa hipotesis: solo la **matizan**. Un resultado de estas lecturas no puede convertir en SOSTENIDA algo que no lo era, y el veredicto original no se reescribe.
**Instrumento:** el brazo LIFP de `lifp_entera.py` (blob c8b0f8ad) sin cambios, importado por una extension nueva `lifp_ext.py`. Mismo W, tau, azucar, ventana, nulos (`le.nulo`, semilla 20261015) y theta del real (`lifp_real.json` del CORRER, theta = 0,00674575567). Bandas: las del sello 2dc6359 (`ag.banda_nulos` de agregar_mosca_entera.py, blob 5c180275). Sello de origen: `SELLO-LIFPROPIO-YAMADA.md`.

## Lectura A: H_LIFP_R09 (ganancia igualada)
Pregunta: el LIF propio, con theta fijo, ¿lleva el azucar a MN9 en el real y no en los barajados **cuando los barajados tienen la misma ganancia de lazo**?
- Los mismos 80 nulos (SHUF_W y SHUF_G, k = 0 a 39), pero cada uno **normalizado a su propio radio espectral 0,9** (`le.matriz`), en lugar del factor del real. Sin recalibrar theta: theta del real, fijo.
- Variable: r_MN9 del real (0,5) contra r_MN9 de los 40 nulos de cada familia. Bandas del sello 2dc6359 (H_LIFP_MN9): **SOSTENIDA** si ningun nulo de ninguna familia iguala o supera al real; **REFUTADA** si 5 o mas nulos de alguna familia igualan o superan; **SIN_DECIDIR** entre medio. Descriptivo: activas, J contra Shiu, desbocados (activas > 3210), latencia de MN9.
- Controles: PIN de datos; R09_RADIO (los 80 JSON existen y cada nulo guarda su radio crudo propio); R09_DISTINTO_G1 (el vector de activas de R09 **no** es identico al del CORRER con factor del real; si lo fuera, la lectura es la misma funcion).

## Lectura B: H_LIFP_AZAR (especificidad al azucar)
Pregunta: en el real, ¿MN9 queda arriba del ranking solo con el azucar o con cualquier estimulo?
- 20 estimulos: `ue.estimulo_humo(ids, annot, semilla = s)` con s = 1000 a 1019 (20 neuronas no sensoriales al azar; **excluye por construccion el azucar y MN9**). La semilla 99 del humo ya se vio y no se usa.
- Para cada estimulo: theta se **recalibra** en el real (ue.calibrar, N* = 321, tolerancia 32, igual que el real con azucar), y se mide el rango de MN9 (1 = arriba). Se cuenta **n_arriba** = estimulos con calibracion OK y rango de MN9 <= 10.
- Requisito: al menos 15 de los 20 con calibracion OK; si no, INCOMPLETO.
- Bandas: **SOSTENIDA (especifico del azucar)** si n_arriba <= 1; **REFUTADA (MN9 se enciende con cualquier cosa)** si n_arriba >= 5; **SIN_DECIDIR** si 2 a 4. Referencia con azucar: rango 1.
- Descriptivo (no decide): lo mismo con theta fijo del real (r_MN9 > 0, activas) y r_MN9 de cada estimulo.
- Controles: PIN; ningun estimulo contiene azucar ni MN9; calibracion OK en >= 15.

## Lectura conjunta (se fija ahora)
| R09 MN9 | AZAR | Lectura |
|---|---|---|
| SOSTENIDA | SOSTENIDA | El cableado real lleva el azucar a MN9 con celda de espiga, a igual ganancia y especifico al estimulo. Es el resultado fuerte. |
| SOSTENIDA | REFUTADA | Igual ganancia, el real gana; pero MN9 es un sumidero generico del real: ruteo si, especificidad al azucar no. |
| REFUTADA o SIN_DECIDIR | cualquiera | El SOSTENIDA del CORRER era ganancia concentrada en lazos, no ruteo. Cae la lectura "cableado especifico"; queda solo el resultado J = 0,81 de la celda con espiga. |

## Apuestas (antes de ver)
R09 MN9: SOSTENIDA 25 %, SIN_DECIDIR 30 %, REFUTADA 45 %. AZAR: SOSTENIDA 20 %, SIN_DECIDIR 20 %, REFUTADA 60 % (hay un dato previo ya visto: en el humo, con semilla 99, MN9 quedo en rango 1).

## Fuera de este sello
Yamada (sigue condicionado a ENMIENDA-YAM), auditoria con instancia fresca (pendiente, sobre todo el conjunto), y cualquier ajuste de theta, K o ventana.
