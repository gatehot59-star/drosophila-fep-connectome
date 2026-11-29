# 2026-11-29-022 · Eje 1: el método de fase NO APLICA a los relevos de A1 (4,1 % con CV<=0,5 sobre 386 neuronas); y el archivo de BANC cambió en origen el 11-nov

## 1. Pedido

«la uno»: la prueba de aplicabilidad del método de Rosenblum y Pikovsky sobre una corrida de 009-A1.

## 2. Herramientas y máquina

- GitHub MCP: rama `titan/eje1-aplicabilidad-2026-11-29` (desde `titan/a1-runner-2026-11-03`), cinco pushes y esta respuesta en `main`.
- **Actions x64** (repo público, sin cuota): run `46314909001` (intento 1, cayó en el censo) y run `46315149315` (intento 2, success en los 6 pasos).
- Host del portátil vía gateway, solo para consultar la API pública de Actions y las cabeceras del archivo de BANC.
- No toqué el runner de A1: `dump_espigas.py` intercepta `comun_a1.huella_espigas` y devuelve lo mismo que la original.

## 3. Qué se midió

| # | Afirmación | Instrumento | ¿Podía dar rojo? | Veredicto |
|---|---|---|---|---|
| 1 | El criterio quedó fijado antes de correr | `SELLO-EJE1-APLICABILIDAD.md`, commit `d8e68ff8`, anterior al código (`c5a3631a`) y al disparo | sí: si el commit fuera posterior, el orden lo delata | PASS |
| 2 | El analizador distingue lo regular de lo irregular | `analizar.py --prueba`: periódico CV=0,0; Bernoulli CV=1,039 | sí: lo probé con trenes extremos (todo periódico da APLICA, todo Bernoulli da NO_APLICA, mezcla 1/3 da SIN_DECIDIR) | PASS |
| 3 | Las espigas capturadas son las del runner de A1 | los 4 `espigas_sha256` coinciden con los del humo del 3-nov (`fe00b8c8`, `ee2fa980`, `90e67662`, `39e101b9`) | sí: otro código o otra red daría otra huella | PASS |
| 4 | **Veredicto sellado** | `analizar.py --espigas` sobre 4 ensayos, 386 relevos elegibles (≥10 espigas) | sí | **NO_APLICA**: `f` = 0,041 |

CV mediano de los relevos por ensayo: 0,71 (H2), 0,92 (R01 A), 0,89 y 0,90 (R01 B). `x`: 0,81, 0,46, 1,19 y 1,25.

## 4. Evidencia cruda (verbatim)

`results/eje1_2026-11-29/intento_2/analisis.log` en la rama:

```
PRUEBA periodico CV=0.0 bernoulli CV=1.039030907683844 n_bern=47 -> PASS
VEREDICTO NO_APLICA n=386 f=0.041 invalidos=[]
ENSAYO {"cv_x": 0.8122973006148787, "ensayo": "H2__C__C_11__900", "espigas_total": 436, "n_relevo_elegibles": 2, ...}
ENSAYO {"cv_x": 0.4607740625325971, "ensayo": "R01__A__C0__900", "espigas_total": 33992, "n_relevo_elegibles": 106, ...}
ENSAYO {"cv_x": 1.1894217776697642, "ensayo": "R01__B__C0__900", "espigas_total": 5154, "n_relevo_elegibles": 139, ...}
ENSAYO {"cv_x": 1.2489542885471112, "ensayo": "R01__B__C0__901", "espigas_total": 5804, "n_relevo_elegibles": 139, ...}
```

`RESULTADO.txt`: `run=46315149315 ... job=success intento=success censo=success prueba=success espigas=success analisis=success`.

## 5. Lectura

- **El método de fase no aplica tal cual a este modelo:** los relevos disparan de forma irregular, con CV cercano a 1, como corresponde a neuronas guiadas por trenes de Bernoulli. No tienen una fase estable.
- **Alcance:** cuatro ensayos de humo con semillas fuera del contrato, un modelo LIF guiado por entrada externa y el criterio `CV <= 0,5`, que es mío. No dice nada de la mosca viva ni de otros regímenes de entrada.
- **Lo que sigue en el eje 1:** una herramienta para espigas sin supuesto de oscilación (modelos lineales generalizados o transferencia de entropía). No salen de los papers bajados y no están evaluadas. Los tiempos de espigas de estos cuatro ensayos quedan guardados en la rama.

## 6. Hallazgo aparte: deriva de la entrada externa de BANC

`banc_888_meta.feather` ya no coincide con el sha256 fijado el 3-nov: ahora `60a7c225…` contra `86ccf5df…`, con `last-modified` del **2026-11-11 04:51 GMT** (`x-goog-generation: 1794372660597213`). El intento 1 cayó por eso. Cualquier paso que baje esa entrada desde el origen **no reproduce** lo medido hasta el 3-nov. La prueba de hoy es de FlyWire y no depende de BANC; el censo del intento 2 lo registra como `DERIVA_BANC_META` sin cortar. **No sé si los resultados de BANC de noviembre se ven afectados:** no los revisé.

## 7. Archivos

- En la rama `titan/eje1-aplicabilidad-2026-11-29`: `tools/eje1/` (sello, `analizar.py`, `dump_espigas.py`, `CORRER`), `.github/workflows/eje1-aplicabilidad.yml` y `results/eje1_2026-11-29/intento_1` y `intento_2`. Sin merge.
- Commits: sello `d8e68ff8`, código `c5a3631a`, disparo 1 `0fdbd01f`, workflow corregido `f2ac7cbe`, disparo 2 `75ac6a64`.

## 8. NO MEDIDO

- Otros regímenes de entrada y semillas del contrato; solo se usaron cuatro ensayos de humo.
- Si el método funciona con modelos de entrada periódica.
- El resultado de `paso12.py` sobre BANC con el meta nuevo (no leí esa parte del log).
- Que los resultados de BANC ya medidos cambien con el archivo nuevo.
- Que `dump_espigas.py` pase las verificaciones de huellas de entrada que `runner_a1.main()` hace: llama directo a `ensayo()`; la igualdad de huellas de espigas lo respalda.

--- METODO PROMETEO ---
Acción delicada: NO (rama aparte, repo público, sin merge)
Maquina:         Actions x64
Artefactos:      docs/agents/respuestas/2026-11-29-022-... + rama titan/eje1-aplicabilidad-2026-11-29 + Doc de ClickUp
