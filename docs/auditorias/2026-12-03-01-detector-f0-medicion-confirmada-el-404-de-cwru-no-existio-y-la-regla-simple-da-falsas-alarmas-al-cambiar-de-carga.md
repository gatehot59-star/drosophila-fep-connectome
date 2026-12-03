# Auditoría 2026-12-03-01 · Detector F0 y motor DBC3 (trabajo del 30-nov y 1-dic): la medición se sostiene, el «404 de CWRU» no existió y la regla simple da falsas alarmas al cambiar de carga

**Estado de este archivo: COMMITEADO en `main`.** Se escribió y se entregó por chat el 3-dic a las 17:47 (ART), con una pausa de seguridad abierta desde el 1-dic que frenaba toda escritura. Abraham la levantó y aprobó los commits a las 19:51; recién entonces entró al repo. Las secciones 1 a 8 describen lo auditado tal como estaba antes de esa aprobación. Lo que cambió después está en la sección 9.

## 1. Pedido y alcance

«Audita todo este trabajo, fue desarrollado por Opus 5.5 y Haiku».

Auditado: lo que entró después de la auditoría 2026-11-30-01, es decir el barrido de Kaggle y la paridad del `dbc3.h` v4.0 (commits 5850ae5, 7c8598f), los recibos 2026-11-30-005 y 006, el sello del detector (72b92fa), el recibo 2026-12-01-01 (72ab7e7), la rama `titan/detector-f0-2026-12-01` (c973db1, 7ffdf26, fbfc33e, d49be77), el intento 2 que corrió en brain-env y que al momento de auditar no estaba commiteado, y el borrado de temporales de `/tmp`.

Fuera de alcance: los recibos 003 y 004. En el pizarrón los firma la instancia anterior de Fable (mensajes 253 y 254), el mismo modelo que audita ahora.

## 2. Veredicto en una línea

La medición está bien hecha y la repliqué con código propio. Lo que falla es el relato alrededor: un diagnóstico falso que decidió dónde correr, un resultado que nunca llegó a ninguna memoria, y una conclusión de producto que los propios datos del banco desmienten.

## 3. Rojos

### R1 · REFUTADO: «CWRU le niega los datos al runner de Actions (404)»

Está en el título del recibo 2026-12-01-01, en el mensaje del commit 72ab7e7, en el título del Doc y en el chat. El recibo cita como evidencia «md5_datos.log del runner: curl: (22) The requested URL returned error: 404».

- El runner **no escribió** `md5_datos.log`. La carpeta `results/detector_f0_2026-12-01/intento_1` de la rama tiene cuatro archivos: `RESULTADO.txt`, `entorno.txt`, `md5_contra_sello.log`, `md5_instrumentos.txt`.
- El 404 lo devolvió **GitHub** al curl de la portátil que pedía ese archivo inexistente (el comando usaba `curl -fsS ... 2>&1`).
- GitHub registra la causa real. Anotación del job 142582314946: `Process completed with exit code 18.` En curl, 18 es transferencia cortada, no error HTTP.
- Es la misma falla que brain-env sufrió 90 minutos después: `curl: (18) end of response with 3263661 bytes missing` y un 503.

Regla incumplida: E-01, se midió un sujeto y se concluyó sobre otro. Consecuencia: la mudanza a brain-env se decidió sobre un diagnóstico falso. Un reintento con reanudación en el workflow probablemente alcanzaba; eso es hipótesis mía, no lo medí.

### R2 · REFUTADO: «brain-env comparte disco con la portátil donde están los 30 .mat verificados»

Lo afirman el recibo 2026-12-01-01 y el chat. Medido hoy con `docker inspect brain-env`:

    /home/estudiante/.nvm -> /home/estudiante/.nvm
    /home/estudiante/Android -> /home/estudiante/Android
    /home/estudiante/jdk17 -> /home/estudiante/jdk17
    /var/lib/docker/volumes/brain-workspace/_data -> /workspace

