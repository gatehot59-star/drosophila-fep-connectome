# 2026-11-30-004 · Cruce de todo lo tuyo con Rusia, Ucrania y Alemania: hay dos híbridos cerca de cobrar y ninguno vende «mosca»; lo que se venda no puede salir de FlyWire (licencia no comercial) y sí de BANC; y cuatro roturas tuyas traban cualquier producto antes que la falta de ideas

## 1. Pedido

«Cruzá todos los trabajos relacionados de DualBrain, DBC3 y variaciones, más todo lo de la mosca, papers 1, 2 y 3, lenguaje topológico, motor de mosca para microcontroladores, todo lo que tengo, con lo descargado y lo no descargado pero nombrado de alemanes, ucranianos y rusos. Mi intuición me dicta que hay cosas que tienen ellos que mejoran o completan lo mío o viceversa, o hibridando obtendremos productos que pagan.»

Ya se había pedido a instancias anteriores (respuesta 2026-11-29-014 y su fe de erratas 014b). Esta vez el foco es qué paga.

## 2. Herramientas y máquina

- Cinco lectores delegados de sólo lectura: tu línea de motor (repos `dualbrain`, `mojo-absoluto` y este), tu línea de la mosca, literatura de Alemania y Ucrania, literatura de Rusia (los informes 001, 002, 003, 009 y 011 más verificación web de código y licencias) y mercado (web pública).
- En tu portátil, sólo lectura: `pdftotext` sobre cinco PDF bajados.
- Leído por mí en la web: la licencia de FlyWire, la de BANC y el README de `dualbrain`.
- No corrió ningún experimento. Sin cuota ajena.

Cada dato lleva su nivel: **[PDF]** lo leí en el PDF; **[WEB]** lo leí en la página; **[LECTOR]** lo trajo un lector y no lo re-verifiqué; **[RESUMEN]** sólo hay resumen.

## 3. Veredicto

Tu intuición es correcta a medias.

**Correcta:** hay piezas de ellos que tapan huecos concretos tuyos, y vos tenés algo que a los 53 trabajos les falta. Ninguno compara un cableado real contra sus barajados de grado exacto con los mismos sensores y la misma tarea [LECTOR, los dos lectores de literatura coinciden]. Ese banco es tuyo.

**Incorrecta en un punto:** el híbrido que puede cobrar pronto no vende la mosca. Vende un detector de fallas chico que aprende en el chip, o vende una auditoría. La mosca queda como credencial. No encontré evidencia pública de que alguien pague por «red cableada con el conectoma de Drosophila» [LECTOR de mercado].

**Lo que nadie había marcado:** los datos públicos de FlyWire son de uso no comercial. Lo que se venda no puede estar armado sobre FlyWire.

**Lo que traba antes que las ideas:** cuatro roturas en lo tuyo (sección 8). Ningún híbrido las arregla.

## 4. La traba de licencia

- FlyWire, textual: «FlyWire's public release data is made available under license CC BY-NC 4.0» y «FlyWire's latest public release is version 783» [WEB, flywire.ai/guidelines, leído hoy].
- BANC, textual: «The data on the Dataverse deposit (DOI 10.7910/DVN/7WTH1N) is released under CC BY 4.0» [WEB, github.com/htem/BANC-project, leído hoy].
- Tu motivo de 26 neuronas sale del parquet de FlyWire: el log de equivalencia del eje 2 declara `md5_parquet 3d802fd5…`, que es el de `2025_Connectivity_783.parquet`.
- Tu `LICENSE` (GPLv3, más licencia comercial para el motor embebido) excluye los datos de terceros [LECTOR].

Consecuencia: para investigar y publicar, FlyWire sirve. Para cualquier cosa que se cobre, el cableado tiene que salir de BANC, o no llevar cableado de mosca. Eso le da un segundo valor a H_COMPARADOR (repetir la prueba en BANC), que sigue NO MEDIDA: además de réplica independiente, es la que deja el motivo en una licencia que permite vender. Si un modelo entrenado con FlyWire queda alcanzado por la cláusula no comercial no está resuelto en la licencia; no lo doy por permitido.

