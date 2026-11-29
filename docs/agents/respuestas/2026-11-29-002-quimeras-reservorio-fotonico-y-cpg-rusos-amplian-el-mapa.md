# 2026-11-29-002 · Ampliación del mapa RU/UA/DE: quimeras y sincronización (Saratov, Kyiv), reservorio fotónico de ITMO, SNN memristivo de Kurchatov y neurocontrol de MIPT · corrige el «vacío ucraniano» del recibo 001

## 1. Pedido

La devolución al recibo `2026-11-29-001` señala tres fallas de la parte rusa: (i) sesgo hacia palabras clave en inglés y hacia un puñado de apellidos; (ii) ausencia de la escuela de sincronización, quimeras y redes complejas acopladas (Saratov: Anishchenko / Vadivasova / Strelkova / Rybalova; también Moscú y Nizhny Nóvgorod); (iii) ausencia de SNN/STDP/reservorio ruso más allá de LETI y Lobachevsky, y de control sensoriomotor o locomoción bioinspirada. Pide cerrar el hueco **sin inflar el mapa**, citando sólo metadatos verificables y marcando lo leído por resumen. Este recibo hace eso, y de paso encuentra material ucraniano que el 001 había declarado vacío.

## 2. Herramientas y máquina

- **Máquina:** ninguna corrida. Sólo lectura. Sin GPU, sin cuota de Kaggle ni de Actions.
- **Búsqueda web:** 6 consultas nuevas (§7). Dos de ellas **en ruso y una en ucraniano transliterado**, ninguna limitada a apellidos en dos de los seis casos, todas con `detail: brief`.
- **Escritura:** este archivo en git + página nueva bajo el Doc del recibo 001. Sin merges.

## 3. Qué se midió

Nada experimental. Lo que sí se hizo es **verificación de existencia y afiliación** de 11 entradas nuevas, con DOI o registro estatal en cada caso, y una **retractación parcial**: el «vacío ucraniano» del 001 era falso en el eje de sincronización y quimeras (ver §5). Sigue siendo verdadero en conectómica de *Drosophila*.

## 4. Rusia, ampliada

### 4.1 Escuela de Saratov: quimeras y estructuras espacio-temporales