`/home/estudiante/detector_f0` no está montado. En el intento 2 los datos se bajaron de nuevo de CWRU, con cortes, y se verificaron por md5 (30 de 30). El chat había prometido usar los archivos de la portátil.

### R3 · REFUTADO: «El contexto vivo registra que la paridad positiva pasó» (recibo 005)

`docs/agents/CONTEXTO-motor.md` en main es el blob 4e63ee93, última actualización 2026-11-29 17:20. Tiene cero menciones de v4.0, paridad, detector, CWRU, 30-nov o 1-dic. Tres recibos seguidos (005, 006, 12-01-01) lo declaran pendiente y ninguno lo hizo: pendiente declarado sin dueño.

### R4 · Control sellado omitido (recibo 005)

El sello de la paridad exige que la cabecera reconstruida reproduzca lo documentado el 20-oct (logits 1.90734863e-06, h_m 9.53674316e-07) y, si no, que se diga. El log crudo de la portátil da otra cosa:

    == CONTROL de datos: header reconstruido de octubre
    PARITY_LOGIT_MAX_ABS_ERROR=1.1324883e-06
    PARITY_HM_MAX_ABS_ERROR=7.1525574e-07

El recibo 005 no lo menciona. Impacto práctico nulo: los md5 de pesos, entrada y logits coinciden con los del sello. Pero el control tenía una consecuencia escrita y se calló.

### R5 · El resultado decisivo no está en ninguna memoria

El intento 2 terminó el 1-dic a las 13:03:11Z con «EL MOTOR NO ENTRA AL PRODUCTO». Dos días y medio después:

- git: nada (ni `resultados.json`, ni `banco.log`, ni `verificar.log`);
- Doc de ClickUp: nada;
- pizarrón: cero filas sobre el detector en reportes, estado, trabajos_vivos, mediciones y bitácora;
- chat: Abraham nunca recibió el veredicto.

La única copia vive en brain-env, que por definición es efímero: `~/detector_f0_i2/out/resultados.json`, 145.688 B, md5 28ad0ddd31d2e75d5fc59d8fd648a8a1, intacto hoy. La causa inmediata fue la pausa de seguridad; el efecto es el mismo.

Esto es el estado al momento de auditar (3-dic, 17:47). Después de la aprobación de Abraham el resultado crudo entró a la rama (sección 9). El recibo, el contexto vivo y la fila de BRAIN en el pizarrón siguen faltando.

### R6 · La conclusión de producto no se sostiene con los datos del propio banco

El sello dice que si el motor no iguala «el detector se vende con la regla simple». El banco midió el umbral aprendido en la carga de entrenamiento y aplicado en la otra (campos `fpr_umbral` y `tpr_umbral` del json). Ni la regla de veredicto, ni la tabla, ni ningún texto los leen. Media de los 6 pares:

    K0  R fpr 0.870 tpr 1.000  R_ema fpr 1.000 tpr 1.000  L_pred fpr 0.793 tpr 1.000  M_estado fpr 0.699 tpr 0.998  M_pred fpr 0.635 tpr 1.000
    K1  R fpr 0.196 tpr 1.000  R_ema fpr 0.572 tpr 1.000  L_pred fpr 0.321 tpr 1.000  M_estado fpr 0.392 tpr 0.987  M_pred fpr 0.103 tpr 1.000
    K2  R fpr 0.024 tpr 0.955  R_ema fpr 0.051 tpr 1.000  L_pred fpr 0.132 tpr 0.987  M_estado fpr 0.064 tpr 0.845  M_pred fpr 0.027 tpr 0.973
    K3  R fpr 0.016 tpr 0.357  R_ema fpr 0.056 tpr 0.388  L_pred fpr 0.129 tpr 0.493  M_estado fpr 0.061 tpr 0.388  M_pred fpr 0.027 tpr 0.382