## 5. Lo que ellos tienen y a vos te falta

Ordenado por cuánto cambia lo que podés hacer, no por país.

| Pieza ajena | Hueco tuyo que tapa | Qué se puede usar ya | Nivel |
|---|---|---|---|
| **LETI, San Petersburgo** (Kholkin, Karimov, Butusov, BDCC 2023): reservorios en **detección de fallas de rodamientos y engranajes**; reservorio de espigas cerca de 100 % contra 61 % del reservorio clásico en rodamiento por acelerómetro; datos «ETU Bearing» y «Bearing Data Center»; librería RCNet de Oldřich Koželský | Tus cuatro tareas son sintéticas y no hay un caso de uso que alguien compre ni una línea base pública | El artículo (CC BY), los datos públicos de rodamientos y RCNet (repositorio `okozelsk/NET`, licencia MIT según el lector) | [PDF] resumen y datos; licencia [LECTOR] |
| **Pugavko, Maslennikov, Nekorkin, Nizhni Nóvgorod** (2020): reservorio de **neuronas-mapa** de Courbage-Nekorkin; no integra ecuaciones y entrena sólo la salida | Tu motor necesita entrenarse afuera con gradiente; esto permite **aprender en el chip** ajustando sólo la lectura | La idea y las ecuaciones; código relacionado con licencia MIT (`Pugavkom/cgtasknet`), sin verificar que sea el del artículo | [RESUMEN]: la copia bajada es un escaneo sin texto; código [LECTOR] |
| **Vidybida, Kiev** (arXiv 1505.06603): neurona de integración y disparo **con enteros**, estados exactos | Tu paridad es de 8,9e−08 en coma flotante; con enteros puede ser bit a bit entre máquinas y sirve para tu cabecera Q15 | Reimplementar desde el artículo; no hay repositorio | [RESUMEN], no está bajado |
| **Hürkey, Schreiber, Duch, Alemania** (Nature 2023): las **uniones eléctricas** débiles desincronizan el generador de patrones del vuelo; código y datos en Zenodo | FlyWire no trae uniones eléctricas y tu H_FRENO quedó refutada sospechando justo eso | Código (Zenodo 7740678) y datos (Zenodo 7737730); licencia del paquete sin verificar | [PDF] la afirmación; Zenodo [LECTOR] |
| **Pugliese y otros** (copia de bioRxiv; Nature 2026): **poda sintética** del cordón hasta un circuito mínimo de tres interneuronas, con una predicción (DNb08) confirmada con optogenética | Topo hoy selecciona un subgrafo; no lo reduce al mínimo. Y coincide con tu H_ESCALA refutada (el cerebro entero no suma) | El método | [PDF] |
| **Gordleeva, Kazantsev, Nizhni Nóvgorod** (2021 a 2024): memoria de trabajo sostenida por una **variable lenta del astrocito** | DBC3 en XORMemory está en azar (67,0 ± 22,6 %) y la memoria larga no aprendió | Repositorio `altergot/neuro-astro-network-grayscale` (MIT); `sstasenko/burstingSNN` es GPLv3 | PDF bajados, no los abrí; código [LECTOR] |
| **Gürel, Rotter, Egert, Friburgo** (2009): reservorio con **constantes de tiempo adaptables por neurona**, código C++ y MATLAB | Control que le falta a H_TAU y a «la τ líquida», cuya versión general está refutada | Copia institucional del código; licencia sin verificar | PDF bajado, no lo abrí; [LECTOR] |
| **BrainScaleS-2 y hxtorch, Heidelberg**: chip analógico de 512 neuronas con acceso remoto gratis de prueba | «Nada medido fuera de simulación» | hxtorch (LGPL-2.1) en software; el acceso al chip pide cuenta EBRAINS, que normalmente exige correo institucional | [LECTOR] |
| **Nawrot, Chicca, Indiveri** (2021): vía olfativa de la larva, «<200 neurons and <1.000 synapses», en el chip DYNAP-SE | Comparador de tamaño para tu R2 de 1.504 neuronas y precedente de «módulo sensorial chico en hardware» | Código Brian2 sin licencia declarada | [PDF] la cifra; código [LECTOR] |
| **Hiesinger, Berlín**: proyecto de la Volkswagen 2026 «The Information Content of Brain Wiring» | Es tu pregunta de Topo inverso con financiación alemana. No es una herramienta: es un interlocutor | Nada para bajar | [LECTOR] |