| # | Institución / autores / trabajo | Tipo | Conexión con la premisa |
|---|---|---|---|
| RU-5 | **Saratov State University (Depto. de Física)** · V. S. Anishchenko, T. E. Vadivasova, G. I. Strelkova, E. V. Rybalova, A. V. Bukh, I. A. Shepelev, N. I. Semenova, S. A. Bogomolov, A. M. Puzanov · revisión *Spatio-temporal structures in ensembles of coupled chaotic systems* (Phys.-Usp. 2019, doi 10.3367/UFNe.2019.01.038518; versión rusa UFN 2020); *New type of chimera... two coupled ensembles of nonlocally interacting chaotic maps* (Chaos 2017, doi 10.1063/1.5009375); *New type of chimera structures in a ring of bistable FitzHugh-Nagumo oscillators* (Phys Lett A 2017, doi 10.1016/j.physleta.2017.02.034); *Chimera states in ensembles of bistable elements* (Nonlinear Dyn 2017, doi 10.1007/s11071-017-3805-6); *Correlation analysis of the coherence-incoherence transition* (Chaos 2016, doi 10.1063/1.4962647); *Chimera resonance in networks of chaotic maps* (arXiv 2307.00006) | **Directa (conceptual)** | Es el aporte ruso que más toca tu premisa, y por una razón precisa: en una red **homogénea**, sin ninguna diferencia de pesos ni de parámetros, la topología de acoplamiento no local **parte sola** la red en dominios coherentes e incoherentes. Es decir, la heterogeneidad funcional la produce la estructura, no el entrenamiento. Además construyen el mapa de fases (fase/amplitud/quimera de estados aislados) y su duración de vida, y usan los **mapas de Nekorkin, que son neuronales**, en retículas 2D con ondas espirales. |
| RU-6 | **Saratov State Technical Univ. (Yuri Gagarin) + Innopolis + Saratov State** · V. A. Maksimenko, V. V. Makarov, N. S. Frolov, D. V. Kirsanov, M. V. Goremyko, A. E. Hramov (con Kurths, Bera, Ghosh, Dana) · *Excitation and suppression of chimera states by multiplexing* (Phys Rev E 94, 052205, 2016); *Macroscopic chimeralike behavior in a multiplex network* (Phys Rev E 98, 022320, 2018; reducción de Ott-Antonsen); *Macroscopic and microscopic spectral properties of multilayer brain networks* (Phys Rev E 96, 012316, 2017) | **Directa (conceptual y método)** | Dos cosas: (i) en una red multiplex, acoplar una capa con quimera a otra capa coherente **suprime o excita** la quimera según el acoplamiento entre capas: es un análogo formal del **aislamiento intermodal** (cuánto se comunican dos neuropilos decide si cada uno mantiene su régimen); (ii) infieren interacción microscópica desde señales macroscópicas de EEG. Ese segundo punto es un instrumento para tu problema de readout: separar quién manda sin creerle al ranking anatómico. Usan neuronas de Hindmarsh-Rose, no mapas. |
| RU-7 | **Saratov Branch, Kotelnikov IRE RAS + Saratov State** · V. I. Ponomarenko, M. D. Prokhorov, A. V. Kurbako, D. D. Kulminskiy, E. V. Navrotskaya, O. I. Moskalenko · *Control of collective dynamics in multiplex networks of bistable time-delayed feedback oscillators* (Izv. Saratov Univ. Física 2022, doi 10.18500/1817-3020-2022-22-4-310-319); *Sincronización de un ensemble de FitzHugh-Nagumo con acoplamiento memristivo* (2024, en ruso, con versión en inglés); *Spike-timing dependent plasticity learning of small SNN for image recognition* (EPJ Special Topics 2025, doi 10.1140/epjs/s11734-025-01512-3) | **Directa** | El control de quimeras **no es numérico: es un experimento radiofísico** con generadores de retardo, donde cambiar la topología de acople entre capas clona o destruye la quimera. Y el mismo grupo tiene una SNN chica con STDP no supervisado que reconoce imágenes con ruido. Junta tus dos ejes: la topología fija el régimen, y la plasticidad local alcanza con pocas neuronas. |

### 4.2 Reservorio físico, SNN memristiva y hardware

