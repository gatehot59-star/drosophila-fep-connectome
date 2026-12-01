# 2026-11-30-006 · Detector en ESP32: el motor cabe y compila para cuatro chips, pero congelado no olvida y en sintético la regla simple lo dobla; la prueba con rodamientos quedó escrita y SIN SELLAR

Doc espejo en ClickUp: https://app.clickup.com/90171457413/docs/2kza6fw5-29637/2kza6fw5-36477

## 1. Pedido

Abraham pidió desarrollar los dos productos del cruce 004: (H1) detector de fallas que aprende en el chip, en ESP32, con su motor en C, el caso de uso de San Petersburgo, el aprendizaje sin gradiente de Nizhni Nóvgorod y la aritmética entera de Kiev; (H2) auditoría independiente de IA bioinspirada o de borde como servicio, respaldo de icca-engine.com.

## 2. Herramientas y máquina

- Portátil Huayra por el servicio host del gateway: curl al sitio oficial de CWRU (sólo lectura), Python 3.7.3 con numpy 1.16.2 y scipy 1.1.0, compiladores del núcleo ESP32 3.3.5 de Arduino (xtensa-esp-elf-gcc y riscv32-esp-elf-gcc 14.2.0). Escribió sólo en /home/estudiante/detector_f0. TMPDIR en disco porque /tmp sigue lleno.
- Sandbox de ClickUp (Python 3.12.16, numpy 2.4.6, scipy 1.18.0, scikit-learn 1.9.0, gcc 14.2.0): banco, arnés en C, autoprueba y exploración con datos sintéticos.
- GitHub (lectura de la cabecera pública y del molde de workflow; este push). Actions y Kaggle NO se usaron: no se gastó cuota ni runtime ajeno.
- brain-env sigue inaccesible (sin espacio en /tmp). No se enchufó ni se tocó ninguna placa.

## 3. Qué se midió

| Qué | Instrumento | Número | Estado |
|---|---|---|---|
| El paso del motor compila para ESP32, S3, S2 y C3 | xtensa-esp-elf-gcc / riscv32-esp-elf-gcc 14.2.0, -Wall -Wextra | 8 de 8 compilaciones con exit 0 y 0 avisos | PASS |
| Tamaño del código del paso | size sobre el objeto | 1.519 a 1.778 B con -Os; 2.356 a 3.141 B con -O2 | medido |
| Pila del paso | -fstack-usage | 1.344 a 1.392 B | medido |
| Pesos | aritmética | 6.888 × 4 = 27.552 B | medido |
| Quién usa unidad de flotante | objdump | ESP32 y S3: 77 / 145 instrucciones; S2 y C3: 0, con 30 a 134 referencias a rutinas de flotante por software | medido |
| La cabecera pública en C++ | g++ -std=c++17 | exit 1: abre extern "C" y no lo cierra | FAIL |
| Motor en C contra una segunda implementación en numpy | sonda de 279 pasos | diferencia máxima 7,15e-07 en logits y 4,84e-08 en estado | PASS |
| Memoria del motor congelado, ganancia de fábrica | dos arranques distintos, 120 pasos | retención 0,995 por paso; a 58 pasos siguen separados 0,918 | FAIL como reservorio |
| Memoria con ganancia 0,06 | ídem, 10 semillas | retención 0,8835 (referencia del promedio exponencial: 0,881) | medido |
| Sintético ruidoso, diagnóstico de 10 clases | banco, 3 semillas | regla promediada 0,617; motor 0,307; motor sin memoria 0,201; motor con ganancia de fábrica 0,107 (azar 0,10) | medido, sólo sintético |
| Autoprueba del banco | banco.py --prueba | 45 de 45 PASS, con seis mutantes en rojo | PASS |
| Identidad de los datos | md5 de 30 registros oficiales | lista en evidencia/2026-11-30-006/MD5-CWRU.txt | medido |
| Normales a 48 kHz | línea de giro por FFT | 30,03 / 29,48 / 29,11 / 28,75 Hz contra 29,93 / 29,53 / 29,17 / 28,75 nominal | PASS |
| Prueba con rodamientos reales (motor contra regla, lineal y red mínima) | no corrió | sin número | NO MEDIDO |

Veredicto derivado (conclusión, no medición): el motor cabe en el chip; usado congelado y tal como viene no sirve de reservorio; corregida la ganancia, en sintético la regla simple promediada lo dobla. Si la prueba real confirma eso, el motor no es el diferencial del producto y el detector se arma con FFT, perfil sano aprendido en el chip y regla promediada, con el banco como garantía.

### Desarrollo de H1

