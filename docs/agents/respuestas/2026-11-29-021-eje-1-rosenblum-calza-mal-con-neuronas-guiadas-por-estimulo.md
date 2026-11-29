# 2026-11-29-021 · Eje 1 del banco (instrumento independiente, Rosenblum y Pikovsky): el método asume osciladores y observar todos los nodos; tus neuronas del freno no son osciladores

## 1. Pedido

«OK» a: ¿arranco por un solo eje, el instrumento independiente del freno, y te lo muestro con datos tuyos?

## 2. Herramientas y máquina

`pdftotext` sobre el PDF bajado (`10.3389_fnetp.2023.1298228.pdf`, portátil de Abraham, vía el gateway); `search_code` sobre el repo. No escribió nada salvo este archivo. Cuota ajena: ninguna. **No se corrió ningún experimento.**

## 3. Qué se leyó

Resumen verbatim de Rosenblum y Pikovsky (2023), Front. Netw. Physiol. 3:1298228, páginas 1 y 2:

- «We review an approach for reconstructing **oscillatory networks**’ undirected and directed connectivity from data. The technique relies on inferring the phase dynamics model. **The central assumption is that we observe the outputs of all network nodes.**»
- Dos casos: señales oscilatorias suaves, o **datos pulsantes tratados como procesos puntuales**, donde «we use the instants of spikes to infer the phase dynamics model in the Winfree form».
- Distingue **conectividad estructural** de **conectividad de fase efectiva**, que difieren por términos de orden alto en las funciones de acople.

## 4. Qué significa para tu banco

1. **Observar todos los nodos:** en simulación se cumple. No es el problema.
2. **Osciladores:** el método asume que cada nodo tiene una fase, es decir, que oscila o dispara de forma regular por su cuenta. Las neuronas del circuito del freno en tus corridas (LIF o SparseLTC guiadas por un looming que dura una ventana corta) **responden a un estímulo**; no está medido que tengan un ritmo propio con fase estable. **Esto es lo que habría que chequear primero**, y puede dar rojo: si no disparan de forma periódica, el método no aplica tal cual.
3. **Lo que sí encaja:** la distinción estructural contra efectiva es la misma pregunta que tu H_MECANISMO MIXTA (el freno directo S→X explica sólo 23 a 49 %). Pero eso es un encuadre, no una herramienta lista.
4. **Datos:** la búsqueda de código en el repo por trenes de espigas guardados devolvió `incomplete_results: true` y cero filas, así que **no sé si hay tiempos de espigas por neurona guardados**; los recibos de H_MECANISMO que citó la lectura hablan de **cuentas** (646.130 cuentas y 6.640.717 espigas), no de series. Si no están, habría que re-simular.

## 5. Corrección a mis entregas anteriores

En la 014 y la 015 presenté este eje como «el instrumento independiente del mecanismo» sin señalar que el método está escrito para osciladores. **Estaba sobrevendido.** Queda como candidato condicionado a una prueba de aplicabilidad. Otras familias (modelos lineales generalizados sobre espigas, transferencia de entropía) pueden servir para el mismo propósito, pero **no salen de los papers bajados** y no las evalúe.

## 6. Qué propongo antes de construir nada

1. Una **prueba de aplicabilidad** con criterio previo: en una corrida existente de A1, ¿las neuronas de los 17 relevos disparan con regularidad suficiente (por ejemplo, un coeficiente de variación del intervalo entre espigas bajo un umbral que fijamos antes) como para definir fase? Si no, el eje 1 pasa a otra herramienta.
2. Verificar si hay tiempos de espigas guardados o hay que re-simular en Actions.
3. Recién ahí, sellar el prerregistro del eje 1.

## NO MEDIDO

- Si tus neuronas del freno tienen fase estable.
- Si hay series de espigas guardadas.
- Que el método funcione sobre el LIF de Shiu: no se probó.
- El resto del artículo (métodos y ejemplos): se leyó sólo el resumen y la primera página.

--- METODO PROMETEO ---
Acción delicada: NO
Maquina:         portátil de Abraham (lectura) + sandbox
Artefactos:      docs/agents/respuestas/2026-11-29-021-eje-1-rosenblum-calza-mal-con-neuronas-guiadas-por-estimulo.md + Doc de ClickUp