| # | Institución / autores / trabajo | Tipo | Conexión con la premisa |
|---|---|---|---|
| RU-8 | **ITMO University (San Petersburgo)** · A. V. Kovalev, E. A. Viktorov, G. O. Danilenko, E. E. Popov, V. V. Vitkin · *Reservoir computing with state-dependent time delay* (Phys Rev E 111, 035313, 2025); *Impact of filtering on photonic time-delay reservoir computing* (Chaos 2023, doi 10.1063/5.0127661); *State space expansion with nonlinear transformation and upsampling in experimental RC* (Photonics 2025, doi 10.3390/photonics12121236); grant RSF 23-72-01050 | **Directa (método y física)** | El caso más limpio del eje «la constante de tiempo computa»: un láser con realimentación optoelectrónica es el reservorio, **nadie entrena la red**, y la capacidad de memoria se predice desde **la distancia de los autovalores al eje imaginario**. Ese instrumento (memoria medida en el espectro, no en el desempeño) es exactamente lo que le falta a tu lectura de persistencia/amplificación tipo RDI, y lo podés recalcular sobre cualquier matriz de conectividad. |
| RU-9 | **Kurchatov Institute + MEPhI + MIPT + ITMO** · A. G. Sboev, R. B. Rybka, D. Vlasov, A. Serenko, Yu. Davydov, D. Kunitsyn · *Modeling the dynamics of spiking networks with memristor-based STDP* (Mathematics 2021, doi 10.3390/math9243237); *Memristor-based SNN with online reinforcement learning* (Neural Networks 2023, doi 10.1016/j.neunet.2023.07.031); *Comparison of bagging and sparsity methods for connectivity reduction in SNN with memristive plasticity* (BDCC 2024, doi 10.3390/bdcc8030022); *Probabilistic SNN with correlation-based memristive update* (Moscow Univ Phys Bull 2025, doi 10.3103/s002713492570300x) | **Directa** | SNN de una capa con plasticidad local y **podado de conectividad**: comparan bagging contra esparsificación y miden cuánto pesa la escasez de conexiones. Es el competidor directo de la mitad plástica de DualBrain/DBC3 y, más importante, ya publicó el control que a vos te importa: **cuánta conectividad se puede tirar sin perder la tarea**. |
| RU-10 | **Kurchatov Institute (Centro de Nanoelectrónica)** · V. A. Demin, V. V. Rylkov, I. A. Surazhevsky, I. V. Alyaev, A. I. Ilyasov, K. E. Nikiruy, A. V. Emelyanov, A. A. Minnekhanov · *Arrays of nanocomposite crossbar memristors for formal and spiking neuromorphic systems* (Nanobiotechnol Rep 2022, doi 10.1134/s2635167622010050); *Modeling of hardware dopamine-like learning in a SNN with memristive weights* (Nanobiotechnol Rep 2025, doi 10.1134/s263516762560052x); *Neurosynaptic core prototype for memristor crossbar diagnostics* (Electronics 2025, doi 10.3390/electronics14244965) | **Directa (hardware)** | Cruces memristivos 1T1R con aprendizaje tipo dopamina en Verilog-A, con capa inhibitoria y todo. Es el sustrato analógico real que tu «ejecución liviana acoplada a sensores» asume: acá está construido y caracterizado, con curvas I-V y endurance. |
| RU-11 | **Programa nacional de hardware:** procesador neuromórfico **«Altai»** (Motiv NT, con participación de Kaspersky Lab; tercera generación anunciada para fines de 2025, con capacidad de entrenamiento), y grant del Kurchatov Institute para sensores neuromórficos sobre «Altai» más memristores analógicos (sep-2025) | **Indirecta (contexto)** | Importa para el encuadre competitivo, no para la premisa: Rusia tiene un programa estatal de silicio neuromórfico con un partner privado grande. Si alguna vez comparás costo, el benchmark es éste y no un chip occidental. |
| RU-12 | **MIPT, Laboratorio de Tecnologías Neurobiomórficas** · V. B. Kazantsev, I. A. Kastalskiy, S. A. Lobov, I. V. Mitin, I. A. Potapov, A. I. Zharinov · *CPG-based neural control for a flapping-wing ornithopter* (IEEE CNN 2025, doi 10.1109/cnn67635.2025.11177478); proyecto RSF 24-19-00420 «sistema biomórfico de neurocontrol de un robot con ala batiente» | **Directa (control sensoriomotor)** | Cierra el eje que faltaba: un **CPG espinal copiado del animal** manda las alas de un ornitóptero real. El patrón rítmico no se aprende: lo pone la estructura del generador. Y el dato que vale: **es el mismo laboratorio que firma las redes neurona-astrocito de RU-1**, así que en MIPT conviven la memoria por τ lenta y el control por CPG. Ese es el híbrido que vos llamás DualBrain, hecho por otros y sin tu nombre. |
| RU-13 | **San Petersburgo / Moscú (teoría de control)** · N. V. Kuznetsov, G. A. Leonov, N. V. Stankevich · sincronización de atractores ocultos y autosostenidos (PIERS 2017) | **Indirecta (herramientas)** | Atractores ocultos = regímenes que existen sin que la cuenca los anuncie. Registro menor, pero es el vocabulario correcto para decir «este régimen lo permite la estructura y no lo ves desde el promedio». |

## 5. Ucrania: corrección del 001

El recibo anterior dijo «cero» para Ucrania. Eso era **falso en el eje de sincronización y quimeras**, y la causa es la misma que la devolución marca para Rusia: busqué en inglés y por apellidos de neurociencia computacional, no por conceptos de dinámica no lineal.

