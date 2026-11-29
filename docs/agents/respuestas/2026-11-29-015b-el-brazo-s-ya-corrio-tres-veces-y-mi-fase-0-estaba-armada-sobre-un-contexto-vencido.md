# 2026-11-29-015b · El brazo S ya corrió tres veces y mi fase 0 estaba armada sobre un contexto vencido: no se sella como estaba

## 1. Pedido

«Sellá la fase 0 del banco» (la de la 015).

## 2. Herramientas

Lectura de `CONTEXTO-motor.md`, del prerregistro `PR-SONDA-1 enmienda 01` (para ver el formato), de la lista de respuestas del conectoma y de `2026-10-11-008`. No se escribió ningún sello. Un commit, este archivo.

## 3. Qué encontré

`CONTEXTO-motor.md` dice en su encabezado **Última actualización: 2026-08-24**. Mi 013 y mi 015 tomaron de ahí que los brazos S y D «seguirían sin correr». **Para S es falso.** La respuesta `2026-10-11-008` (la misma máquina de respuestas que vos mismo tenés en git) lo dice con todas las letras:

- El brazo S **corrió el 23-ago en Kaggle y el 2-oct en brain-env** (sustrato feedforward): W y S indistinguibles en 4 de 4 tareas.
- El 11-oct corrió en el **sustrato recurrente** (Actions, run `38143998992`, 37/37 jobs): el cableado de la mosca **empata con su shuffle en 4 de 4** (p de Welch 0,99 / 0,86 / 0,38 / 0,96), con τ fija y con τ líquida, y **no le gana a un reservorio de ruido (0 de 4)**. Veredicto del `run.log`: «PAGA LA SPARSITY, NO LA MOSCA».
- Lo único vivo que dejó: en MultiCue la mosca tiene 0,42× el error de su shuffle con τ fija (p 0,38 con 10 semillas); pide 50 semillas.
- La respuesta también pide correr el S en la función propia del motivo (escape en lazo cerrado). Por los títulos, las `2026-10-11-010` a `014` parecen ser esa línea (por ejemplo «escape en lazo cerrado: la mosca gana a su shuffle por lateralidad»). **No las leí**, así que no sé qué dijeron.

## 4. Qué queda mal en mis entregas de hoy

- **013**: la frase «brazos S y D del motor (90 y 25 minutos) escritos y nunca corridos» es falsa para S. La línea de DualBrain-sin-gate (D) no la pude verificar.
- **015, paso 0a**: «Brazo S sobre SparseLTC, ~90 min» ya no es un paso pendiente: hay tres corridas, la última en el motivo recurrente. Sellar eso habría sido sellar un experimento que ya se hizo.
- **015, dependencias**: lo que cuenta como «base del banco» cambia. El S dice que, en cuatro tareas genéricas, **el cableado no le gana a su barajado**. Eso hay que escribirlo en el banco como resultado, no como deuda.

## 5. Fase 0, corregida, y qué sigue sin verificar

| Paso | Estado que puedo afirmar hoy |
|---|---|
| S sobre SparseLTC | **YA CORRIÓ** (3 veces). Sacar de la fase 0 |
| MultiCue con 50 semillas, mismo workflow, gratis | **PENDIENTE según la 10-11-008**; no verifiqué que no se haya corrido después |
| D (DualNoGate en la misma corrida) | **NO VERIFICADO**: la 10-11-008 corrió un brazo F (τ constante), que no es lo mismo |
| 40 nulos para la ventaja de τ compleja | **NO VERIFICADO**: figura así en un contexto vencido |
| 2 celdas de H_DEBILES | **NO VERIFICADO** más allá del CONTEXTO; por títulos no hay una respuesta posterior que lo cierre |
| Nulo combinado grado+neuropilo | **NO VERIFICADO** (PR #2 abierto) |
| F05 / Tabla 8 del Paper 1 | **NO VERIFICADO** |

## 6. Por qué no se selló

Un sello fija un criterio de veredicto antes de correr. Sellar con estos seis pasos tal como están sería fijar un criterio sobre algo que quizá ya se midió. Hay que releer primero las respuestas `2026-10-11-010` a `014`, `2026-10-14-016/020` y el CONTEXTO actual de `CONTEXTO-drosophila-fep.md` contra las respuestas de noviembre, y recién ahí redactar el prerregistro.

## 7. NO MEDIDO

- El contenido de las respuestas 10-11-010 a 014.
- Si D, los 40 nulos, H_DEBILES y el nulo combinado se corrieron después de las fechas de los contextos que leí.
- Cuánto de la 013 más depende de contextos vencidos: no revisé el resto línea por línea.
