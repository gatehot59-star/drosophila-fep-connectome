# SELLO-EJE1-APLICABILIDAD · 2026-11-29

**Qué sella:** el criterio con el que se decide, ANTES de correr nada, si el método de reconstrucción de conectividad por fase (Rosenblum y Pikovsky 2023, Front. Netw. Physiol. 3:1298228) puede aplicarse a las neuronas de los relevos de 009-A1. **No sella código ni corrida.** No sella una hipótesis sobre el cableado: es una compuerta de aplicabilidad.

## Pregunta

¿Las neuronas de los relevos disparan con una regularidad que permita definir una fase por neurona? El método asume nodos oscilatorios (o pulsantes con fase) y observar todos los nodos. Las entradas de 009-A1 son trenes de Bernoulli a tasa fija (`TASA_A` 150 Hz, `TASA_DRIVER` 50 Hz, `TASA_BLANCO` 25 Hz en `comun_a1.py`), así que una predicción previa y **falsable** es que los intervalos entre espigas serán irregulares.

## Conjunto

Cuatro ensayos de humo del manifiesto `267ca1d0820193fff08a79875a1d1bd6a36d8633e203db9e0ee3d7304c5e3dd9`, semillas fuera del contrato: `R01|B|C0|900`, `R01|B|C0|901`, `R01|A|C0|900`, `H2|C|C_11|900`. Neuronas analizadas: `x`, los `G` y las `mirar` del sujeto de cada ensayo, que tengan **al menos 10 espigas** en el ensayo. Para cada una, el coeficiente de variación de los intervalos entre espigas, `CV = desviación estándar / media`, calculado sobre los intervalos en ticks de 0,1 ms.

## Regla de veredicto

Sea `n` la cantidad de neuronas elegibles (agrupadas las cuatro corridas) y `f` la fracción con `CV <= 0,5`.

- **APLICA** si `n >= 10` y `f >= 0,8`.
- **NO_APLICA** si `n >= 10` y `f <= 0,2`.
- **SIN_DECIDIR** si `n >= 10` y `0,2 < f < 0,8`.
- **NO_MEDIDO** si `n < 10`, o si algún ensayo sale INVALIDO_TECNICO, o si el instrumento no pasa su prueba propia.

El umbral `CV <= 0,5` es convención mía (un tren de Poisson tiene CV cercano a 1; uno periódico, cercano a 0), **no viene de un paper**.

## Control que tiene que dar rojo

Antes del análisis real, `analizar.py --prueba` pasa por la misma función un tren **periódico** sintético (debe dar CV <= 0,5) y un tren **de Bernoulli** sintético (debe dar CV > 0,5). Si cualquiera falla, el veredicto es NO_MEDIDO.

## Lo que este sello NO decide

- No decide si hay conectividad estructural contra efectiva en el freno.
- No elige la herramienta alternativa si da NO_APLICA.
- El modelo es un LIF de Shiu guiado por entrada externa; que NO_APLICA aquí no dice nada sobre la mosca viva.

## Enmiendas

Cualquier cambio de este criterio va como enmienda sellada **antes** de correr.