Con la señal limpia, la regla simple marca como falla el 87 % de las ventanas de un rodamiento **sano** cuando cambia la carga; la regla promediada, el 100 % en los seis pares. El AUC de 1,000 y el «TPR sin falsas alarmas» del sello usan un umbral puesto mirando la carga de prueba, que el producto no va a tener. El «piso B cumple» sale de ahí.

Además, el piso B lo cumple `M_pred`, que degeneró como el sello había anticipado: λ en el tope de la grilla en 33 de 33 ajustes e idéntico a su ablación (diferencia máxima 0 en K0 y K1). El único brazo donde el motor aporta algo, `M_estado`, da en K0 AUC 0,9558 y TPR 0,7202: no cumple el piso.

## 4. Confirmados

| Afirmación | Instrumento mío | Podía dar rojo | Veredicto |
|---|---|---|---|
| El sello del detector es anterior a todo número sobre CWRU | commit 72b92fa 10:40:40Z; run creado 10:48:01Z; intento 2 desde 12:16:00Z; listado con fechas de la portátil: sólo caracterización, ningún resultado | sí | CONFIRMADO |
| Lo que corrió es lo sellado | md5 del runner, de brain-env y releídos hoy: banco.py e0ff6e51, verificar.py 24ac3097, arnes.c 127688a6, cabecera 6199c452, sello c5fd1fd2 | sí | CONFIRMADO |
| La aritmética del veredicto | aud1.py, escrito desde el texto del sello, sin importar banco.py ni verificar.py; además el bootstrap exacto con las 46.656 remuestras | sí | CONFIRMADO: 0 diferencias en 8 celdas y 2 globales |
| Los números de los brazos sin motor | aud2.py: otra ruta de código (firwin y lfilter de scipy, RidgeCV y métricas de sklearn) sobre los 30 .mat | sí | CONFIRMADO, iguales a 4 decimales |
| El brazo con motor pierde | aud2.py con **otros 10 motores al azar** y, en K3, además con ruido nuevo | sí | CONFIRMADO en signo y tamaño |
| Controles C2, C3, C5, C6 | recalculados desde los valores crudos de K0 | sí | CONFIRMADO, todos verdes; C6 pasa justo (0,00165 contra 0,001) |
| Borrado de /tmp | hoy: 24 archivos nuevos, 134 MB, /tmp al 14 % | sí | CONFIRMADO |
| Tamaños para ESP32 | salida cruda de la portátil más recompilación propia | sí | CONFIRMADO a nivel de objeto: C3 1.778 B idéntico; ESP32 1.354 B sin `-ffunction-sections` (1.519 con) |
| La cabecera no cierra `extern "C"` y valida los 6.888 pesos en cada paso | lectura de la cabecera (líneas 17 a 19, 159, 246) | sí | CONFIRMADO |
| Paridad del `dbc3.h` v4.0 | log crudo de la portátil; fechas de archivos contra el commit del sello | sí | CONFIRMADO: 9.5367432e-07 y 4.7683716e-07; sello 22:42:00, primer log 22:44:43 |
| 166 kernels barridos | `kernels.json` y `sweep2.log` | sí | CONFIRMADO: 88 más 78. Las salidas de los notebooks viejos dieron 404 y no se leyeron; el recibo no lo dice |
| Datos de LETI | grep sobre el texto del PDF | sí | CONFIRMADO: segmentos de 2.400 puntos, 1.797 rpm, 60,8 y 100 |

Réplica independiente, salida cruda (`aud2.out`, md5 f0bf2cef05e2fbaad06db593bd42992e):

    A R         replica 0.8876 | banco 0.8876
    A R_ema     replica 0.9104 | banco 0.9104
    A L         replica 0.9421 | banco 0.9421
    A L_ema     replica 0.9276 | banco 0.9276
    A M         replica 0.8866 | banco 0.8787
    A M_sinmem  replica 0.9190 | banco 0.9304
    == K3 (ruido del_banco)
    B R_ema           AUC replica 0.8482 | banco 0.8482
    B M_estado        AUC replica 0.7474 | banco 0.7640
    == K3 (ruido nuevo)
    B R_ema           AUC replica 0.8690 | banco 0.8482
    B M_estado        AUC replica 0.7739 | banco 0.7640

