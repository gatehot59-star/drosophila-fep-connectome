# 2026-11-29-019 · CONTEXTO-motor reescrito con octubre y noviembre: la analogía del 96 % fijo quedó retirada, el cableado paga en la función propia y dbc3_motor.h sigue fuera de main

## 1. Pedido

«Reescribí el CONTEXTO-motor con los resultados de octubre y noviembre».

## 2. Herramientas y máquina

Base: el CONTEXTO-motor del 24-ago (leído entero) y lo que cinco lectores leyeron entero de las respuestas del 11-oct al 7-nov del conectoma y de noviembre de `dualbrain` (016, 017). Escritura: un commit a `main` con `docs/agents/CONTEXTO-motor.md` (sobrescrito) y esta respuesta. Sandbox. Acción delicada: no.

## 3. Qué cambió en el contexto

- **Retirado:** «el brazo S no corrió» y «W nunca se testó». S corrió tres veces; la analogía del 96 % fijo queda retirada en feedforward y recurrente.
- **Agregado:** el cableado sí paga en la función propia (6/6 contra 300 SL y 300 T, Holm 0,0399), con la salvedad de lateralidad en el escape simple; la τ líquida entrenada paga en el escape pero sólo la semilla 0 está firmada; memoria dura, mosca entera y escape del dron.
- **Agregado:** los seis pasos sellados de la fase 0 y sus bloqueos.
- **Vigente sin cambios:** la ablación del gate (21,85× a 108,11×), las 11 τ regionales hardcodeadas, los 1.336 B de `.text` en ESP32.

## 4. NO MEDIDO

- Que cada cifra coincida con su fuente: las citó un lector; no re-abrí.
- Las 78 respuestas de ramas.
- El estado actual de los 6 `.py` fuera de git y de las cuotas de Kaggle.

## Antes de firmar

| Afirmación | Instrumento | ¿Podía dar rojo? |
|---|---|---|
| nada del viejo contexto contradice a las respuestas | lectura de 10-11-008 y de las otras 124 por cinco lectores | sí (así apareció la contradicción del S) |
| las cifras nuevas son las del archivo | cita del lector con archivo | parcial: no re-abrí |

--- METODO PROMETEO ---
Acción delicada: NO
Maquina:         sandbox de ClickUp
Artefactos:      docs/agents/CONTEXTO-motor.md + esta respuesta en main + Doc de ClickUp
