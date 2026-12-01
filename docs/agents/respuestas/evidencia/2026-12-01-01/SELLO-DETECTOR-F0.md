# SELLO-DETECTOR-F0 · fase 0 del detector de fallas que aprende en el chip (H1)

Sellado el 2026-12-01 en `main` **antes** de correr. Pedido de Abraham: «mientras sella y corre las pruebas diseñadas». Diseño escrito en la respuesta 2026-11-30-006; este archivo lo congela. Cualquier cambio posterior a banco.py, verificar.py, arnes.c, la cabecera o MD5-CWRU.txt invalida el sello: el runner registra sus md5 en md5_instrumentos.txt y quien lea el resultado los compara con los de abajo antes de aceptar el veredicto.

## Pregunta

¿El motor DBC3 en C, con pesos aleatorios congelados y **sólo la lectura entrenada por ridge** (sin gradiente, idea de Nizhni Nóvgorod), iguala o supera a métodos sin motor del mismo presupuesto de memoria al detectar fallas de rodamiento con datos públicos (caso de uso de San Petersburgo, LETI 2023, sobre CWRU), entrenando en una carga y probando en otra?

Falsador: si en el modo B (el producto) el motor da NO_IGUALA, **el motor no entra al producto** y el detector se vende con la regla simple.

## Instrumentos sellados (md5)

| archivo | md5 | líneas |
|---|---|---|
| banco.py | e0ff6e51475b5f0271487f33a898ca4a | 1103 |
| verificar.py | 24ac30978bca4a0d3e830fe5f61c6dc6 | 173 |
| arnes.c | 127688a64bc6df5f5d6640c79b101374 | 123 |
| dbc3_motor_reconstructed.h | 6199c45246ad48e2ff4261654f705069 | (blob 47812b447edfe847860aaac13f4eb1049756182e, rama titan/dbc3-serious-kaggle-staging) |
| MD5-CWRU.txt | (el mismo de docs/agents/respuestas/evidencia/2026-11-30-006/MD5-CWRU.txt, blob 54569a7433ed5b3c84da6c066a3500cea35e70b5) | 30 |

Compilación del arnés: `gcc -std=c99 -O2 -Wall -Wextra -Werror -ffp-contract=off -o arnes arnes.c -lm`.
Entorno: Python 3.12, numpy 2.4.6, scipy 1.18.0, scikit-learn 1.9.0 (pins exactos, ruedas cp312 manylinux x86_64 verificadas en PyPI el 2026-11-30). Máquina: Actions x64 ubuntu-24.04, repo público.

## Datos

30 registros de CWRU a 48 kHz, lado motor, canal DE, cargas 1, 2 y 3 HP, 10 clases:
normal 98, 99, 100 · IR007 110, 111, 112 · B007 123, 124, 125 · OR007@6 136, 137, 138 · IR014 175, 176, 177 · B014 190, 191, 192 · OR014@6 202, 203, 204 · IR021 214, 215, 217 · B021 227, 228, 229 · OR021@6 239, 240, 241.
Se bajan de `https://engineering.case.edu/sites/default/files/<n>.mat` y se verifican contra MD5-CWRU.txt. No se commitean (licencia y tamaño). La carga 0 queda afuera porque 174.mat trae la clave X173 con 63.788 muestras.

Preproceso igual para todos: diezmado 48 → 12 kHz (FIR de 255 coeficientes, Hamming, corte 5.500 Hz), 93 ventanas de 1.024 muestras sin solape, Hann, 36 bandas de energía en log10 sobre los bins 1 a 426 (11,7 a 4.992 Hz). Ruido blanco agregado en cuatro condiciones: K0, K1, K2, K3 = 0, 1, 4 y 16 veces el valor eficaz de 98.mat diezmado.

## Brazos

Modo A, diagnóstico de 10 clases, 6 pares entrenar-carga → probar-carga, exactitud balanceada:
sin motor R (centroide con varianza común), R_ema, L (ridge), L_ema, N (MLP de 146 ocultas), N_ema; con motor M; ablaciones M_sinmem (estado reiniciado en cada paso) y M_baraj (ventanas en orden barajado).

Modo B, una clase (el producto: aprender «normal» en una carga y detectar fallas en otra), AUC y TPR sin falsas alarmas:
sin motor R, R_ema, L_pred; con motor M_estado y M_pred; ablaciones M_estado_sinmem y M_pred_sinmem.

Motor: pesos Xavier uniformes congelados por semilla, b_tau −2, LN_GAMMA 0,06 (retención por paso 0,8835 frente a 0,881 del promedio exponencial), recorte ±8, 10 semillas. La entrada de la cabeza se extrae con 5 pasadas con W_head de selección. Lectura por ridge con validación dejando uno afuera, λ en {1e-8 … 100}.

