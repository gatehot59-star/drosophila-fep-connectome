# Intento 2 de la fase 0 del detector, en brain-env

Resultado crudo de la corrida del 2026-12-01. Quedó sin commitear ese día porque una pausa de seguridad frenó el push. Abraham la levantó el 2026-12-03 y lo subió la instancia que auditó este trabajo (docs/auditorias/2026-12-03-01-*.md). Los archivos son los que escribió la corrida: no se cambió ningún número.

- Sello: main 72b92fa, SELLO-DETECTOR-F0.md (md5 c5fd1fd2c53b1e05a7ec238d99533c4b).
- Alcance: motor con pesos al azar y congelados (10 semillas), con sólo la lectura entrenada. No dice nada de un motor entrenado.
- Por qué no en Actions: el intento 1 (run 46630175891) murió bajando los datos. La anotación del job dice «Process completed with exit code 18», que en curl es una transferencia cortada. El recibo 2026-12-01-01 lo llamó «404 de CWRU»; ese 404 lo devolvió GitHub por un archivo que el runner nunca escribió (auditoría 2026-12-03-01, R1).
- Máquina: brain-env, contenedor en la portátil. Linux 4.19.0-27-amd64, 2 núcleos, Python 3.12.14, numpy 2.4.6, scipy 1.18.0, scikit-learn 1.9.0, gcc 14.2.0 (Debian 14.2.0-19). Carga del host entre 4 y 6 durante la corrida.
- Guion: correr.sh (md5 eedc72dca432a027bcacd35479303cdd).
- Tiempos (UTC): inicio 12:24:00, fin 13:03:11. Autoprueba 45/45 en 425 s. Medición 1.909 s de pared, 9.180.774 pasos del motor.
- Datos: se bajaron de CWRU dentro de brain-env, porque el contenedor no ve la carpeta de la portátil donde ya estaban. En el primer arranque del guion CWRU devolvió un 503 (reintentado) y cortó 241.mat (curl 18, faltaban 3.263.661 bytes); en el segundo volvió a cortarlo (faltaban 4.230.031); y otra vez durante la reanudación a mano (faltaban 6.278.831). 241.mat se completó con curl -C - y dio el md5 sellado 59075f896aff3d1ba3572135361c39fb. Los dos arranques cortados no midieron nada; sus logs son correr_descarga_cortada.log y correr_descarga_cortada_2.log.
- Veredicto: banco.log y verificar.log. Modo A NO_IGUALA (decide K0), modo B NO_IGUALA (decide K3), controles en verde, «EL MOTOR NO ENTRA AL PRODUCTO». El verificador aparte coincide, 0 fallas.

## resultados.json, en cinco partes

El original mide 145.688 bytes (md5 28ad0ddd31d2e75d5fc59d8fd648a8a1). El conector de GitHub sólo acepta texto pegado, así que va el mismo contenido sin la sangría, en cinco JSON válidos: resultados.K0.json, resultados.K1.json, resultados.K2.json, resultados.K3.json y resultados.resto.json. Para rearmarlo y comprobar el md5:

    python3 partes.py unir . resultados.json

partes.py corrió en brain-env antes de subir: el rearmado dio el md5 original y, con un dígito cambiado en una parte, dio distinto y salió con error.

| archivo | bytes | md5 |
|---|---|---|
| resultados.K0.json | 17.858 | d0e1a26a82f874f33617d0c56f5347ea |
| resultados.K1.json | 17.444 | 4fc1aeec873b7147e38758811dfce99f |
| resultados.K2.json | 22.384 | 4cf897381b40c3cfdbe1d60d04ada370 |
| resultados.K3.json | 24.696 | f7d3b9f96ff790bb77fc80ca95e29527 |
| resultados.resto.json | 6.145 | 46092fabcc8c5d25b41e04bc7922cc4a |

## md5 de los logs, tomados en brain-env

| archivo | bytes | md5 |
|---|---|---|
| autoprueba.log | 3.034 | a25c6599f83f6bdaa94a011ddc4573be |
| banco.log | 4.117 | 58cf4d5f68c5cc8f0216c43525da4dec |
| verificar.log | 10.892 | 189eac2a1f2de462adf580c7d0882a00 |
| compilar.log | 7 | 8693040c16e8a1f6540a215eed893d96 |
| entorno.txt | 182 | f44dac75841193356a2f888dfaa5ad46 |
| md5_instrumentos.txt | 295 | ec912513770c50f5c02403c3b9fb0864 |
| md5_contra_sello.log | 115 | 53542917a4788569b36d6c181b5abced |
| md5_datos.log | 358 | dafafb15f90ad6253d387e430a503c56 |
| correr_descarga_cortada.log | 863 | a5f75c73901aa26f603a9373338b039e |
| correr_descarga_cortada_2.log | 814 | 0cc3425b1a8f4ad4a34c2ed1d26cfe10 |

correr.log (8.275 bytes, md5 48ab5e40a7aa7271426a0b594f9a4e2d) no se sube porque repite a los demás. Comprobado por md5 en brain-env: es la línea «inicio 2026-12-01T12:24:00Z», md5_instrumentos.txt, md5_contra_sello.log, el aviso de pip (una línea vacía y dos que empiezan con [notice]), entorno.txt, md5_datos.log, autoprueba.log, banco.log y la línea «FIN 2026-12-01T13:03:11Z», en ese orden.

## Extraído del json (descriptivo, sin veredicto)

Lambda del ridge de M_pred: 100, el tope de la grilla, en 30 de 30 ajustes en cada condición. Es la debilidad que el sello declaró antes de correr: M_pred degeneró a un predictor casi constante y su AUC es igual, a cuatro decimales, a la de M_pred_sinmem en las cuatro condiciones.

Lambda de M (modo A): K0 1e-05 ×18, 1e-04 ×11, 1e-06 ×1; K1 1e-04 ×27, 1e-05 ×2, 1e-03 ×1; K2 1e-03 ×17, 1e-04 ×13; K3 1e-03 ×25, 1e-02 ×3, 1e-04 ×2.

Ancho de banda (primeras bandas de las 36, K0, sin motor):

| bandas | hasta Hz | A R | A R_ema | A L | A L_ema | B AUC R | B AUC R_ema | B TPR0 R | B TPR0 R_ema |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 1693,4 | 0,5706 | 0,6342 | 0,5871 | 0,6007 | 0,9509 | 0,8888 | 0,8392 | 0,8631 |
| 4 | 568,4 | 0,6090 | 0,7262 | 0,4319 | 0,4545 | 0,9700 | 0,9937 | 0,8446 | 0,9730 |
| 2 | 287,1 | 0,2057 | 0,2699 | 0,1704 | 0,1973 | 0,6370 | 0,7023 | 0,1514 | 0,2683 |

## Antes de usar estos números

El AUC y el TPR sin falsas alarmas del modo B ponen el umbral mirando la carga de prueba. Con el umbral aprendido en la carga de entrenamiento (campos fpr_umbral y tpr_umbral de cada parte), en K0 la regla R marca como falla el 87 % de las ventanas del rodamiento sano de la otra carga, y R_ema el 100 %. Detalle en la auditoría 2026-12-03-01, R6.