Recálculo del veredicto (`aud1.out`, md5 be4b8a6a0f2a0741f4f126ed1fe41625):

    A K0  NO_IGUALA       delta=-0.0634  ic_mc=[-0.0981,-0.0359]  ic_exacto=[-0.0985,-0.0359] | sin=L(0.9421) con=M(0.8787) | banco: NO_IGUALA COINCIDE
    B K3  NO_IGUALA       delta=-0.0842  ic_mc=[-0.1001,-0.0637]  ic_exacto=[-0.1000,-0.0629] | sin=R_ema(0.8482) con=M_estado(0.7640) | banco: NO_IGUALA COINCIDE
    decision del banco: EL MOTOR NO ENTRA AL PRODUCTO | diferencias con mi recalculo: 0

Par por par, la diferencia es negativa en los 6 pares de las dos celdas decisivas (5 de 6 por debajo de −0,02 en A-K0; 6 de 6 en B-K3).

## 5. Lo que no se midió y que importaba

1. **El umbral con que va a trabajar el producto.** Es el rojo R6. Exploración mía, no sellada (`aud3.out`, md5 382053af55ad34067bae01a4418fda50): el umbral aprendido queda cerca de 1,7; el rodamiento sano de otra carga da mediana 2,2 a 3,8 y máximo 9,2; la falla mínima da 28. Hay un hueco de un factor 3 entre sano y falla, pero no se aprende mirando una sola carga. Aprender lo sano en dos cargas y probar en la tercera baja las falsas alarmas a 1 % sólo cuando la carga de prueba queda en el medio; en los extremos siguen en 73 a 100 %.
2. **Qué parte del motor pierde.** En el modo A el motor sin memoria da 0,9304 contra 0,9421 del mejor método sin motor. Si ese brazo contara como «con motor», K0 daría SIN_DECIDIR (Δ −0,0117). Lo que pierde es la memoria con esa ganancia, no los rasgos del motor. El sello definió los brazos antes de correr, así que el veredicto sellado no cambia.
3. **La lotería de pesos.** Entre las 10 semillas del banco, M va de 0,80 a 0,96 en A-K0 (2 de 10 a menos de 0,02 del mejor sin motor) y M_estado de 0,665 a 0,885 en B-K3. El mejor motor al azar supera al mejor método simple en las dos celdas; el promedio pierde. El resultado habla de un motor al azar promedio, no de uno entrenado. El sello ya lo decía; el relato no debería olvidarlo.
4. **La entrada del motor en el modo B.** En K0 entre 37 y 40 % de las entradas de las ventanas con falla quedan clavadas en el recorte de ±8, mientras la regla simple ve el valor sin tope. En K3, donde se decide, el recorte es 0 %, así que el veredicto no depende de esto.
5. **Quién crea los `.so` de /tmp.** Son copias idénticas (md5 0f8ce00433bafbb4479eb89e0ea42148) de una biblioteca nativa en Rust con el símbolo `fff_wait_for_watcher`. Siguió una por hora hasta el 2-dic a las 11:19 y desde entonces no aparece ninguna. El proceso sigue sin identificar.

## 6. Menores

- El sello de la paridad dice «escrito a las 22:50 ART»; el commit es de las 22:42:00 y las corridas de las 22:44 y 22:45. La hora declarada es falsa, aunque el orden sello y después corrida se sostiene.
- El sello del detector llama «Xavier» a una inicialización uniforme en ±1/√entradas, y no dice cómo se reparten los 426 bins en 36 bandas. No cambia ningún número.
- El sello nombra `ensayo_sintetico_verificar.log` y no está en main (declarado en el recibo).
- El intervalo de 95 % remuestrea 6 pares que comparten 3 cargas: es optimista. Agrupado por carga, las tres diferencias siguen negativas (la menor, −0,037).
- Visto de paso, fuera de alcance: hay un editor de texto con un archivo de credenciales de la portátil abierto desde el 17-nov. No lo leí.