## Regla de veredicto (por modo y condición)

Δ = mejor brazo con motor − mejor brazo sin motor, promediados sobre semillas y pares. IC 95 % por bootstrap sobre los 6 pares (10.000 remuestreos, semilla 20261130) con la elección del mejor de cada lado **dentro** de cada remuestreo. Margen 0,02.

- SUPERA si el IC inferior > +0,02.
- NO_IGUALA si el IC superior < −0,02.
- IGUALA si el IC cae entero en [−0,02, +0,02]; IGUALA_EN_TECHO si además el mejor sin motor ≥ techo (0,98 en A, 0,995 en B).
- SIN_DECIDIR en cualquier otro caso.

Condición decisiva: la primera de K0, K1, K2, K3 que no está en techo y es resoluble (algún brazo ≥ 0,70 en A, ≥ 0,80 en B). Si ninguna, manda K0 y se declara que el dato no discrimina.

## Controles (cualquiera en rojo deja ese modo SIN VEREDICTO)

- C0 md5 de la cabecera; C1 md5 de los 30 datos.
- C2 misma carga (mitades de cada registro): A ≥ 0,95, B ≥ 0,99.
- C3 etiquetas barajadas ≤ 0,20 en A; normal contra normal entre 0,25 y 0,75 en B.
- C4 sonda del arnés en C contra numpy ≤ 1e-3.
- C5 detector dentro del motor: diferencia relativa ≤ 1e-3 y desacuerdo ≤ 0,001.
- C6 las ablaciones son funciones distintas (diferencia > 1e-3).

## Decisión de producto

Pisos en K0: A ≥ 0,90; B con AUC ≥ 0,95 y TPR sin falsas ≥ 0,90.
- B en SUPERA y piso cumplido: EL MOTOR ENTRA AL PRODUCTO.
- B en IGUALA o IGUALA_EN_TECHO y piso cumplido: ENTRA SIN VENTAJA DEMOSTRADA.
- B en NO_IGUALA: EL MOTOR NO ENTRA AL PRODUCTO.
- Cualquier otro caso: SIN DECISION.

Descriptivo aparte, sin veredicto: ancho de banda con las primeras 12, 4 y 2 bandas, para orientar la compra del sensor.

## Autoprueba previa

`python3 -W ignore banco.py --prueba --motor ./arnes` en el sandbox (Python 3.12.16, numpy 2.4.6, scipy 1.18.0, sklearn 1.9.0, gcc 14.2.0): **45/45 PASS en 52,1 s**, seis mutantes en rojo (pesos cruzados, selección corrida, sin barajar, lectura cruzada, archivo alterado, sin scikit-learn). El log crudo va junto a este sello.

Ensayo general de punta a punta sobre el sintético «ruidoso» (30 archivos con el mismo formato que CWRU, 4 condiciones, 10 semillas, MLP incluida): exit 0 en 327,9 s de pared en el sandbox de 4 núcleos; el verificador independiente dio **COINCIDE (0 fallas)**. En ese sintético C2 dio ROJO en A (0,606) y en B (0,531), así que los dos modos quedaron SIN VEREDICTO: es la prueba de que el control de misma carga puede frenar el veredicto. Logs crudos: ensayo_sintetico.log y ensayo_sintetico_verificar.log.

## Lo que este sello NO puede decir

CWRU tiene fallas sembradas y es fácil: un techo acá no prueba funcionamiento en campo. No mide aritmética entera (Kiev), ni tiempo ni memoria en una placa física, ni micrófono (CWRU es acelerómetro). Los pesos del motor son aleatorios: no evalúa ningún motor entrenado.

## Debilidades conocidas antes de correr (declaradas, no corregidas)

- En el ensayo sintético el ridge de L_pred y de M_pred eligió siempre λ = 100, el tope de la grilla: la predicción del cuadro siguiente degeneró a casi constante y M_pred quedó igual a su ablación M_pred_sinmem (diferencia máxima por semilla 1,6e-4). C6 sólo compara las ablaciones del modo A, así que **no** detecta esto en el modo B. Si en CWRU vuelve a pasar, M_pred no dice nada sobre la memoria del motor y la lectura correcta del modo B es la de M_estado contra su ablación. Se deja así porque el diseño se autorizó tal como estaba; ampliar la grilla sería un intento 2 con sello nuevo.
- El veredicto del modo B elige el mejor de M_estado y M_pred: si M_pred degenera, compite como un predictor casi constante y no como el motor.