Cadena: sensor → 1.024 muestras (85 ms a 12 kHz) → Hann y FFT → 36 bandas de energía en log10 entre 11,7 Hz y 4.992 Hz → comparación con el perfil sano → umbral → alarma.

Qué pone cada uno: el motor en C y el banco son de Abraham; de LETI (DOI 10.3390/bdcc7020110) salen la tarea y el dato público (CWRU a 48 kHz, 10 clases, 50 y 50 segmentos de 2.400 puntos del mismo registro; ESN 51 a 60,8 %, espigas 100 %); de Nizhni Nóvgorod sale entrenar sólo la lectura (los 6.888 pesos quedan fijos; ridge en forma cerrada, en el chip serían mínimos cuadrados recursivos); de Kiev sale la aritmética entera, que según lo medido hace falta en S2 y C3 y no en ESP32 ni S3.

Prueba diseñada, SIN SELLAR: 30 registros de CWRU (48 kHz lado motor, 1 a 3 HP, 10 clases), todos por el mismo diezmado a 12 kHz, 93 ventanas por registro, 6 pares entrenar en una carga y probar en otra. Modo A: diagnóstico de 10 clases. Modo B, el del producto: aprender sólo lo sano y detectar fallas. Brazos sin motor: regla de centroide, lineal y red mínima (146 ocultas, 6.872 parámetros), cada uno con y sin promedio exponencial. Brazos con motor: pesos al azar congelados (10 semillas, ganancia 0,06, b_tau −2), lectura por ridge cargada en W_head de la cabecera pública sin modificar. Cuatro niveles de ruido blanco de nivel absoluto (0, 1, 4 y 16 veces el valor eficaz del registro normal). Veredicto: diferencia entre el mejor brazo con motor y el mejor sin motor, margen 0,02, intervalo de 95 % por remuestreo de los pares con la elección adentro; decide la primera condición que no está en techo. Regla de producto: si el motor no iguala, no entra.

Hitos: (1) sellar y correr en Actions; (2) prototipo en placa con tiempo y memoria medidos; (3) banco físico con el ventilador del Arduino Mega, sano contra desbalance provocado; (4) demo pública.

### Desarrollo de H2

Oferta en tres paquetes: lectura pura (afirmaciones contra código y datos), banco (réplica con criterio sellado, controles y mutantes) y borde (si cabe y corre en el chip). Entregable: informe de seis campos más repositorio reproducible.

Muestra número uno, de hoy, sobre el propio motor: (a) la cabecera no compila en C++, así que no entra en un sketch de Arduino tal como está; (b) como reservorio no olvida; (c) dbc3_step valida los 6.888 pesos en cada paso; (d) en el control sintético la regla simple lo dobla.

Muestra número dos, propuesta: auditar el 100 % de LETI probando entre cargas. Pista sin confirmar: dicen 50 y 50 segmentos por clase a 1.797 rpm, y el registro oficial de IR 0,014 en esa carga (174.mat) trae 63.788 muestras, que con segmentos de 2.400 puntos da 26.

## 4. Evidencia cruda

Compilación para ESP32, portátil, 2026-11-30 cerca de las 23:45 (America/Buenos_Aires). Se omiten acá las líneas .su de las funciones auxiliares; la salida completa está en /home/estudiante/detector_f0/esp32/medir_esp32.out.

```
6199c45246ad48e2ff4261654f705069  dbc3_motor_reconstructed.h
ea12871312913c2e60f8178b026e974b  paso.c
xtensa-esp-elf-gcc (crosstool-NG esp-14.2.0_20251107) 14.2.0
riscv32-esp-elf-gcc (crosstool-NG esp-14.2.0_20251107) 14.2.0
esp32 -Os exit=0 | size:    1519       0       0    1519     5ef paso_esp32-Os.o | dbc3_step 1344 static | instr_fpu=77 reloc_softfloat=8 | llamadas:  4 expf; 4 memset; 2 sqrtf; 4 tanhf; | avisos=0
esp32 -O2 exit=0 | size:    2356       0       0    2356     934 paso_esp32-O2.o | dbc3_step 1376 static | instr_fpu=145 reloc_softfloat=16 | llamadas:  12 expf; 2 sqrtf; 6 tanhf; | avisos=0
esp32s3 -Os exit=0 | size:    1519       0       0    1519     5ef paso_esp32s3-Os.o | dbc3_step 1344 static | instr_fpu=77 reloc_softfloat=8 | avisos=0
esp32s3 -O2 exit=0 | size:    2356       0       0    2356     934 paso_esp32s3-O2.o | dbc3_step 1376 static | instr_fpu=145 reloc_softfloat=16 | avisos=0
esp32s2 -Os exit=0 | size:    1725       0       0    1725     6bd paso_esp32s2-Os.o | dbc3_step 1344 static | instr_fpu=0 reloc_softfloat=60 | avisos=0
esp32s2 -O2 exit=0 | size:    3141       0       0    3141     c45 paso_esp32s2-O2.o | dbc3_step 1392 static | instr_fpu=0 reloc_softfloat=134 | avisos=0
esp32c3 -Os exit=0 | size:    1778       0       0    1778     6f2 paso_esp32c3-Os.o | dbc3_step 1376 static | instr_fpu=0 reloc_softfloat=30 | avisos=0
esp32c3 -O2 exit=0 | size:    2404       0       0    2404     964 paso_esp32c3-O2.o | dbc3_step 1392 static | instr_fpu=0 reloc_softfloat=67 | avisos=0
FIN_ESP32
```

