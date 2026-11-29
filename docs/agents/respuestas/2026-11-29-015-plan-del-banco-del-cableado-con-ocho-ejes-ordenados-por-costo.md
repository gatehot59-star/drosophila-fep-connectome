# 2026-11-29-015 · Plan del banco del cableado: una fase 0 que cierra lo pendiente y ocho ejes de la literatura, ordenados por costo, cada uno con su falsador y su control que tiene que dar rojo

## 1. Pedido

«Armá el plan del banco con esos ejes»: los de la 014 (instrumento independiente, tarea temporal, τ como estado, circuito mínimo, poda, acople intermodal, regla generadora, hardware), ordenados por costo.

## 2. Herramientas y máquina

Lectura de tus contextos vivos (vía el inventario de la 013), de la 014 y de los informes 001 a 003. Sandbox. **No corrió nada.** Este plan es una propuesta; no está sellado ni es un prerregistro.

## 3. Qué es el banco, para que el plan tenga ancla

Según tus archivos, el banco compara el cableado **real** contra (a) sus barajados SL (destinos permutados) y T (tipos), (b) el plano idealizado con los mismos sensores (la regla), y (c) lectores entrenados como rivales. Lo que **ya está sostenido**: H_CABLEADO_R2 (real 0,9465 contra SL media 0,666 y T media 0,760, Holm 0,039), H_CABLEADO_CE, H_CABLEADO_NUCLEO, H_TAU_LIBRE (p 1/41), H_REUSO_ESTRICTO en FlyWire y BANC (Holm 0,0199). Lo que **no**: ganarle a la regla con margen (H_SUPERA_R2 +0,85, H_TAU_JUSTO +1,19) ni al ridge (H_RIVAL −4,79 a −5,03). Por eso el banco se vende como **instrumento que dice cuándo y para qué importa el cableado**, no como «mejor modelo».

## 4. Reglas del banco para todos los ejes

1. **Prerregistro sellado antes de correr**, con el criterio de veredicto escrito.
2. **Cada eje trae un control que tiene que dar rojo** (un mutante o un nulo conocido). Si no puede dar rojo, no entra: es la lección de la Tabla 7, de test_swarm.c y de H_DEBILES.
3. **Mismo presupuesto para la regla y para el cableado** (lección de H_TAU_JUSTO: diez sorteos para uno y ninguno para la otra).
4. **Tres estados**: PASS, FAIL y NO MEDIDO. Corrección de Holm entre ejes.
5. **Correr en Actions (VM limpia)** lo que no necesite estado persistente; el brain-env se queda con la iteración.
6. Todo resultado es **contra el modelo LIF de Shiu y SparseLTC, no contra la mosca viva**, y se escribe así.

## 5. Fase 0: cerrar lo que el banco ya debe (horas, no días)

| Paso | Qué | Costo según tus archivos | Por qué va primero |
|---|---|---|---|
| 0a | Brazo S (grafo barajado) sobre SparseLTC | ~90 min CPU, cuatro brazos, diez semillas | Sin S, W es una demo: no separa conectoma de cualquier grafo disperso |
| 0b | Brazo D (DualNoGate) en la misma corrida | ~25 min | Sin D no se puede citar el hallazgo entre corridas |
| 0c | Relanzar las dos celdas perdidas de H_DEBILES (t3c3, t8c0) | dos celdas | Corrida inválida hoy |
| 0d | Al menos 40 nulos para la ventaja de τ compleja | sólo se dice que hacen falta 40 para un piso de p de 0,0488 | Con 9 nulos el piso es 0,20: no puede decidir |
| 0e | Nulo combinado grado+neuropilo | no estimado | Cierra el PR #2 y es base de todo lo demás |
| 0f | Resolver F05 (Tabla 8) del Paper 1 | no estimado | Decide si el título mantiene «amplificación» |

## 6. Los ocho ejes, de menor a mayor costo

Los costos son **estimación mía, sin medir**: «horas» si reutiliza lo que ya corre, «días» si requiere código nuevo.

**E1 · Instrumento independiente para el mecanismo (horas).** Fuente: Rosenblum y Pikovsky, Potsdam (bajado). Qué: reconstruir la conectividad efectiva desde los trenes de espigas simulados y compararla con el ranking anatómico, en estímulos que no se usaron para ajustar. Control rojo: reconstruir sobre un grafo cuyas aristas sabés permutadas, que debe fallar. Falsador: si no recupera los 17 relevos D→X mejor que el ranking, el ranking no medía causalidad. Límite del método: pide observar todos los nodos.

