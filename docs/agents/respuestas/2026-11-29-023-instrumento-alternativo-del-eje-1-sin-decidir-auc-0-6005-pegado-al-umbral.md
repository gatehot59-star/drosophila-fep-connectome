# 2026-11-29-023 · Instrumento alternativo del eje 1: el correlograma cruzado recupera las aristas apenas mejor que el azar (AUC 0,6005, IC95 [0,5968; 0,6042]) y el veredicto sellado es SIN DECIDIR

## 1. Pedido

Abraham eligió «lo alternativo» del eje 1 después de que el método de fase NO APLICó (022). 

## 2. Herramientas y máquina

GitHub (rama `titan/eje1-aplicabilidad-2026-11-29`, sin merge), sandbox de BRAIN para escribir y probar el código y Actions x64 (run 46317085575) para la corrida. Cuota: repo público, sin costo. Nada se simuló de nuevo: se analizaron los cuatro trenes de espigas del intento 2.

## 3. Qué se midió

Sello `tools/eje1/SELLO-INSTRUMENTO-ALTERNATIVO.md` (commit `fff50fe5`), fijado antes del código. Código en `dc546e8e`, disparo `47efcd35`.

**Veredicto sellado: SIN DECIDIR.** AUC 0,6005 con IC95 [0,5968; 0,6042] sobre 26.315 pares positivos y 482.559 no-aristas. La regla pide VÁLIDO con AUC >= 0,65 y piso >= 0,60, y NO VÁLIDO con AUC < 0,60. Caî 0,0005 por encima del segundo umbral: **no muevo ningún umbral después de ver el número**.

| Ensayo | pares | positivas | AUC |
|---|---|---|---|
| R01 A C0 900 | 442.724 | 20.843 | 0,6136 |
| R01 B C0 900 | 30.767 | 2.631 | 0,5560 |
| R01 B C0 901 | 35.188 | 2.808 | 0,5591 |
| H2 C C_11 900 | 195 | 33 | 0,5709 |

z mediano: positivas 0,365, no-aristas 0,025.

## 4. Evidencia cruda

- `results/eje1_2026-11-29/alt_intento_1/aplicar.log` y `resultado.json`.
- Controles en Actions, idénticos a la prueba local: sintético positivo 100/100 con z > 3, negativo 1/100, permutación media 0,5015, red plantada VÁLIDO (AUC 0,907), red sin plantar NO VÁLIDO (0,469). **PRUEBA PASS**.
- Entradas verificadas: `SHA256SUMS.txt` del intento 2 y el parquet por sha256 (efeb23fb…).

## 5. Archivos generados

Rama `titan/eje1-aplicabilidad-2026-11-29`: `tools/eje1/SELLO-INSTRUMENTO-ALTERNATIVO.md`, `tools/eje1/correlograma.py`, `.github/workflows/eje1-instrumento-alternativo.yml`, `tools/eje1/CORRER_ALT`, `results/eje1_2026-11-29/alt_intento_1/`.

## 6. Lectura

- El instrumento funciona como instrumento (los controles dan verde y rojo) y **detecta algo**: los cuatro ensayos quedan por encima de 0,5 con intervalos muy angostos. Pero la señal es débil, no cruza el 0,65 que pedía y el número agregado lo domina un solo ensayo: el régimen A aporta 20.843 de los 26.315 positivos. Los ensayos B quedan en 0,556 y 0,559.
- No es un instrumento listo para confirmar el 7/7. Tampoco está refutado. Para decidir hace falta más dato que cuatro ensayos de 1 s; cuánto más no está calculado.

## 7. Corrección de proceso

La prueba local y la de Actions imprimen las mismas líneas, pero el archivo subido difiere del probado en una variable sin uso que quité al copiarlo. El log de Actions confirma que no cambió el comportamiento.

## NO MEDIDO

- Confusión por tasa de disparo (las positivas podrían disparar distinto de las no-aristas).
- Potencia: cuántos ensayos o cuántos segundos llevarían el AUC sobre 0,65, si es que lo llevan.
- Otros regímenes y semillas del plan.
- Cualquier relación con el freno de A1 o con la mosca viva.