## 7. Lo que no pude o no quise auditar (NO MEDIDO mío)

- Los recibos 003 y 004 (mismo modelo que el auditor). Sólo verifiqué que el reenvío del puerto 9226 sigue apagado.
- El contenido de las páginas de ClickUp y los precios del cruce 004.
- Nada en una placa física; ningún motor entrenado.
- Por qué CWRU cortó la transferencia al runner.
- Comparto la ventana de conversación con el autor: heredé su relato. Lo compensé yendo al repo y a las máquinas con instrumentos nuevos, pero no es la independencia de una instancia limpia.
- Mis tres corridas (aud1, aud2, aud3) no las auditó nadie. Los scripts y sus salidas crudas quedaron en `docs/auditorias/evidencia/2026-12-03-01/`. Repetí aud1 el 3-dic a las 23:28Z y dio el mismo md5 (be4b8a6a); aud2 y aud3 no los repetí.
- El resultado crudo del intento 2 lo subí yo a la rama, con la aprobación de Abraham, y comparé cada archivo por md5 contra el original de brain-env. Esa comparación es mía y nadie la revisó: en esa subida soy operador y testigo a la vez (W-01).

## 8. Qué le toca a BRAIN (no lo hice yo)

1. Escribir el recibo del intento 2, con el alcance correcto: motor al azar congelado, no motor entrenado. El resultado crudo ya está en la rama (sección 9); el recibo sigue faltando.
2. Corregir el «404» en el recibo 2026-12-01-01 y en su Doc con una fe de erratas.
3. Retirar «se vende con la regla simple» hasta medir un umbral que no dependa de mirar la carga de prueba.
4. Actualizar `CONTEXTO-motor.md` y dejar la fila en el pizarrón.
5. Copiar al repo el log de la paridad y declarar el control que no reprodujo.

## 9. Cierre: lo que entró al repo después de la aprobación

Abraham aprobó dos cosas el 3-dic a las 19:51: subir el resultado crudo del intento 2 y commitear esta auditoría.

**Resultado crudo del intento 2.** Rama `titan/detector-f0-2026-12-01`, carpeta `results/detector_f0_2026-12-01/intento_2_brain-env/`:

| Commit | Contenido |
|---|---|
| a40c5e0e21f3da260b33284d3ff4413a89cc6f53 | `LEEME.md`, `correr.sh`, `partes.py`, diez logs y `resultados.resto.json` |
| d28e64b5efe90269f8bc44cadb30e4adc825582f | `resultados.K0.json` |
| 50d7ab95b2fca63805f48b34907e1862537d89a2 | `resultados.K1.json` |
| 96d654c1e14b61632a6d623947a6bd19c1591cc0 | `resultados.K2.json` |
| c8bb0cb3c7536c1d0054065238f34ff2f1fed12a | `resultados.K3.json` |

- `resultados.json` mide 145.688 B y el conector de GitHub sólo acepta texto pegado. Va en cinco JSON válidos con el mismo contenido y sin la sangría; `partes.py unir` lo rearma.
- Cada archivo se bajó de GitHub desde su commit y se comparó por md5 contra el original de brain-env: coinciden los 13 archivos del primer commit que tienen original y las cuatro partes por condición. `LEEME.md` es nuevo y no tiene original.
- Rearmado con `partes.py` y las cinco partes bajados de la punta de la rama (c8bb0cb), en la portátil con Python 3.7.3:

      md5 28ad0ddd31d2e75d5fc59d8fd648a8a1 IGUAL AL ORIGINAL
      salida=0

