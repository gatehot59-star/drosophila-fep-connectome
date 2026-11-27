# ENMIENDA-LIFP-001 (2026-11-26, 23:20 ART)

**Sobre:** `SELLO-LIFPROPIO-YAMADA.md` (commit 2dc6359), seccion 6, CTRL_CELDA (d).
**Estado:** corrige una afirmacion del sello. No cambia ninguna hipotesis, banda, control numerico ni expectativa.

## Que decia el sello
"(d) un mutante sin reinicio da distinto."

## Que se midio
Con refractario de 1 paso, la celda mantiene v = 0 mientras dura el refractario (`paso_lif`, `np.where(libre, ..., 0.0)`). Quitar SOLO el reinicio no cambia las espigas ni r ni la latencia: solo cambia el v registrado en el paso de la espiga. `prueba_lifp.py`, parte B, lo compara sobre una neurona suelta (80 pasos con u = 0,6, theta = 0,3) y sobre el grafo de 3 neuronas: mismas espigas, mismo r, misma latencia.

## Que queda
- La afirmacion (d) del sello era falsa: el mutante sin reinicio es EQUIVALENTE. El reinicio es redundante con REFRACTARIO >= 1.
- Los mutantes que la prueba SI detecta: sin refractario, sin reinicio ni refractario, theta ignorado, sin fuga, umbral en cero, signo de W invertido. La prueba incluye una verificacion de equivalencia que se pone roja si alguien cambia REFRACTARIO y deja de serlo.
- Ningun veredicto de LIFP depende de esto.

## Lo que la prueba NO prueba (declarado)
- `CTRL_UMB051` y `CTRL_TASA049` solo se vieron dar FALLA en un grafo sintetico (lo que tienen que hacer ahi). Que den PASA sobre los datos reales NO esta medido: depende de que el ARPACK de scipy en Actions reproduzca el radio espectral de la 051; la 054 midio diferencias relativas de 3,1e-11 entre corridas, y la sensibilidad de r_MN9 a la escala de W es de unas 6 veces, asi que se espera ~2e-10 contra una tolerancia de 1e-9 (NO MEDIDO).
- La calibracion de theta sobre datos reales no se ejercito. En el sintetico (N = 2999) llego a OK con 316 activas.
- Corrio en el sandbox de ClickUp (python 3.12.16, numpy 2.4.6, scipy 1.18.0), no en brain-env ni en Actions (numpy 2.5.3 en la 049).
