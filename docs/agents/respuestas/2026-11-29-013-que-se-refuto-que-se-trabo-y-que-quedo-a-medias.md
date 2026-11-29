# 2026-11-29-013 · Qué se refutó, qué se trabó y qué quedó a medias en la mosca y en DualBrain: lo que mide cada refutación, lo que faltó en lo no decidido, y el contexto vivo está atrasado

## 1. Pedido

«Revisá todo lo que encontraste: qué pasó, por qué no continuó, qué faltó, qué trabó o por qué fue refutado; buscá todas las hipótesis y trabajos truncados o ideas a media.»

## 2. Herramientas y máquina

Tres agentes lectores (explore) leyeron en GitHub y ClickUp: `CONTEXTO-drosophila-fep.md`, `CONTEXTO-motor.md`, `CONTEXTO-005-EN-CURSO.md`, `ARRANQUE-NUEVO-CHAT.md`, 22 respuestas de octubre y noviembre del conectoma, y en `dualbrain` `ANALISIS.md`, cuatro archivos de estado, 13 respuestas y seis Docs de ClickUp. Listaron PRs e issues abiertos. Nada se escribió salvo este archivo. **Yo no releí los archivos fuente uno por uno**: lo que sigue es lo que los lectores informaron, con la cifra que citaron. No conté cuántas hipótesis hay en cada categoría.

## 3. Refutado, y por qué

- **Jerarquía de dos saltos del Paper 1**: el nulo anatómico absorbió el 100 % del efecto, dio vuelta el signo de 3 de 4 clases y el spread pasó de 323× a 2,4×. Sobrevive la lectura controlada por co-localización.
- **H_RIVAL** (la mosca supera a lectores clásicos): mosca 0,9413 a 0,9467, ridge 0,9894 a 0,9988, MLP 0,9879 a 0,9957; pierde 4,79 a 5,03 puntos. Salvedad: la comparación era asimétrica (el ridge usó 22.560 entradas y 2.400 ensayos etiquetados; la mosca, seis umbrales).
- **H_ESCALA** (el cerebro entero mejora a R2): +0,01, IC90 [−0,01; +0,04], 99,913 % de predicciones iguales; las 105.150 neuronas extra no cambiaron nada.
- **H_CONSENSO del núcleo**: 0,8894 contra 0,9353 de R2; pierde 4,59 puntos en las 600 corridas.
- **H_TOPO_FIEL**: pierde 5,41 puntos; ante looming frontal pierde 85 a 88.
- **H_FRENO**: los siete mecanismos previstos descartados; a dos saltos las vías contralaterales aportan 0,4 a 0,9 % y el detector bilateral menos de 0,1 %.
- **Mosca entera**: H_ENTERA_MN9 sin umbral (15/40 y 3/40 barajados igualan o superan al real); H_UMB_GANA (−0,034); H_ENTERA_LIQ degenerada (tasa y líquida terminan en el mismo punto fijo, max|dr| = 4,55e−07).
- **Memoria dura con DBC3**: con 120 pasos ni DBC3 ni LSTM aprenden; la máquina de estados de dos líneas les gana (0,7663 contra 0,68). No distingue incapacidad de falta de entrenamiento (400 iteraciones).
- **Entrada por tipos, líneas etiquetadas, gate de dbc3-live**: no pagan en la tarea de la mosca; las etiquetadas dependían de un supuesto de entrada a LPLC2.
- **Del motor**: más memoria no mejora MultiCue (con h_m=5 pierde 0,42×, 0,25× y 0,59× contra GRU, LSTM y MinGRU); el gate vectorial no es mejor en general (gana 2/4); zero-init (8 pruebas, ninguna significativa); `LiquidRealCell` es `LiquidCell` más un bias de 8 parámetros; bias de flujo desaparece a n=20 (p=0,797); el escape no detecta aproximación (selectividad 1,04×, 13.026 aristas y cero inhibitorias); «la vía reactiva no necesita entrenarse» dio 2,19× a 14,26× peor, pero congeló pesos aleatorios, no cableados: midió el nulo.
- **HLC-4 v2.1**: con cero cómputo y una plantilla compartida dio SOSTENIDA 20/20; no distingue plantilla de cómputo y medía donde la suma no se calcula. **HLC-2 original con BitNet**: la suma exacta cae a 2,54 %.
- **Predictor de 17 relevos (7/7)**: abandonado como predictor primario; ajuste retrospectivo, permutación compartida p≈ 0,14 y una línea base llega a 6/7.
- **Paper 3**: la pregunta general la respondieron BANC, Braun y Stürner; lo propio es el nulo regional.

## 4. Sin decidir, y qué faltó