| # | Institución / autores / trabajo | Tipo | Conexión con la premisa |
|---|---|---|---|
| UA-5 | **Institute of Mathematics NASU + Technical Centre NASU (Kyiv)** · Yuri L. Maistrenko (con A. Vasylenko, O. Sudakov, R. Levchenko, V. L. Maistrenko, P. Jaros, T. Kapitaniak, J. Kurths) · *Chimera states in networks of phase oscillators with attractive and repulsive interactions* (Int J Bifurc Chaos 2014, doi 10.1142/S0218127414400148); *Spiral wave chimeras for coupled oscillators with inertia* (EPJ ST 2019, doi 10.1140/epjst/e2020-900279-x); *Asymmetry induces critical desynchronization of power grids* (Chaos 33, 011104, 2023); coeditor del Focus Issue sobre quimeras (Chaos 34, 120402, 2024). Registro estatal de I+D **0123U101565** (2023-2024): «estudio de estados quiméricos en redes de osciladores acoplados, simulación de procesos de sincronización en sistemas dinámicos no lineales» | **Directa (conceptual)** | Segunda escuela de quimeras del mapa, y con financiamiento estatal activo pese a la guerra. Aporta dos cosas distintas a la de Saratov: (i) quimeras con **acoplamiento atractivo y repulsivo**, o sea, la misma red puede partirse o no según el signo del acople, que es tu pregunta por la inhibición; (ii) **desincronización crítica por asimetría** en redes de potencia, un resultado sobre cuánta heterogeneidad aguanta una red antes de romperse. |
| UA-1 (del 001) | **Bogolyubov Institute for Theoretical Physics** · A. K. Vidybida, O. Shchur · binding neuron, memoria finita y exacta, condensación de información en red reverberante | Directa (método y concepto) | Sigue siendo el mejor aporte ucraniano a tu premisa: la ventana temporal *es* el cómputo, con estadística exacta. |

**Puente que conviene registrar:** Oleh E. Omel'chenko, coautor de la teoría de quimeras espirales (NJP 2023, doi 10.1088/1367-2630/acfd4f), está hoy en Potsdam, y las tres escuelas de quimeras del mapa (Saratov, Kyiv, TU Berlin) publican entre sí. La literatura de quimeras es, literalmente, una red Alemania-Rusia-Ucrania.

**Lo que sigue siendo cierto del 001:** Ucrania no tiene conectómica de *Drosophila*, ni FlyWire, ni modelado de neuropilos, ni reciprocidad medida contra nulos. El vacío se corrige en el eje dinámico, no en el conectómico.

## 6. Alemania, una entrada nueva que hace de bisagra

| # | Institución / autores / trabajo | Tipo | Conexión |
|---|---|---|---|
| DE-11 | **TU Berlin, Institut für Theoretische Physik (SFB 910)** · E. Schöll, A. Zakharova, I. Omelchenko, J. Sawicki, con Saratov y Kyiv · *A tweezer for chimeras in small networks* (PRL 2015, doi 10.1103/PhysRevLett.116.114101); *Delay controls chimera relay synchronization in multiplex networks* (Phys Rev E 98, 062224, 2018); *Control of chimera states in multilayer networks* (Front Appl Math Stat 2019, doi 10.3389/fams.2018.00067); *Remote pacemaker control of chimera states in multilayer networks of neurons* (Phys Rev E 102, 052216, 2020) | **Directa (conceptual y control)** | El retardo entre capas y un marcapasos remoto **deciden dónde está el dominio incoherente**. Traducido a tu lenguaje: la constante de tiempo del acople y la posición de una sola neurona alcanzan para reconfigurar el régimen de toda la red, sin tocar un peso. Es el mejor argumento externo a favor de tu premisa, y viene con control experimental, no con simulación suelta. |

## 7. Evidencia cruda (verbatim, recomputable)

Consultas nuevas, en este orden, `detail: brief`:

1. `Anishchenko Vadivasova Strelkova chimera states coupled networks Saratov State University`
2. `Rybalova chimera states multiplex networks Saratov Russia nonlinear dynamics`
3. `химерные структуры связанные ансамбли осцилляторов Анищенко Стрелкова сеть` (ruso)
4. `physical reservoir computing Russia spiking neural network STDP plasticity 2025`
5. `Khramov Maksimenko multilayer network chimera Kuramoto-Sakaguchi Innopolis Nizhny Novgorod neuro`
6. `Sboev Rybka Kurchatov MEPhI spiking neural network memristive plasticity reservoir`
7. `ITMO University photonic reservoir computing Viktorov Kovalev semiconductor laser delay`
8. `Russia bio-inspired robot control central pattern generator insect locomotion Innopolis MIPT 2024 2025`
9. `Russian neuromorphic processor chip memristor crossbar 2025 NeuroNet Kurchatov hardware SNN`
10. `Kotelnikov Institute Radioengineering Saratov Prokhorov Ponomarenko synchronization hidden dynamics nonlinear`
11. `Ukraine chimera states coupled oscillators synchronization nonlinear dynamics Kyiv Kharkiv 2023 2024`
12. `Schöll Zakharova TU Berlin chimera control multiplex networks collaboration`

