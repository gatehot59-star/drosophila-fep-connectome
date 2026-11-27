# H_LIFP_R09 y H_LIFP_AZAR (2026-11-27): R09 REFUTADA, AZAR NO_MEDIDO. Y una errata mia sobre el CORRER.

**Pedido:** Abraham, "hazlo": sellar y correr las dos lecturas propuestas en `results/lifp_correr_2026-11-27/LECTURA.md`.
**Sello:** `SELLO-LIFP-R09-AZAR.md` (commit 1a4074b3), escrito antes de correr. Instrumento: `lifp_ext.py` (sobre `lifp_entera.py` c8b0f8ad sin tocar). Corrida en Actions, commit del workflow 99a70dbf (`results/lifp_ext_2026-11-27/actions_correr/`). Re-agregacion con el agregador corregido: commit a0256584 (`results/lifp_ext_2026-11-27/reagregado/`). Se corrio sin la auditoria de la seccion 13, por orden de Abraham.

## MEDIDO (salida cruda: `reagregado/agregar_stdout.log` y los `ext_*.json`)
- **R09** (80 nulos normalizados cada uno a su radio 0,9, theta fijo del real = 0,00674575567): SHUF_W n = 40, r_MN9 maximo 0,5, **31 de 40** nulos con r_MN9 >= real (0,5); SHUF_G n = 40, **29 de 40**. Activas mediana 108.037 y 98.514 (desbocados: 40 y 39 de 40), J maximo 0,0031 y 0,0047. Controles PIN, CONTROLES_REAL, R09_COMPLETO y R09_DISTINTO_G1: PASA.
- **AZAR** (20 estimulos al azar, semillas 1000 a 1019, theta recalibrado a 321 activas, tolerancia 32): la calibracion cae en estado OK en **3 de 20** (semillas 1001, 1014 y 1019); las otras 17 quedan FUERA, con activas entre 20 y 282. Control AZAR_CALIB (>= 15 de 20): **FALLA**. Controles PIN, CONTROLES_REAL y AZAR_LIMPIO: PASA.
- Descriptivo (no decide): en los 20 estimulos, con theta recalibrado y con theta fijo del real, **MN9 queda apagado** (r_MN9 = 0, rango 0 en los 40 casos; con theta fijo las activas van de 2 a 746).

## VEREDICTO segun el sello (conclusion, no medicion)
- **H_LIFP_R09_MN9: REFUTADA** (el sello pide 5 o mas nulos de alguna familia iguales o mayores; hay 31 y 29).
- **H_LIFP_AZAR: NO_MEDIDO** (control de calibracion en rojo; la regla del sello es INCOMPLETO / no decide).
- Lectura fijada antes de ver (fila 3 de la tabla del sello): el SOSTENIDA del CORRER era ganancia concentrada en lazos, no ruteo: **cae la lectura "cableado especifico"**. Queda el resultado de la celda: J = 0,81 contra Shiu (0,33 UMB, 0,37 tasa).
- Mis apuestas escritas antes: R09 REFUTADA 45 % (acerto); AZAR REFUTADA 60 % (no hay veredicto; lo descriptivo va en contra de la apuesta).

## Matices que importan
1. **R09 con theta fijo no es una prueba limpia.** Con la ganancia igualada, los nulos se desbocan: unas 100.000 de 138.639 neuronas activas, y MN9 llega al techo en alrededor del 75 %. El CORRER tenia el extremo contrario (nulos con 15 a 24 activas). Entre los dos extremos esta lo justo: **cada nulo recalibrado a 321 activas**, como hizo la 050 con UMB. Eso no esta medido, y es lo unico que separaria ruteo de ganancia. El sello original fijo theta por pedido ("fijalo con el real"); lo que se ve ahora es el costo de esa eleccion.
2. **AZAR no se pudo calibrar:** con espiga, la cantidad de neuronas activas salta con theta (cascadas), y la biseccion cae FUERA de la tolerancia en 17 de 20. No es un resultado sobre MN9, es un limite de la calibracion para estimulos al azar.
3. **Errata mia sobre el CORRER.** En `results/lifp_correr_2026-11-27/LECTURA.md` escribi que "en el real MN9 se enciende con casi cualquier estimulo". Eso salio de **una sola semilla** (la 99 del humo, con MN9 en rango 1). Con 20 semillas nuevas MN9 no se enciende en ninguna (descriptivo, ver arriba). La salvedad queda **retirada como afirmacion general** y corregida en ese archivo.
4. **Error mio del agregador.** La primera version acoplaba los controles de las dos lecturas: AZAR_CALIB en rojo dejaba tambien a R09 en NO_MEDIDO, y el sello los lista por lectura. Lo corregi, lo probe (control en rojo de AZAR no apaga R09) y re-agregue los mismos JSON. Los numeros de R09 ya se veian en el log de la primera pasada (mn9_max 0,5; 108.037 activas), antes de arreglar el agregador; se declara.

## NO MEDIDO
Nulos recalibrados a 321 activas por grafo; AZAR con una calibracion que funcione con espigas; Yamada (sigue condicionado); auditoria con instancia fresca.

## Propuesta (hay que sellarla antes)
Sellar y correr los 80 nulos con theta **recalibrado por grafo** a 321 activas (tolerancia 32), y comparar r_MN9 del real contra esos. Costo: unos 90 s por nulo, repartidos en 8 trabajos, 15 a 20 minutos. Si sale SOSTENIDA, el ruteo especifico queda sostenido con ganancia y actividad igualadas; si no, la ventaja del real es ganancia.