Cabecera en C++, sandbox (la misma cabecera, md5 6199c452..., blob 47812b44...):

```
cxx_probe.cpp:2:49: error: expected '}' at end of input
dbc3_motor_reconstructed.h:18:12: note: to match this '{'
   18 | extern "C" {
exit_gxx=1
```

Memoria del motor congelado, sandbox (arnés en C sobre la cabecera sin modificar):

```
b_tau=-2.0 gamma=1.000 retencion por paso: media 0.995 (min 0.988 max 1.002) | distancia relativa tras 0, 8 y 58 pasos: 1.255 1.169 0.9182
b_tau=-2.0 gamma=0.100 retencion por paso: media 0.929 (min 0.891 max 0.952) | distancia relativa tras 0, 8 y 58 pasos: 0.913 0.473 0.0301
gamma=0.060 retencion media 0.8835 (min 0.820 max 0.911) dist 8 pasos 0.328, 58 pasos 0.00215
EMA de referencia: retencion 0.881
```

Sintético ruidoso, 3 semillas, sin red (A = exactitud de 10 clases, B = AUC):

```
g=0.06 bt=-2 | A: R=0.242 R_ema=0.617 L=0.236 L_ema=0.623 M=0.307 M_sinmem=0.201 M_baraj=0.308 | B: R=0.537 R_ema=0.752 L_pred=0.527 M_estado=0.596 M_pred=0.534 M_estado_sinmem=0.516 M_pred_sinmem=0.534
g=0.12 bt=-2 | A: R=0.242 R_ema=0.617 L=0.236 L_ema=0.623 M=0.275 M_sinmem=0.205 M_baraj=0.293 | B: R=0.537 R_ema=0.752 L_pred=0.527 M_estado=0.695 M_pred=0.534 M_estado_sinmem=0.516 M_pred_sinmem=0.534
g=1.00 bt=-2 | A: R=0.242 R_ema=0.617 L=0.236 L_ema=0.623 M=0.107 M_sinmem=0.185 M_baraj=0.132 | B: R=0.537 R_ema=0.752 L_pred=0.527 M_estado=0.602 M_pred=0.531 M_estado_sinmem=0.517 M_pred_sinmem=0.534
```

Autoprueba del banco, sandbox, 50,7 s (líneas principales; las 45 dieron PASS):

```
PASS sonda: C igual a numpy {"c_vs_numpy_logits": 7.152557373046875e-07, "c_vs_numpy_estado": 4.842877388000488e-08, "cabeza_recuperada_vs_logits": 5.468310591005832e-07, "cabeza_recuperada_vs_numpy": 2.682209014892578e-07, "pasos": 279}
PASS mutante pesos cruzados: la sonda da rojo 0.3259
PASS mutante seleccion corrida: la sonda da rojo 1.6145
PASS facil A: la regla y el lineal resuelven entre cargas R=1.000 L=1.000
PASS facil A: el motor resuelve M=1.000
PASS facil: control C5_detector_dentro_del_motor en verde {"dif_relativa_max": 3.3687517681536933e-07, "desacuerdo_max": 0.0, "umbral": 0.001, "verde": true}
PASS nulo A: nadie inventa senal min=0.092 max=0.110
PASS nulo B: nadie inventa senal min=0.489 max=0.514
PASS nulo: el control de resolubilidad da rojo
PASS ruidoso A: promediar ayuda a la regla R=0.242 R_ema=0.617
PASS ruidoso A: la memoria del motor ayuda M=0.318 M_sinmem=0.200 M_baraj=0.323
PASS mutante sin barajar: C3 da rojo 1.000
PASS mutante lectura cruzada: C5 da rojo {"dif_relativa_max": 1.1824631617589172, "desacuerdo_max": 0.2, "umbral": 0.001, "verde": false}
PASS mutante archivo alterado: md5 da rojo
PRUEBA: 45/45 PASS
```

