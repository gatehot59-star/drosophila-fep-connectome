# SELLO-INSTRUMENTO-ALTERNATIVO · eje 1 del banco, 2026-11-29

Este documento se sella ANTES de escribir y de correr el código. Decide una sola cosa: si un instrumento observacional, que no supone osciladores, recupera las aristas sinápticas conocidas del modelo a partir de espigas. No toca el freno ni el 7/7 de H_MECANISMO: eso necesitaría otro sello, y sólo si este da VÁLIDO.

## Motivo

El método de fase NO APLICÓ (sello SELLO-EJE1-APLICABILIDAD.md, intento 2, 4,1 % de 386 neuronas regulares). Este es el instrumento alternativo, elegido por no depender de la fase. No sale de los papers bajados: es un correlograma cruzado dirigido con control de flancos, un método estándar.

## Datos de entrada (fijos)

Los cuatro trenes de espigas del intento 2: `results/eje1_2026-11-29/intento_2/espigas/*.npz` (R01|B|C0|900, R01|B|C0|901, R01|A|C0|900, H2|C|C_11|900), verificados con `SHA256SUMS.txt` de ese intento. Verdad de las aristas: el parquet de Shiu (sha256 efeb23fb…), columnas Presynaptic_Index, Postsynaptic_Index y Excitatory x Connectivity.

## Instrumento

Por ensayo, sobre las neuronas con al menos 10 espigas. Para cada par ordenado (a, b), a distinto de b, y cada espiga de a en el tick t (paso de 0,1 ms):

- cuenta de señal `c_sig`: espigas de b en [t+10, t+60) ticks, es decir de 1 a 6 ms después;
- cuenta de flancos `c_fl`: espigas de b en [t+100, t+400) y en (t-400, t-100], es decir de 10 a 40 ms, a cada lado.

Esperado `E = c_fl * 50 / 600`. Puntaje `z = (c_sig - E) / sqrt(max(E, 1))`.

## Verdad

- **Positiva:** existe al menos una fila del parquet con pre = a, post = b y peso > 0.
- **No-arista:** no existe ninguna fila a hacia b.
- Los pares con filas de peso negativo y ninguna positiva se EXCLUYEN del veredicto.

## Métrica y veredicto

AUC de Mann-Whitney de `z` para positivas contra no-aristas, con los pares de los cuatro ensayos juntos, e IC95 de Hanley-McNeil.

- **NO MEDIDO** si hay menos de 30 pares positivos elegibles en total.
- **VÁLIDO** si AUC >= 0,65 y el límite inferior del IC95 >= 0,60.
- **NO VÁLIDO** si AUC < 0,60.
- **SIN DECIDIR** en cualquier otro caso.

## Controles (si alguno falla, el instrumento es INVÁLIDO y no hay veredicto)

1. **Permutación:** con las etiquetas permutadas 200 veces, la media del AUC debe quedar en [0,48; 0,52].
2. **Sintético positivo:** 100 simulaciones de 1 s con a a 50 Hz y b = copia de a retrasada 2 ms con probabilidad 0,5 más un fondo Poisson de 20 Hz. Debe dar z > 3 en al menos el 90 %.
3. **Sintético negativo:** el mismo a con una b independiente. Debe dar z > 3 en como máximo el 5 %.
4. **Verde y rojo del instrumento:** una red sintética con aristas plantadas debe dar VÁLIDO y la misma red sin plantar debe dar NO VÁLIDO.

## Descriptivo, sin veredicto

AUC por ensayo y Spearman de `z` con el peso de la arista entre las positivas.

## Lo que no mide

Confusión por tasa de disparo (las positivas podrían tener tasas distintas de las no-aristas), potencia con ensayos de 1 s, y cualquier relación con la mosca viva. Los ensayos son de humo con semillas 900 y 901.

## Qué sigue según el veredicto

- VÁLIDO: se puede sellar la aplicación a los 17 relevos de A1, con más ensayos y semillas del plan.
- NO VÁLIDO o NO MEDIDO: el eje 1 se reformula; no se afirma que el 7/7 esté confirmado ni refutado.