Sin ruta desde una portátil en Argentina, y por eso afuera: memristores y crossbars de Kurchatov, la parte física del reservorio fotónico de ITMO, el procesador Altai, la neurona de tres elementos de LETI, y toda la teoría de quimeras (Saratov, Berlín, Kiev). Sirven para citar, no para construir.

## 6. Lo que vos tenés y a ellos les falta

1. **El control que nadie corrió.** LETI reporta un reservorio con «topología generada por algoritmo biológicamente motivado» [LECTOR]; Nawrot, un circuito tomado de la larva; Heidelberg, un cerebro de abeja en chip. Ninguno muestra qué pasa si se baraja el cableado conservando el grado. Tu banco contesta eso.
2. **Tus negativos son evidencia para ellos.** Tu H_FRENO refutada en un conectoma sólo químico es exactamente lo que predice Hürkey: falta un canal.
3. **Dos conectomas.** H_REUSO_ESTRICTO en FlyWire (88,35 %) y en BANC (82,60 %). Ninguno de los 53 cruza dos moscas [LECTOR].
4. **Chequeo flecha por flecha.** Topo v0.1 clasifica cada flecha de un programa contra el conectoma (cableada, signo contrario, sin vía directa). Es un verificador de afirmaciones «bioinspiradas» que nadie más tiene.
5. **Tamaño medido.** Código de 1.336 bytes y estado de 704 bytes en C99 (emulado). Ellos reportan FPGA, circuitos analógicos o chips de laboratorio, no un microcontrolador de pocos dólares.

## 7. Los híbridos, ordenados por cercanía a cobrar

La etiqueta es una categoría, no una promesa. Los montos son precios publicados que trajo el lector de mercado, no ventas comprobadas.

### H1 · Detector de fallas que aprende en el chip · CASH PROBABLE

- **Qué es.** Una librería chica para ESP32 que aprende «normal» en el propio dispositivo y avisa cuando una vibración o un sonido se sale. Vos ponés el motor en C99 y la disciplina de medición. Ellos ponen el aprendizaje sólo de la lectura (Nekorkin), la aritmética entera (Vidybida) y el blanco público con números (LETI, rodamientos).
- **Quién paga.** Trabajos de TinyML y ESP32 en Upwork y Freelancer: de 100 a 750 dólares por proyecto chico y de 20 a 50 dólares la hora en los mejores [LECTOR, con enlaces]. NanoEdge AI Studio de ST es gratis sólo para microcontroladores de ST y cobra derechos para los demás [LECTOR]: el ESP32 queda sin esa opción gratuita.
- **La mosca.** No entra en la venta. Si querés cableado de mosca adentro, tiene que venir de BANC.
- **Qué falta.** Correr en una placa real (nunca pasó), un sensor real y una comparación contra una regla simple.
- **Primer test, gratis, con falsador.** Sobre los datos públicos de rodamientos que usa LETI: reservorio chico más lectura, contra una regla espectral con umbral y contra una red mínima, con el mismo presupuesto de memoria. Si no iguala a la regla simple, el motor no entra al producto y nos enteramos antes de comprar nada. Corre en Actions.
- **Riesgo honesto.** Es probable que una transformada de Fourier con umbral le empate. En ese caso el servicio se puede vender igual, pero sin tu motor adentro.

### H2 · Auditoría independiente de afirmaciones de IA bioinspirada, neuromórfica o de borde · CASH PROBABLE, con la reputación como barrera

