# SELLO-INSTRUMENTO-ALT2 · segundo intento del instrumento alternativo, eje 1, 2026-11-29

Se sella ANTES de escribir y correr el código nuevo. Antecedente: el primer intento dio SIN DECIDIR con AUC 0,6005 (respuesta 2026-11-29-023), sobre cuatro ensayos de 1 s y con un solo ensayo aportando 4 de cada 5 positivos. Este sello no cambia el instrumento ni sus umbrales: agrega datos y dos condiciones más para poder declarar VÁLIDO.

## Datos nuevos

Sujeto R01 sin máscara (C0), 10 s por ensayo (100.000 ticks de 0,1 ms), con las mismas fuentes y tasas que usa el manifiesto del plan (sha256 267ca1d0…): régimen A con semillas 1001 a 1006 y régimen B con semillas 1011 a 1016. Esas semillas no pertenecen al plan (0 a 19) ni al humo (900, 901). Total: 12 ensayos. El modelo, el parquet y la completeness son los mismos del intento 2, con sus sha256 fijados.

## Control de reproducción (si falla, no hay veredicto)

La ruta de código nueva, con la semilla 900 y 1 s en el régimen B, tiene que dar la huella de espigas `fe00b8c895f58703` que dio R01|B|C0|900 en el humo del 2026-11-03 con el runner original. Si difiere, el simulador nuevo no es equivalente y los 12 ensayos no se analizan.

## Instrumento

Idéntico al sellado en SELLO-INSTRUMENTO-ALTERNATIVO.md: ventanas, fórmula de z, verdad de las aristas y controles sintéticos. No se toca ningún parámetro.

## Veredicto primario

AUC de Mann-Whitney de los 12 ensayos juntos, con IC95 de Hanley-McNeil y las mismas reglas: NO MEDIDO con menos de 30 positivas; VÁLIDO con AUC >= 0,65 y piso del IC >= 0,60; NO VÁLIDO con AUC < 0,60; SIN DECIDIR en cualquier otro caso.

## Condiciones adicionales para declarar VÁLIDO

Si el primario da VÁLIDO, tienen que cumplirse las dos; si alguna falla, el veredicto baja a SIN DECIDIR:

1. **Por régimen:** AUC >= 0,60 en el régimen A solo y en el B solo, cada uno con sus 6 ensayos juntos.
2. **Control de tasa:** los pares se estratifican por (tercil de tasa de a, tercil de tasa de b), con los terciles calculados por ensayo entre las neuronas elegibles. Se usan los estratos con al menos 30 positivas y 30 no-aristas. La AUC estratificada es la media de las AUC de cada estrato ponderada por sus positivas, y tiene que ser >= 0,60. Con menos de 3 estratos válidos, esta condición queda NO MEDIDA y VÁLIDO no se puede declarar.

## Controles

Los sintéticos y la permutación del sello anterior (`correlograma.py --prueba`) tienen que pasar otra vez en el mismo run.

## Lo que no decide

Nada sobre el 7/7 ni sobre el freno de A1: si el resultado es VÁLIDO, hace falta otro sello para aplicarlo a los 17 relevos. Es un solo sujeto (R01), con entradas Bernoulli a tasa fija. No dice nada de la mosca viva.

## Qué sigue según el veredicto

- VÁLIDO: se sella la aplicación a los 17 relevos.
- SIN DECIDIR o NO VÁLIDO: este instrumento se descarta o se reformula. No se vuelve a mover el umbral ni se agregan ensayos hasta que pase.
