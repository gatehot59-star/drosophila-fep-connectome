# 2026-11-29-016 · Fase 0 corregida tras releer las respuestas del 11 al 14 de octubre: de seis pasos quedan tres abiertos de verdad, y el banco ya tenía un resultado a favor en la función propia que yo no conté

## 1. Pedido

«Releé las respuestas del 11 al 14 de octubre y corregí la fase 0». Corrige la 015 (y la frase de la 013 sobre S y D), según la 015b.

## 2. Herramientas y máquina

Cinco lectores en paralelo leyeron **enteros** unos 125 archivos de `docs/agents/respuestas/` (10-11: 16; 10-12: 20; 10-13: 23; 10-14: 31 + 31). Cada uno contestó las mismas ocho preguntas con cita. Yo no re-abrí los archivos fuente: las cifras de abajo son las que los lectores citaron. Sandbox. **Nada corrió ni se selló.**

## 3. Estado de cada paso de la fase 0 de la 015

| Paso de la 015 | Estado tras releer | Evidencia citada |
|---|---|---|
| **0a** Brazo S sobre SparseLTC | **YA CORRIÓ, en tres sustratos y en la función propia.** Sacar de la fase 0 | 10-11-008 (4/4 empate, p 0,99/0,86/0,38/0,96); 10-11-010 (escape simple: W 1,000 contra S 0,5102, p 0,0398; **pero contra SL, que conserva lateralidad, empata, p 0,7463/0,8060**); 10-11-011 (escape difícil: W 0,8177 contra SL 0,6819, p 0,0348); 10-12-018 (tarea de la mosca sellada: **PAGA 6/6 contra SL y T, 0/300 igualan, Holm 0,0399**) |
| **0b** Brazo D (DualNoGate, h_r=26 h_m=8) | **No aparece en ningún archivo del 11 al 14 de octubre.** Sigue abierto según `CONTEXTO-motor.md` (24-ago); no verifiqué noviembre | Cuatro lectores: NO APARECE |
| **0c** Relanzar t3c3 y t8c0 de H_DEBILES | **ABIERTO.** La corrida quedó INVÁLIDA, faltan 20 de 600 corridas, y no hay relanzamiento documentado | 10-14-030 y 10-14-057: «falta relanzarla» |
| **0d** 40 nulos para la ventaja de τ compleja (p global 0,60) | **No se corrió, y no es lo mismo que otros 40 nulos que sí corrieron** (H_TAU_LIBRE: 40 SL y 40 T, p 1/41; H_LECTOR: p 1/41). Es una pregunta del motor complejo, que tus archivos llaman instrumento | 10-14-041; ninguna respuesta del 11 al 14 la cierra |
| **0e** Nulo combinado grado+neuropilo | **Parcialmente resuelto para el banco.** El SL del factorial «permuta destinos dentro de cada bloque» y conserva el in-degree exacto; 10-13-006 lo llama «el ensemble combinado de grado y neuropilo». Para la sección de dos saltos del Paper 1 (PR #2) sigue pendiente | 10-13-006, 10-13-008; 10-11-004 y 10-14-043 dicen lo contrario para esa otra sección |
| **0f** F05 / Tabla 8 | **Es del Paper 1, no del banco.** Suavizado, no reproducido; la v2 se publicó con la Limitación 5. Pide ≥100 realizaciones o retirarlo del título. **F01, F06 y F07 ya están corregidos** | 10-13-006, 10-13-014, 10-14-031, 10-14-035 |

## 4. Lo que la relectura agrega y yo no tenía

1. **El banco ya tiene un positivo en la función propia.** En la tarea de la mosca (46 neuronas, DNp06, giro bilateral), el cableado real le gana a 300 SL y 300 T en las seis celdas, con Holm 0,0399. Eso, más H_CABLEADO_R2/CE/NÚCLEO, es el resultado fuerte; lo «empate contra el barajado» ocurre en tareas genéricas. Mi frase de hoy «no le gana a la regla ni a un ridge» era cierta, pero «paga la sparsity, no la mosca» vale para las **cuatro tareas genéricas**, no para el banco entero.
2. **La salvedad de lateralidad.** En el escape simple, W le gana a S pero **empata con SL**: la ventaja se explica por conservar lateralidad, no por el cableado fino. En el escape difícil sí gana a SL (p 0,0348).
3. **La τ líquida entrenada paga en el escape**: 0,9826 contra 0,8263 de la fija entrenada, 4/4 semillas (10-11-012) y 0,9854 contra 0,9453 en la 014. Pero 10-11-015 deja **sola la semilla 0 firmada** (W 0,9802 contra 69 SL, p 0,014; peor semilla p 0,37). Esto matiza mi frase «la líquida no hace falta»: congelada no ayuda; entrenada, en el escape, sí.
4. **Pendientes que no estaban en mi fase 0**: H_TAU_JUSTO (dar a la regla la misma perilla; hoy +1,19 con piso debajo del margen), un S que conserve Dale (el motivo de 26 neuronas no tiene aristas inhibitorias), H_COMPARADOR, el nulo de parejas en BANC, y más semillas de entrenamiento para SL.

## 5. Fase 0 corregida (propuesta, sin sellar)

| Paso | Qué | Por qué va |
|---|---|---|
| F0-1 | **MultiCue con 50 semillas** (mismo workflow, gratis en Actions) | La mosca tiene 0,42× el error de su shuffle con τ fija (p 0,38 con 10 semillas); es lo único vivo del S genérico |
| F0-2 | **Relanzar las dos celdas de H_DEBILES** y re-agregar E1 y E2 | 20 de 600 corridas; la hipótesis está inválida por eso |
| F0-3 | **H_TAU_JUSTO** (regla con perilla equivalente, mismo presupuesto) | Decide H_SUPERA_R2 y H_TAU_JUSTO, que hoy quedan por debajo del margen de un punto |
| F0-4 | **Firmar la semilla 0 de la τ líquida entrenada**: SL con varias semillas de entrenamiento y la líquida plena sobre S | Hoy sólo la semilla 0 está firmada |
| F0-5 | **S que conserve Dale** en un motivo con inhibición | El motivo actual no puede poner a prueba el signo |
| F0-6 (opcional) | Brazo D | Sólo si querés el claim de «estructura congelada»; el del gate ya está limpio (21,85× a 108,11×, iso-run) |

**Salen de la fase 0:** S genérico (hecho), nulo combinado para el banco (SL lo es), F01/F06/F07 (corregidos), F05 y los 40 nulos de τ compleja (ver §6).

## 6. Decisiones que te tocan

- **F05/Tabla 8**: reproducir con ≥100 realizaciones o retirar el +14,8σ del título del Paper 1. No es del banco; es del Paper 1 v2.1.
- **40 nulos de τ compleja**: tus archivos llaman al motor complejo un instrumento y no un hallazgo; yo lo sacaría de la fase 0 salvo que quieras defender la ventaja compleja.

## 7. NO MEDIDO

- Noviembre: no releyeron las respuestas del 1 al 7 de noviembre en esta pasada (las leí por título y por la revisión 013); D, MultiCue-50 y H_DEBILES podrían haberse resuelto después.
- Las ramas: 78 respuestas viven sólo en ramas.
- Las cifras de arriba son las que citaron los lectores; no re-abrí los archivos fuente.
- Que F0-1 a F0-6 no choquen con los sellos de A1, G1-A y HLC.