**E2 · Tareas temporales estándar (horas a un día).** Fuente: ITMO, Danilenko y Viktorov (bajado, copia HAL): capacidad de memoria, XOR retardado, Iris, Santa Fe. Qué: SparseLTC líquida contra tasa y contra los 40 barajados, en R2 y en el cerebro entero. Control rojo: una tarea con respuesta temporal conocida donde la tasa debe fallar por construcción. Falsador: sin ventaja de memoria sobre la tasa más allá del margen, se retira «líquida» como ventaja. Destraba H_ENTERA_LIQ (degenerada) y H_ENTERA_LAT.

**E3 · τ como estado en los lazos recurrentes (días).** Fuente: Klinshov y Nekorkin, IAP RAS (sin bajar, sólo resumen). Qué: brazo con τ o retardo adaptativo por actividad en los 17 relevos D→X. Control rojo: lazo sintético con τ fija, donde la oscilación lenta no debe aparecer. Falsador: sin oscilación lenta, o igual en los barajados, se descarta. Nota: tu modelo con τ fija no puede dar este régimen por construcción.

**E4 · Circuito mínimo por poda sintética (días).** Fuente: Pugliese et al. (preprint de bioRxiv, bajado). Qué: podar hasta el circuito mínimo necesario y suficiente del escape o del freno, en el real y en los barajados; agregar un canal eléctrico como parámetro (Hürkey 2023, bajado). Control rojo: podar un circuito conocido donde el mínimo se sabe. Falsador: si el mínimo del real no es más chico o más estable que el de los barajados, el cableado no concentra la función. Acota lo que quedaba abierto de H_FRENO.

**E5 · Cuántas y cuáles conexiones (días).** Fuente: Sboev, Kurchatov (bajado) y el trabajo de 2026 de «An» (no bajado). Qué: barrido de poda por arista sobre R2; buscar el acantilado en el real y en los barajados. Control rojo: el nulo de aristas aleatorias, que debe mostrar un acantilado distinto. Falsador: si el acantilado no cambia con el barajado, importa el volumen y no el cableado.

**E6 · Acople intermodal (días).** Fuente: Maksimenko y Hramov, Saratov, y Schöll y Zakharova, Berlín (bajados parcialmente). Qué: barrer la fuerza de acople entre módulos sensoriales y buscar un umbral crítico, real contra barajado que conserve neuropilo. Falsador: si el umbral no es más nítido en el real, el aislamiento intermodal no es propiedad del cableado. **Salvedad**: la teoría de esos grupos es de osciladores de fase, y tu red es de tasa o LIF; el puente es una analogía.

**E7 · Nulo generativo (días a semanas).** Fuente: Cuntz, Frankfurt (bajado). Qué: una regla local con pocos parámetros que genere el grafo (la plantilla de G1) y se mida contra el real y contra los barajados. Control rojo: la regla con los parámetros destruidos. Falsador: si la regla no reproduce la anatomía que reservaste, G1 no es generadora. Y la advertencia de Hiesinger: no decir «ahorro» sin medirlo.

**E8 · Señal real y hardware (días a semanas).** Fuente: LETI y Nawrot (bajados; las cifras vienen de mi informe 001, no verificadas en el PDF) como comparadores de tamaño; Heidelberg y Loihi 2 como techo (sin bajar). Qué: reemplazar una de las cuatro tareas sintéticas por señal de un sensor en el ESP32, y linkear y correr en el chip. Falsador: si el rendimiento en señal real cae por debajo de la regla simple, la línea no sirve para borde.

**Fuera del plan, por escala:** un experimento físico con osciladores analógicos con retardo (estilo Ponomarenko, Saratov). Es otro proyecto.

## 7. Orden y dependencias

`0a, 0b, 0c, 0d` en paralelo → `0e` → `E1` y `E2` en paralelo → `E5` → `E3` y `E4` → `E6` → `E7` → `E8`. E1 y E2 no dependen de 0e y se pueden adelantar si querés resultados rápido.

## 8. Lo que el banco puede afirmar al terminar la fase 0 y E1 a E2

Solo esto, y sólo si los controles dan rojo donde deben: el cableado real supera a sus barajados en estas tareas, con estos presupuestos, contra el modelo de Shiu; y el mecanismo propuesto se recupera (o no) con un instrumento que no es el ranking. No afirma superioridad sobre un lector entrenado.

## 9. NO MEDIDO

- Todos los costos de los ejes E1 a E8: son estimaciones mías.
- Que Klinshov, «An», Hiesinger, Heidelberg y Loihi digan lo que sus resúmenes sugieren.
- Que el plan no choque con el prerregistro sellado de A1, G1-A o HLC: no lo cotejé.
- Cuánta de la fase 0 ya está hecha en ramas que no leí.