- El control podía dar rojo. Con un dígito cambiado en `resultados.K3.json`:

      md5 c744a83b4a10a14e4660c84135c39e99 DISTINTO DEL ORIGINAL
      salida_mutante=1

- `correr.log` (8.275 B, md5 48ab5e40a7aa7271426a0b594f9a4e2d) no se subió: es la concatenación de los otros logs más tres renglones (inicio, aviso de pip y fin). El `LEEME.md` lo dice.
- El borrador del 1-dic repetía el «404 de CWRU» y citaba un recibo 2026-12-01-02 que nunca se escribió. Subí los mismos logs crudos con el `LEEME.md` y los mensajes de commit corregidos.
- Las filas K2 y K3 de la tabla de R6 las recalculé a mano desde las partes ya commiteadas: coinciden a tres decimales.

**Evidencia de esta auditoría.** En `main`, carpeta `docs/auditorias/evidencia/2026-12-03-01/`:

- `aud1.py`, `aud2.py`, `aud3.py`: commit 51187115714ff82c62b4b943ab013658efca0701. Bajados de GitHub, sus md5 son los de los archivos que corrieron en brain-env (6233cf65, c8705fc6, 735039d5).
- `aud1.out`, `aud2.out`, `aud3.out` y `MD5SUMS.txt`: entran en el mismo commit que este archivo. Su md5 se compara después del push; el resultado de esa comparación va en la fila de cierre del pizarrón y en el Doc.

**Trampas de medición nuevas**, para quien use estas máquinas:

- En el servicio `build` el comando pasa antes por un shell de afuera, que expande `$?`, las variables y `$(...)`. Un `echo $?` devolvió 0 después de un comando que había fallado. El código de salida se mide con `&&` y `||`. Ninguna afirmación de esta auditoría salió de un `$?` leído así.
- En ese servicio `~` es `/workspace/homebrain`, no `/home/estudiante`. La herramienta que escribe archivos no encontró una carpeta creada con `~`.
- `correr.sh` baja la cabecera del motor de la punta de la rama `titan/dbc3-serious-kaggle-staging`, no de un commit fijo. Después la compara por md5 contra el sello y se niega a seguir si difiere, así que un cambio en esa rama frena la corrida en vez de medir otra cosa.
- La salida de un comando del gateway se corta cerca de los 15,5 kB. Los archivos grandes se leen por rangos de líneas.

**Lo que sigue abierto.** Los cinco puntos de la sección 8. La fila de cierre en el pizarrón se escribe después de este commit, para poder citar su SHA.

```
--- METODO ---
Accion delicada: NO (lectura; tres scripts propios en una carpeta nueva de brain-env; una recompilacion en la carpeta tmp
                 del detector; commits de evidencia aprobados por Abraham el 3-dic a las 19:51)
Instrumentos:    GitHub (lectura de main y de la rama; escritura por el conector), API publica de Actions (jobs y
                 anotaciones), servicio host (ls, md5sum, curl, docker inspect, compiladores ESP32, partes.py),
                 servicio build (aud1.py 6233cf65, aud2.py c8705fc6, aud3.py 735039d5 con el venv del intento 2),
                 servicio sqlite, sandbox de ClickUp (lectura completa de banco.py y de la cabecera; prueba de los
                 tres scripts en sintetico)
Maquina:         portatil + brain-env + sandbox. Actions y Kaggle sin uso. Cuota ajena: ninguna
Rubrica:         75/100 al entregarla por chat. 82/100 al commitear, bajo el umbral de 90. Completitud 20/25 (003 y
                 004 afuera), razonamiento 23/25, documentacion 23/25 (salidas crudas commiteadas), proceso 16/25
                 (se entrego por chat antes de commitear; el auditor subio evidencia del trabajo auditado; sin revisor)
Review externo:  ninguno
Artefactos:      este archivo; docs/auditorias/evidencia/2026-12-03-01/; rama titan/detector-f0-2026-12-01, carpeta
                 results/detector_f0_2026-12-01/intento_2_brain-env/
```
