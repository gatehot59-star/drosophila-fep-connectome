# 2026-11-29-014 · Cruce de la literatura de Rusia, Ucrania y Alemania con tus trabajos: doce conexiones con experimento y falsador, las tres de mayor retorno y una corrección propia

## 1. Pedido

«Cruzá toda la documentación, bajada o no, de Alemania, Ucrania y Rusia con mis trabajos y encontrá conexiones o recursos y herramientas que puedan adaptarse a lo mío, modificarlo o potenciarlo.»

## 2. Herramientas y máquina

Lectura de los informes 001, 002 y 003 (máquina: sandbox), de la revisión 013 y, en tu portátil (host), `pdftotext` sobre tres PDF para verificar afirmaciones. No corrió ningún experimento. Todo lo que sigue como experimento es **propuesta**, no resultado; cada una trae su falsador.

## 3. Corrección propia, antes de nada

En la ampliación 002 y en el mensaje de entonces escribí que el PRE 111, 035313 de ITMO (Danilenko, Kovalev, Citrin, Locquet, Rontani, Viktorov) «predice la capacidad de memoria desde la distancia de los autovalores al eje imaginario». **Lo verifiqué contra el PDF y estaba sobredicho.** El paper hace análisis de estabilidad lineal del reservorio, muestra el espectro de autovalores donde el sistema rinde mejor en XOR retardado e Iris, y atribuye la riqueza de la respuesta a puntos de bifurcación de Hopf cercanos; no formula una regla que prediga la memoria desde esa distancia. Lo que sí vale: el espectro de autovalores del sistema linealizado como lente sobre las escalas de tiempo del reservorio. El texto del 002 en git queda con la frase vieja hasta que lo corrijas o me lo pidas.

## 4. Qué está leído y qué no

- **Bajados y con primera página verificada** (32 PDF; ver 009 y 010): Borst et al. 2019, Cuntz 2008 y 2013, Hürkey et al. Nature 2023, Rotter 2013, Rosenblum y Pikovsky 2023, Nawrot y Chicca 2021, Gordleeva 2021 y 2024, Strelkova y Anishchenko 2017, Omelchenko y Zakharova PRL, Maistrenko 2014 y 2019, LETI BDCC 2026, Sboev 2021 y 2024, Vidybida (arXiv). Copias alternativas: ITMO PRE y Chaos (HAL) y el preprint de Pugliese (bioRxiv).
- **No bajados, sólo resumen o referencia**: Klinshov y Nekorkin Chaos 2024 (el de la mielina adaptativa), Pugavko 2020 (copia sin texto extraíble), Krasnoyarsk, Kurchatov/Demin, el paper de Fly-CfC (preprint de un investigador independiente), Hiesinger, Heidelberg, Saratov-Ponomarenko 2022 y 2024.
- Siete de los ocho pdf bajados que no son la versión publicada (ver 010) conviene cotejarlos antes de citar cifras.

## 5. Las doce conexiones

**C1 · La tarea temporal que le falta a la líquida.** Tus H_ENTERA_LIQ (degenerada: tasa y líquida terminan en el mismo punto fijo, max|dr| = 4,55e−07) y H_ENTERA_LAT (+0,008) quedaron sin decidir por falta de una tarea temporal. ITMO usa justamente benchmarks estándar para reservorios: capacidad de memoria, XOR retardado, Iris y Santa Fe; LETI usa MNIST; Rusia y Alemania los publican con números contra los que comparar. *Propuesta*: correr SparseLTC líquida contra tasa en R2 y en el cerebro entero con esas tareas, contra los 40 barajados que ya tenés. *Falsador*: si la capacidad de memoria de la líquida no supera a la de la tasa por más del margen, queda refutada en ese eje y se retira la ventaja «líquida».

**C2 · La τ como estado, en los lazos recurrentes que ya mediste.** Klinshov y Nekorkin (Chaos 2024; resumen, no bajado): con mielinización adaptativa el retardo se vuelve estado y aparece una oscilación lenta que no existe con retardo fijo. Tus 17 relevos recurrentes D→X (DNp04→PVLP010) son exactamente lazos recurrentes. *Propuesta*: un brazo de SparseLTC con τ (o retardo) adaptativa por actividad, y mirar si en los lazos del freno aparece una oscilación lenta ausente con τ fija. Rotter (bajado, Front Comput Neurosci 2013) ya muestra que la micro-estructura cambia la estabilidad y que la τ se adapta en reservorios. *Falsador*: sin oscilación lenta en ninguno de los 17 lazos, o igual en los barajados, y se descarta. Advertencia que se desprende de Klinshov: tu modelo con τ fija **no puede** reproducir ese régimen por construcción.