- **Qué es.** Tu banco como servicio: criterios sellados antes de correr, barajados de grado exacto, controles positivos y negativos, verificador aparte. Ellos ponen las afirmaciones a auditar en público como vidriera.
- **Quién paga.** Hay consultores que publican diagnósticos técnicos de hardware neuromórfico desde 2.500 a 5.000 euros y due diligence desde 1.950 dólares [LECTOR]. Son precios de lista: no encontré contratos. NeuroBench (Nature Communications, 2025) dice que al campo le faltan mediciones estandarizadas [LECTOR].
- **Encaje.** Es el respaldo técnico de lo que pediste para icca-engine.com el 29-nov: auditorías a empresas que implementaron IA.
- **Qué falta.** Dos o tres auditorías públicas como muestra, y sacar el banco de la mosca: hoy está atado a columnas y rutas de FlyWire y no corrió nunca sobre otra red [LECTOR].
- **Primer test.** El mismo de H1 mirado del otro lado: ¿la topología del reservorio importa en la tarea de rodamientos, o cualquier red dispersa rinde igual? Eso es la auditoría número uno, y sale del mismo cómputo.

### H3 · Banco abierto «¿importa el cableado?» sobre BANC, y el Paper 2 · BECA O PREMIO

- **Qué es.** H_COMPARADOR en BANC, con nulos mejores tomados de Rotter (micro-estructura y jerarquía), el canal eléctrico de Hürkey como parámetro y la poda de Pugliese. Es ciencia, y además limpia la licencia de H1 y H4.
- **Plata.** Emergent Ventures (acepta individuos de cualquier país, sin monto fijo), Manifund (condicional a juntar el mínimo), Foresight (de 10.000 a más de 300.000 dólares; la convocatoria cerró el 31-oct-2026), NLnet (5.000 a 50.000 euros, con la IA casi siempre fuera de alcance) [LECTOR]. Sin garantía y sin fecha.
- **Un paso que no cuesta.** Escribirle a Hiesinger ofreciendo el banco, no pidiendo un PDF.

### H4 · Topo a firmware: reflejos compilados para robots chicos · ESPECULATIVO

- **Qué es.** El lenguaje Topo compilado a tu cabecera Q15, con un generador de patrones a la salida (el de tres interneuronas de Pugliese; el de ornitóptero del MIPT es sólo resumen). El comparable que cobra es Opteran: ronda de 12 millones de dólares en 2022, sin ingresos públicos [LECTOR].
- **Por qué está lejos.** Tu dron escapa hacia la amenaza 4 de 4 (respuesta 2026-10-11-007), no corrió en hardware, y Topo inverso es una propuesta sin implementar [LECTOR].

### H5 · Mejoras de motor con piezas rusas · INVESTIGACIÓN

Variable lenta tipo astrocito para la memoria de DBC3, τ adaptable por neurona (Friburgo) y τ como estado (mielina adaptativa, Klinshov, sólo resumen). Cada una es un test sellado con falsador. Ninguna es un producto.

## 8. Las cuatro roturas tuyas que traban cualquier producto

1. **Falta el motor canónico.** README de `dualbrain`, textual: «Falta `dbc3_motor.h` (los bloques/swarm lo incluyen; sin él no compila)» y «Falta el script Python que produjo el benchmark DBC3-v3» [WEB]. Hay una reconstrucción en la rama del PR #25, sin pesos entrenados [LECTOR].
2. **Nunca corrió en un chip físico.** Los 1.336 y 704 bytes son de compilación y emulación. Sin `.elf`, sin latencia real, sin consumo [LECTOR]. El PR #25 tiene el instrumento de latencia y ningún resultado.
3. **Pesos de relleno.** El swarm de 178 motores corre con pesos placeholder y no produce salida útil [LECTOR].
4. **Licencias sin fijar.** `mojo-absoluto` no tiene licencia de distribución y `dualbrain` no la declara [LECTOR]. No se puede vender ni abrir lo que no tiene licencia.

## 9. Qué pasó con los cruces que ya se probaron