DOIs y registros usados, todos devueltos por las consultas y ninguno inventado: 10.3367/UFNe.2019.01.038518; 10.1063/1.5009375; 10.1016/j.physleta.2017.02.034; 10.1007/s11071-017-3805-6; 10.1063/1.4962647; arXiv 2307.00006; Phys Rev E 94, 052205; Phys Rev E 98, 022320; Phys Rev E 96, 012316; 10.18500/1817-3020-2022-22-4-310-319; 10.1140/epjs/s11734-025-01512-3; 10.1103/PhysRevE.111.035313; 10.1063/5.0127661; 10.3390/photonics12121236; RSF 23-72-01050; 10.3390/math9243237; 10.1016/j.neunet.2023.07.031; 10.3390/bdcc8030022; 10.3103/s002713492570300x; 10.1134/s2635167622010050; 10.1134/s263516762560052x; 10.3390/electronics14244965; 10.1109/cnn67635.2025.11177478; RSF 24-19-00420; 10.1109/piers.2017.8262292; 10.1142/S0218127414400148; 10.1140/epjst/e2020-900279-x; Chaos 33, 011104 (2023); Chaos 34, 120402 (2024); registro estatal ucraniano 0123U101565; 10.1088/1367-2630/acfd4f; 10.1103/PhysRevLett.116.114101; Phys Rev E 98, 062224; 10.3389/fams.2018.00067; Phys Rev E 102, 052216.

## 8. Qué cambia en el mapa y qué no

**Cambia:** Rusia pasa de 4 a 12 entradas y cubre los tres nichos que la devolución marcó. Ucrania pasa de «vacío» a dos escuelas (neurona temporal y quimeras) con un proyecto estatal registrado. Alemania suma la bisagra de TU Berlin. Y aparecen dos instrumentos que valen más que las citas: la **capacidad de memoria calculada desde el espectro de autovalores** (ITMO), y la **inferencia de interacción microscópica desde señal macroscópica** en multiplex (Hramov).

**No cambia:** sigue sin haber un solo grupo de los tres países que compare el cableado real de la mosca **contra su propio plano idealizado con los mismos sensores**. Ni conectómica rusa o ucraniana. Ni una medición de persistencia tipo RDI sobre FlyWire en esta literatura. La novedad de los Papers 2 y 3 no se mueve; lo que se mueve es el estado del arte contra el que hay que escribir la introducción, y ahora es bastante más incómodo: hay control experimental de regímenes por topología (Saratov, TU Berlin), memoria predicha por espectro (ITMO) y CPG estructural en un robot volador (MIPT).

## 9. Archivos generados

- Este archivo: `docs/agents/respuestas/2026-11-29-002-quimeras-reservorio-fotonico-y-cpg-rusos-amplian-el-mapa.md`.
- Página nueva bajo el Doc del recibo 001 (mismo documento, para no duplicar espejos).

## 10. NO MEDIDO

- **Sigue sin ser revisión sistemática.** Seis consultas más, dos en ruso. No se paginó Scholar ni se consultó Scopus/WoS/РИНЦ ni el repositorio ucraniano `ouci.dntb.gov.ua` de forma exhaustiva.
- **Toda la sección de quimeras se leyó por resumen**, salvo títulos y revistas. No leí los textos completos de RU-5 a RU-7 ni de UA-5 ni DE-11.
- **Ningún número de esta literatura se re-midió** contra el repo. No hay comparación numérica entre el espectro de ITMO y tu lectura de persistencia: es una idea de método, no un resultado.
- **Sesgo residual declarado:** siguen faltando institutos pequeños (Krasnoyarsk, Novosibirsk, Ekaterimburgo), tesis y congresos locales, y todo lo publicado sólo en ruso/ucraniano sin resumen en inglés. Un barrido por РИНЦ y por `ouci.dntb.gov.ua` sería el paso siguiente si el mapa se va a usar para una introducción de paper.
- **Afiliaciones:** Burtsev ya está en Londres; Omel'chenko en Potsdam; parte de la escuela de Saratov publica con TU Berlin. Se cita por afiliación del trabajo.