**C3 · La memoria dura de DBC3 (120 pasos).** Tu línea DBC3 contra LSTM no aprendió a recordar y una máquina de estados le ganó (0,7663 contra ~0,68). Gordleeva y Kazantsev (Front Cell Neurosci 2021 y Chaos 2024, bajados): la memoria de trabajo de segundos la sostiene una **τ lenta del astrocito**, no un peso. *Propuesta*: a la memoria de DBC3 agregarle una segunda variable lenta, explícita, con τ del orden de la demora a recordar. *Falsador*: no supera el 0,7663 de la máquina de estados con el mismo presupuesto, y se archiva. El trabajo de 2026 de ese grupo con memoria en dos escalas (arXiv 2604.15391) no está bajado.

**C4 · Un instrumento independiente para el mecanismo.** Tu Freno Efectivo Rectificado dio 7/7 pero con ajuste retrospectivo (p≈ 0,14 con permutación compartida; una línea base llega a 6/7). Rosenblum y Pikovsky (bajado, 2023) reconstruyen conectividad dirigida desde fases o desde trenes de espigas. Limitación del propio paper: **asume que se observan las salidas de todos los nodos**, así que sirve sobre tus simulaciones (LIF de Shiu, Brian2), no sobre la mosca viva. *Propuesta*: reconstruir la conectividad efectiva desde los trenes de espigas simulados y comparar con el ranking anatómico, en estímulos nuevos que no usaste para ajustar. *Falsador*: si la reconstrucción no recupera los 17 relevos mejor que el ranking, el ranking no estaba midiendo causalidad. Es independencia del instrumento (W-01), no una mejora de potencia.

**C5 · El freno que FlyWire no tiene.** Tu H_FRENO quedó refutada a dos saltos y sospechás del cordón y de las uniones eléctricas. Hürkey et al. (Nature 2023, bajado): las uniones eléctricas débiles desincronizan el CPG del vuelo. Pugliese et al. (bioRxiv, bajado; Nature 2026): simulación dinámica del cordón ventral, con poda sintética hasta un CPG mínimo de tres interneuronas (una inhibitoria, dos excitatorias) necesario y suficiente, y con una predicción (DNb08) confirmada por optogenética. *Propuesta*: (a) adoptar su método de poda sintética para aislar el circuito mínimo del escape o del freno en vez de depender de rankings; (b) probar un canal eléctrico explícito como parámetro. *Falsador*: si el circuito podado no preserva el freno, o si un canal eléctrico no lo recupera en ningún valor razonable, se descarta esa explicación.

**C6 · El signo de la inhibición.** G1-A dio homofilia, no veto. Maistrenko (Kyiv, bajado) estudia redes donde el acople es atractivo y repulsivo y muestra que el signo decide si la red se parte; Schöll, Zakharova y Omelchenko (Berlín; PRL bajado) controlan quimeras con un marcapasos o con el retardo. *Propuesta*: un barrido de ganancia inhibitoria global y medir si los dominios de neuropilo se parten espontáneamente. *Salvedad*: esas teorías son de osciladores de fase y tu red es de tasa o LIF, así que el puente es una analogía, no una derivación. Prioridad media.

**C7 · El aislamiento intermodal.** Maksimenko y Hramov (Saratov, Innopolis): en una red multiplex, el acople entre capas suprime o excita la quimera. Es un análogo formal de cuánto se comunican dos neuropilos. *Propuesta*: barrer la fuerza de acople entre módulos sensoriales en SparseLTC y buscar un umbral crítico, real contra barajado que conserve neuropilo. *Falsador*: si el umbral no es más nítido en el real, el aislamiento no es propiedad del cableado.