De las doce conexiones de la 014 se probaron dos. La C4 (Rosenblum) dio NO_APLICA y su reemplazo quedó VÁLIDO pero discrimina poco. La C1 (tareas temporales al estilo ITMO) dio SIN VEREDICTO. Las dos en la auditoría 2026-11-30-01. Ninguna de las otras diez corrió.

## 10. Qué necesito de vos

1. ¿Tenés un ESP32 y un acelerómetro o un micrófono? Si no, son unos pocos dólares y es la compra que destraba H1.
2. ¿Sello el primer test de H1 y H2 (datos públicos de rodamientos, gratis en Actions)?
3. ¿Dónde está el `dbc3_motor.h` original? Si se perdió, la reconstrucción pasa a ser el canónico y hay que decirlo.
4. ¿Le escribimos a Hiesinger ofreciendo el banco?

## 11. Evidencia cruda

```
[PDF] 10.3390_bdcc7020110.pdf (LETI 2023), resumen:
  "For one of the test problems, namely, ball bearing diagnosis using an accelerometer, the accuracy of the
   classification using reservoir SNN almost reached 100%, while the reservoir ANN was able to achieve
   recognition accuracy up to only 61%."
  417: The RCNet library by Oldřich Koželský was chosen for implementing both ESN and LSM.
  446: 2.4.1. ETU Bearing Dataset
  638: 2.4.2. Bearing Data Center Dataset
[PDF] 10.1088_2634-4386_ac3ba6.pdf (Nawrot y otros):
  19: of <200 neurons and <1.000 synapses the larval olfactory pathway
  85: on the mixed-signal neuromorphic hardware DYNAP-SE [60]
[PDF] 10.3390_bdcc10040115.pdf (LETI 2026):
  31: accuracy (97.9% and 89.5%, respectively) while offering estimated energy efficiency and
  1254: the five-layer perceptron using data from 200 neurons, and 97.9% for the SVM-RBF using
[PDF] copias_alternativas/10.1038_s41586-026-11195-y__submit0.pdf (Pugliese y otros):
  28: for walking (DNg100). By synthetic pruning of the VNC network, we isolated a minimal three-neuron
  32: (DNb08) produce rhythmic leg movements, which we experimentally confirmed using optogenetics in
  86: a minimal rhythm-generating circuit of three VNC interneurons that is sufficient to generate rhythmic leg
[PDF] 10.1038_s41586-023-06099-0.pdf (Hürkey y otros):
  28: for network desynchronization that relies on weak electrical synapses and
  36: neural circuits and highlight the relevance of detecting electrical synapses in
[WEB] flywire.ai/guidelines: "FlyWire's public release data is made available under license CC BY-NC 4.0"
[WEB] github.com/htem/BANC-project, sección License: "The data on the Dataverse deposit (DOI 10.7910/DVN/7WTH1N) is released under CC BY 4.0."
[WEB] github.com/gatehot59-star/dualbrain README: "Falta dbc3_motor.h (los bloques/swarm lo incluyen; sin él no compila)."
```

Los informes completos de los cinco lectores quedaron en la conversación, no en git: lo que usé de ellos está citado arriba con su etiqueta.

## 12. NO MEDIDO

- Ningún híbrido corrió. Todo lo de la sección 7 es propuesta.
- Que tu motor iguale a una regla simple en rodamientos: es justamente el primer test.
- Los precios y la demanda: son anuncios y páginas de servicios que trajo un lector; no verifiqué cada enlace ni hay ventas comprobadas.
- Las licencias de RCNet, `cgtasknet`, hxtorch y los repositorios de astrocitos: las informó un lector.
- Si un modelo derivado de FlyWire puede venderse: la licencia no lo resuelve y no consulté a nadie.
- De los 36 PDF abrí cinco hoy. Los trabajos marcados [RESUMEN] pueden no decir lo que su resumen sugiere.
- Las cifras de tus repos marcadas [LECTOR] (DBC3, bytes, pruebas de Topo, porcentajes de reuso).
- Si conseguís una cuenta EBRAINS sin institución.