- **H_SUPERA_R2**: +0,85, IC90 [+0,08; +1,51]; no alcanza el margen de 1 punto. **H_SUPERA_CE**: +0,86. **H_TAU_JUSTO**: +1,19, piso del IC bajo el margen.
- **Mosca entera**: H_UMB_MN9 y H_ENTERA_MN9_G1 quedan por un solo nulo (k32); el LIF de Shiu no llega a MN9 en ninguno de los 40 barajados, así que el atajo era de la neurona de tasa. H_ENTERA_LAT +0,008.
- **H_MECANISMO**: mixta; silenciar X sube D 40 a 237 %, pero S→X directo carga sólo 23 a 49 %. La causalidad DNp04→PVLP010 está sostenida **sólo en el modelo** (40,56 % y 74,56 % del freno).
- **A1**: freno activo en 17 de 22; P_T1_B no informativo (R02, R09, R12, R13 y H1b no reclutan freno); P_T2_B sin decidir.
- **G1-A**: sostenida anatómicamente (OR 2,32 y 2,99; Holm 0,001), pero es homofilia de cableado, no veto.
- **Tabla 7**: reconstruida 8/8, pero el nulo por circuito dio FAIL por su propio control negativo; **F05** (Z_CP +14,8σ): la Tabla 8 no se reproduce; **F06**: con 5 nulos la p no baja de 1/6.
- **Ventaja de tau compleja**: p=0,60; con 9 nulos el piso es 0,20.
- **Paridad DBC3 Python/C**: error máximo de logit 1,1324883e−06 contra el export real, pero contra un espejo, no contra el `dbc3_motor.h` canónico; el 1,90734863e−06 original no se reprodujo.

## 5. Escrito y nunca corrido, o corrido sin conclusión

- **H_COMPARADOR** (falsador de Topo v0.2, en BANC), **H_PARES** de robustez y de reservorio (propuestos, sin sellar), **H_DEBILES** (inválida: Actions perdió 2 de 60 celdas, `t3c3` y `t8c0`), **brazo S** (grafo barajado, ~90 min de CPU) y **brazo D** (~25 min): sin ellos el brazo W no separa conectoma de cualquier grafo disperso.
- **Regla de tres factores** (issue #5): descrita, no implementada. **Once tau regionales**: hardcodeadas, sin medición. **Biblioteca de circuitos**: 1 entrada de las 3 exigidas.
- **Línea embebida**: compila (.text = 1.336 B a -Os) pero sin linkeo, ejecución ni RAM en el hardware; las cuatro tareas son sintéticas.
- **H4 fuerte**: 16/16 ROI sin mapear; balanced accuracy 0,5019, p=0,623.
- **DualBrain**: HLC-1, HLC-3 (el lector de estados ocultos, la pieza crítica) y HLC-5 no medidas; **HLC-4 v3** sin arnés ni prerregistro; **PR-SONDA-1**: analizador 28/28 y 4 mutantes, pero nada corrió sobre el Coder (el primer humo dio NO MEDIDO por suponer un archivo sin cabecera de 36 bytes); **lectura pura de ruta** sin lanzar; **acervo**: inventario de 40 JSONL, ninguna descarga.
- **Fase 0 mini contra gigante**: el gigante corrió (66,7 tok/s), el chico produjo 0 filas y murió a los 3.603 s; completa exigiría 22,6 h (k=4) o 90 h (k=16). **E0b**: `No space left on device` con un archivo de 23 GB, y el arnés dio PASS al Qwen viejo; DeepSeek archivado por `libcudart.so.13`. **E1-paso-1**: la traza guarda el prompt pero la repetibilidad falló (Jaccard 0,9516).
- **Swarm DBC3**: contrato 7/7 PASS y 73 conexiones, pero con pesos placeholder (probabilidad 0,083, `tok=0`): capacidad no medida.

## 6. Qué los trabó, por tipo

- **Infraestructura**: procesos muertos (`exit 143`), artefactos no subidos, disco lleno, bibliotecas CUDA, cuota de Kaggle.
- **Instrumento que no podía dar rojo**: Tabla 7, `test_swarm.c` (overflow `int32` en `adc_to_q15` y `q15_to_pwm`), H_DEBILES, el arnés de E0b.
- **Diseño asimétrico o sin control**: H_RIVAL, H_TAU_JUSTO, W sin S ni D.
- **Sin datos biológicos**: casi todo lo funcional es simulación.
- **Decisión tuya**: sellos, merges, reencuadres y publicaciones.

## 7. Abiertos en GitHub

- **Conectoma**: PR #28 (auditoría de Tao), #26 (Tabla 7), #25 (DBC3 latencia, borrador), #12, #3, #2, #1; issues #15, #14, #13, #5 (tres factores), #4 (PLOS «Cascades and convergence» sin leer completo).
- **dualbrain**: PR #1 reconstruye el backend C99 DBC3 y es lo que falta para que `dbc3_motor.h` esté en main; issues #2 (paridad y pesos placeholder), #3, #7 (Fase 0), #8 (HE-6/HE-7), #21. Los otros 14 PR abiertos son de otras líneas (Chaco, Salta, OpenClaw).

## 8. Hallazgo sobre el propio contexto vivo

`CONTEXTO-drosophila-fep.md` está **atrasado**: dice que 009-A1 está sellada sin correr y que G1 no tiene diseño, pero las respuestas 2026-11-03-006 a -012 y 2026-11-07-001/-002 muestran A1 corrida (8.540 de 8.540) y abierta, y G1-A corrida en las dos moscas. El contexto debe sobrescribirse.

## 9. NO MEDIDO

- Que cada cifra coincida con el archivo fuente: vienen de tres lectores, no de mi lectura.
- Las respuestas de ramas (78) y las de agosto no incluidas.
- Estado actual de Kaggle y de Actions.
- Una fila de un lector cita un archivo con nombre distinto al real; no cambia ninguna cifra.