Datos de CWRU, portátil (archivo, md5, bytes, muestras del canal DE propio); las 30 líneas completas están en MD5-CWRU.txt y en /home/estudiante/detector_f0/caracterizar76.out:

```
98 3983dcddead0d4b910ee1e8d3da164b9 7742720 483903
175 b230bae4eaaddebc1d90dfaca334b71c 17849704 381890
217 5ff8eff57cf75b7245e010012d66d3b9 15689680 489125
MIN 381890 NV 93
174 e61c1d83e8242bc8c1bfa8778f383cdc 1020944 DE: {'X173_DE_time': 63788} RPM: {'X173RPM': 1796.0} clave_propia: False
175 ... DE: {'X175_DE_time': 381890, 'X217_DE_time': 489125}
99 ... DE: {'X098_DE_time': 483903, 'X099_DE_time': 485063}
```

Línea de giro de los normales leídos como 48 kHz (frecuencia hallada, cociente pico sobre fondo):

```
97  h1 [30.029, 9.8]   98  h1 [29.48, 7.6]   99  h1 [29.114, 9.0]   100  h1 [28.748, 8.4]
```

Versiones verificadas en PyPI el 2026-11-30 23:52 (https://pypi.org/pypi/<paquete>/<versión>/json): numpy 2.4.6, scipy 1.18.0 y scikit-learn 1.9.0, las tres con rueda cp312 manylinux x86_64.

## 5. Archivos generados

- En este commit: este archivo y docs/agents/respuestas/evidencia/2026-11-30-006/MD5-CWRU.txt.
- En la portátil, /home/estudiante/detector_f0: datos/ (los registros de CWRU, sin commitear por tamaño), caracterizacion.json, caracterizar76.out, fs_check.out, las tres páginas oficiales en HTML (48k: md5 8a2818bdd49bbf28eb141cf9d9dbe03a) y esp32/ con medir_esp32.sh, paso.c y medir_esp32.out.
- En el sandbox, /home/user/work/det, SIN COMMITEAR: banco.py (unas 1.100 líneas), verificar.py, arnes.c, la copia de la cabecera y los scripts de exploración. Su md5 no quedó registrado.

## 6. NO MEDIDO

- La prueba con rodamientos reales: no se selló ni corrió. Ningún número de este archivo habla de datos reales salvo su identidad y formato.
- El ensayo general del banco completo (4 condiciones, 10 semillas, con la red): no terminó antes del corte; el tiempo total queda sin medir.
- Tiempo por paso y memoria en una placa; consumo; enlace completo con libm.
- Frecuencia de muestreo de los registros de falla de 48 kHz: tomada de la tabla oficial, no comprobada por la línea de giro.
- Paridad con enteros (Kiev) y el paper de Vidybida, que sigue sin bajar.
- Ancho de banda que necesita el sensor: el banco lo mide, no corrió.
- Precios, competencia y licencia de NanoEdge: siguen sin verificar.
- No se actualizó docs/agents/CONTEXTO-motor.md ni se registró el evento en Nexus.

## Errores propios de este turno

- Dos veces maté mi propio comando con pkill -f porque el patrón también aparecía en la línea del shell. La segunda me costó el empaquetado del banco. Regla: no usar pkill -f con un texto que figure en el mismo comando.
- Diseñé primero sobre los registros de 12 kHz y recién después vi que los normales vienen de otra cadena (48 kHz): cambié a los de 48 kHz para todas las clases antes de sellar.
- Me quedé sin pasos antes de sellar, commitear el banco y actualizar el contexto vivo.

## Lo que sigue

1. Subir el banco a una rama titan/ y registrar su md5.
2. Sellar el criterio en main y correr en Actions; verificar con verificar.py.
3. Actualizar CONTEXTO-motor.md y Nexus.
4. Proponer en rama el cierre de extern "C" de la cabecera.

Decisiones de Abraham: si tiene un ESP32 y un sensor a mano; si se sella la prueba como está; si se borran los 689 temporales de /tmp de la portátil.

```
--- METODO PROMETEO ---
Accion delicada: NO
Modo aplicado:   FULL
Rubrica:         36/45 -> 80/100 (bajo el umbral: entrega con deuda declarada)
N/A declarados:  55 (Ejecutabilidad, Seguridad, Testing, DevOps)
Review externo:  ninguno (declarado)
Instrumento:     compiladores ESP32 14.2.0 en la portatil; gcc, g++ y Python en el sandbox; salidas crudas arriba
Maquina:         portatil Huayra + sandbox de ClickUp
Artefactos:      este archivo + https://app.clickup.com/90171457413/docs/2kza6fw5-29637/2kza6fw5-36477
```
