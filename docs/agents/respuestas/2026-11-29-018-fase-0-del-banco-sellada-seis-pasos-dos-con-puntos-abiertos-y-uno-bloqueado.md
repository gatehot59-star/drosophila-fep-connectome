# 2026-11-29-018 · Fase 0 del banco sellada: seis pasos con criterio fijado antes de correr, dos con puntos abiertos a enmienda y uno bloqueado por un archivo fuera de git

## 1. Pedido

«SELLA» (la fase 0 corregida de la 016, con noviembre releido en la 017). Sellar, no correr.

## 2. Herramientas y máquina

Lectura de dos sellos previos para copiar el formato (`2026-10-14-016` y `-039`). Rama nueva y un commit con **sólo el documento**. Sandbox para calcular md5 y SHA de blob. No corrió nada. Acción delicada: no.

## 3. Qué quedó sellado

- **Rama** `titan/fase0-banco-2026-11-29` (desde `main` en `71293d71`), **commit `caa2d0ef0c809383e8c9170a211e8ad86bcf32cc`**.
- **Archivo** `tools/fase0/SELLO-FASE0-BANCO.md`, 4.993 bytes, **md5 `2f8b7c28487de47613eaeb159257be7f`**, SHA de blob `4cc0dd34bc84e75c968a176d0025a282a8428c90`.
- **Verificación de que lo de git es lo hasheado:** el SHA de blob que calculé en el sandbox y el que devuelve git para la rama son iguales, y el tamaño también.

## 4. Los seis pasos, en una línea

| Paso | Qué fija el sello |
|---|---|
| F0-1 MultiCue 50 semillas | Mismo instrumento de la 10-11-008, brazos RB, RW, RS, LW, LS; SOSTENIDA si el cociente real/shuffle < 1 con p <= 0,05 en tau fija y líquida; REFUTADA si en las dos p > 0,10 |
| F0-2 H_DEBILES, dos celdas | Relanzar t3c3 y t8c0 con el código sellado; si se vuelven a perder, NO MEDIDO, no se recorta la grilla |
| F0-3 H_TAU_JUSTO | Regla con perilla por validación cruzada; SOSTENIDA si el piso del IC90 >= +1,0 punto, REFUTADA si el techo < +1,0 |
| F0-4 tau líquida entrenada | 10 semillas de entrenamiento; SOSTENIDA si p <= 0,05 y W supera a SL en al menos 8 de 10 |
| F0-5 S que conserve Dale | S_Dale definido; **el motivo con inhibición no está elegido** |
| F0-6 Brazo D | **Bloqueado**: `tres_brazos.py` está fuera de git |

## 5. Tres cosas que tu sello deja abiertas a propósito

1. **El umbral de F0-4** (8 de 10 semillas) lo fijé yo por analogía con tus sellos. No lo leyó nadie más. Es el que más merece una enmienda antes de correr.
2. **El motivo de F0-5** no existe: el de 26 neuronas tiene 0 aristas inhibitorias. Hay que elegir uno y enmendar.
3. **F0-6** necesita recuperar `tres_brazos.py` desde Kaggle (está en tu lista de 6 archivos fuera de git).

## 6. Cuándo se corre

Cada paso espera tu línea «Autorizo correr F0-n», el instrumento escrito, el humo ciego y, en F0-2, los dos reales dando 0,9465 y 0,9135. Orden propuesto: F0-2, F0-1, F0-3, F0-4, F0-5, F0-6.

## 7. NO MEDIDO

- Potencia de cada prueba.
- Código y semillas nuevas de los seis pasos: no existen todavía.
- Que los seis pasos no choquen con los sellos de A1, G1-A y HLC: no lo cotejé.
- Costo real de cada corrida (el sello no estima horas).

## Antes de firmar

| Afirmación | Instrumento | ¿Podía dar rojo? |
|---|---|---|
| lo de git es lo hasheado | SHA de blob y tamaño contra git | sí |
| el sello no contiene código | revisión del commit: un solo archivo `.md` | sí |
| los umbrales vienen de tus sellos | lectura de 10-11-008, 10-14-016 y 10-14-039 | parcial: F0-4 es mía |

--- METODO PROMETEO ---
Acción delicada: NO (documento en rama, nada corrió)
Maquina:         sandbox de ClickUp (md5 y SHA de blob)
Artefactos:      tools/fase0/SELLO-FASE0-BANCO.md en titan/fase0-banco-2026-11-29 (caa2d0ef) + esta respuesta en main + Doc de ClickUp