**C8 · Cuántas y cuáles conexiones.** Sboev (Kurchatov, bajado BDCC 2024) compara bagging contra esparsificación en una SNN con plasticidad memristíva, y el trabajo de 2026 «An» (citado en el 001, no bajado) reporta un acantilado alrededor de k* ≈ 9 sinapsis. Es tu pregunta de H_PARES y de H_REUSO. *Propuesta*: barrer la poda por arista sobre R2 y buscar el acantilado en el real y en los barajados. *Falsador*: si el acantilado no cambia con el barajado, importa el volumen y no el cableado.

**C9 · Gramática generadora (Topo inverso, G0 y G1).** Cuntz (Frankfurt, bajado): **una sola regla de optimización** de ramificación reproduce las dendritas de las LPTC de la mosca. Hiesinger (FU Berlín; proyecto de la VW sobre el contenido de información del cableado, sin bajar) formula la pregunta de cuánta información necesita el cableado y cuánto comprime. Vidybida (bajado) tiene estadística exacta de condensación de información. *Propuesta*: tomar la estructura de la regla de Cuntz como plantilla para G1: una regla local con pocas parámetros que genere motivos y se pruebe contra el real. *Falsador*: la regla debe predecir anatomía reservada; si no, G1 no es generadora. Y la regla de oro de Hiesinger: no decir «ahorro» sin medirlo, que ya es tu línea «compresión no es ahorro de cálculo».

**C10 · Hardware real, y comparadores de tamaño.** Tu línea embebida compila (.text = 1.336 B a -Os) pero no linkeó ni corrió en el chip, y sus cuatro tareas son sintéticas. LETI (bajado, BDCC 2026) reporta un reservorio con neurona de umbral y diodo túnel con **97,9 % en MNIST**, y Nawrot y Chicca (bajado) muestran un circuito olfatorio larval con **menos de 200 neuronas y 1.000 sinapsis** corriendo en hardware mixto: los dos son comparadores de tamaño y de acierto para tu R2 de 1.504 neuronas. Heidelberg (BrainScaleS-2 con cerebro de insecto, sin bajar) y Wang 2025 (FlyWire en 12 chips Loihi 2, sin bajar) son los techos. *Propuesta*: reemplazar una de tus tareas sintéticas por señal real de un sensor en el ESP32. *Falsador*: si el rendimiento en señal real cae por debajo del de la regla simple, la línea no sirve para borde.

**C11 · Un experimento físico.** El grupo de Ponomarenko (Saratov, sin bajar) controla quimeras en multiplex de osciladores biestables con retardo con generadores físicos, no en simulación. Es lo único que te falta de tu propio límite («nada medido fuera de simulación»). *Salvedad*: un ESP32 digital no es un oscilador analógico; haria falta un circuito analógico de retardo. Es un proyecto de otra escala, no un siguiente paso barato.

**C12 · Posicionamiento de los papers.** Los comparadores que ya aparecieron (Fly-CfC, DOOMFLY con resultados negativos, la reseña de Yadro con tres niveles conectoma, actividad y conducta, y el preprint larval que separa grados y pesos del cableado exacto) son para citar con salvedades, no para ignorar. Pugliese es el mejor soporte externo de «la estructura computa» y, a la vez, tu argumento de que el circuito mínimo gana al cerebro entero: coincide con tu H_ESCALA refutada.

## 6. Las tres de mayor retorno (mi lectura)

1. **C4**, porque ataca lo que más te trabó: instrumentos no independientes. Es barato (trenes de espigas que ya simulás) y el resultado sirve sea cual sea.
2. **C1**, porque destraba dos hipótesis a la vez (H_ENTERA_LIQ y H_ENTERA_LAT) con tareas estándar y comparables.
3. **C2**, porque es la única que puede abrir un régimen que tu modelo actual no puede dar por construcción.

## 7. Lo que no conecta

Líquido-Cristal y HLC-4 no tienen contraparte en la literatura rusa, ucraniana ni alemana que haya leído; los áreas de LLM y de cuantización no entraron en los barridos. Ucrania sigue sin conectoma ni modelado de neuropilos.

## 8. NO MEDIDO

- Que cada paper «no bajado» diga lo que su resumen sugiere.
- Que las adaptaciones funcionen: son propuestas, ninguna corrió.
- Si Hiesinger, Krasnoyarsk, Kurchatov-Demin o Heidelberg tienen código o datos reutilizables: no lo verifiqué.
- El nombre y la disponibilidad de la librería RCNet de LETI, citada en el 001 sin verificar.
