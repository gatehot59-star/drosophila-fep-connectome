# H_LIFPROPIO: CORRER (2026-11-27). Veredicto del sello: SOSTENIDA x3. Salvedades que el sello no cubria.

**Pedido:** Abraham, 27-nov 14:14: "haz correr y deja de dar vueltas". Disparado sin la auditoria de la seccion 13 del sello (decision de Abraham; la auditoria queda posterior y sobre este resultado).
**Maquina:** GitHub Actions (ubuntu-latest, repo publico). Disparo: commit `c46734dc`. Salida cruda commiteada por el propio workflow: commit `89949f2d`, en `results/lifp_correr_2026-11-27/actions_correr/`.
**Instrumento y agregador:** blobs `lifp_entera.py` c8b0f8ad, `agregar_lifp.py` 4d37318c (los mismos que pasaron la prueba en Actions, commit `95bf9756`). Sello: `SELLO-LIFPROPIO-YAMADA.md` (2dc6359), sin cambios.

## MEDIDO (salida cruda: `agregado_lifp.log`, `real.log`, `agregar_stdout.log`)
- Controles: PIN, CALIB_REAL, CTRL_UMB051, CTRL_TASA049, CTRL_DISTINTA y J_COHERENTE, todos PASA. CTRL_UMB051 reproduce r_MN9 = 0,00014508600398925546 contra 0,00014508600398914338 esperado (diferencia relativa de unos 8e-13).
- Real: theta = 0,00674575567, 317 activas, estado OK, r_MN9 = 0,5, rango de MN9 = 1, latencia de MN9 = 22 pasos, J = 0,807365 (instrumento y agregador coinciden).
- Nulos con theta fijo del real: SHUF_W n = 40, r_MN9 maximo 0, J maximo 0,0549, activas mediana 15, desbocados 0. SHUF_G n = 40, r_MN9 maximo 0, J maximo 0,0029, activas mediana 24, desbocados 0. K32 (SHUF_G k32): r_MN9 = 0, 23 activas.
- Tiempos: real 88,5 s con 2,27 GB; cada trabajo de 10 nulos unos 38 s.

## VEREDICTO segun las bandas selladas (conclusion, no medicion)
- H_LIFP_MN9: SOSTENIDA (0 nulos iguales o mayores en las dos familias).
- H_LIFP_CONJUNTO: SOSTENIDA (0 y 0).
- H_LIFP_GANA: SOSTENIDA, J(LIFP) - J(UMB) = +0,4754.
- Mi apuesta escrita antes de ver era MN9 SOSTENIDA 10 %, REFUTADA 50 %. **Estaba equivocada.** Lo digo antes que las salvedades.

## SALVEDADES (lo que el sello no cubria; todas son lectura, no medicion nueva)
1. **Los nulos quedan casi apagados, y eso es ganancia, no necesariamente ruteo.** Con el mismo factor de escala del real, los nulos tienen radio espectral de 0,11 a 0,28 (leido en SHUF_G k30 a 39) contra 0,9 del real: el real tiene unas 7 veces mas ganancia de lazo (radio crudo 2164 contra 296 a 680). Con theta fijo, un nulo con esa ganancia no propaga: 15 a 24 activas contra 317. El sello preveia nulos demasiado excitables (riesgo 2), no demasiado quietos. Es la misma tension de la enmienda 048 ("ganancia concentrada en lazos" contra ruteo especifico). El sello no incluye nulos normalizados a radio 0,9 cada uno; sin esa lectura, SOSTENIDA no distingue ruteo de ganancia.
2. **MN9 esta en el techo y se enciende con otro estimulo.** r_MN9 = 0,5 es el maximo de la celda (una espiga cada dos pasos). En el humo del 27-nov (estimulo: 20 neuronas no sensoriales al azar, MN9 no incluido, `lifp_real.json` del humo) MN9 tambien dio 0,49999 con rango 1. Es decir, en el real MN9 se enciende con casi cualquier estimulo: lo medido no prueba que el azucar sea especial para MN9. Falta un control con estimulos al azar sobre el real.
3. **Sin auditoria.** La seccion 13 del sello pedia instancia fresca antes de CORRER. Se salteo por orden.

## Lo que SI sostiene la medicion
Una celda con espiga, reinicio y theta fijo reproduce el conjunto activo de Shiu con J = 0,81, contra 0,33 de UMB y 0,37 de la tasa: la nolinealidad con espiga importa para el conjunto, y el instrumento lo mide sin trampa de controles. Que sea especifico del cableado o solo de su ganancia queda abierto (salvedad 1).

## NO MEDIDO
Nulos normalizados a radio 0,9 con theta fijo; estimulos al azar sobre el real (especificidad al azucar); Yamada (sigue condicionado a su ENMIENDA-YAM); auditoria con instancia fresca; los SHUF_W 20 a 39 del LIF de Shiu.

## Propuesta (no sellada, hay que sellarla antes de correr)
Sellar y correr dos lecturas baratas (unos 10 minutos cada una en Actions): (a) los mismos 80 nulos normalizados a radio 0,9 con theta fijo del real; (b) 20 estimulos al azar sobre el real con theta fijo, r_MN9 de cada uno contra el del azucar.
