# 2026-11-29-001 · Mapa bibliográfico RU / UA / DE sobre la premisa «la estructura ya computa» (conectoma de *Drosophila*, dinámicas continuas/SNN/reservorio, híbridos tipo DualBrain)

## 1. Pedido

Rastrear y agrupar, por país (Rusia, Ucrania, Alemania), la literatura pública e indexada que dialogue, directa o indirectamente, con la premisa: **gran parte del cómputo, filtrado sensorial, regulación y respuesta conductual de *Drosophila* ya está en la estructura (topología, neuropilos, constantes de tiempo, motivos recíprocos) antes de depender del entrenamiento de pesos**. Ejes: (a) conectómica de *Drosophila* / FlyWire v783, aislamiento intermodal, acceso motor restringido por neuropilo, reciprocidad sináptica frente a nulos; (b) dinámicas continuas / LTC / SparseLTC y métricas de persistencia-amplificación (coseno RDI) frente a lineales, LIF-soft, reservorio y SNN; (c) arquitecturas híbridas determinista + plástica (DualBrain / DBC3) para ejecución liviana en C y acoplamiento a sensores analógicos; y (d) **todo lo que ya existe en git sobre DualBrain y sobre la mosca**.

## 2. Herramientas y máquina

- **Máquina:** ninguna corrida. Este turno es lectura y búsqueda; no se ejecutó código propio, no se usó GPU, no se gastó cuota de Kaggle ni de Actions.
- **Lecturas de git (GitHub, cuenta `gatehot59-star`):** `drosophila-fep-connectome/docs/agents/` (13 entradas), `docs/agents/respuestas/` (enumerado, 280+ archivos), `docs/agents/CONTEXTO-drosophila-fep.md` (SHA `ff447c0ca3bae0a08330b5b86c0909c38fc4114c`), `dualbrain/docs/agents/estado/2026-11-10-liquido-cristal-estado.md` (SHA `6afcb9f1fa06e08784403c0fb363e9b1532e0a96`), `dualbrain/docs/agents/estado/` (5 archivos) y `dualbrain/docs/agents/respuestas/`.
- **Búsqueda web:** 14 consultas (ver §9), con devolución de metadatos bibliográficos (DOI, año, autores, afiliación cuando el índice la trae).
- **Escritura:** este archivo + el Doc de ClickUp espejo. Nada de merges, nada de ramas nuevas, nada de tocar código.

## 3. Qué se midió

Nada físico: **no hay medición nueva en este turno**. Lo que hay es verificación de existencia bibliográfica y de afiliación, y un contraste contra los números ya sellados del repo. Los números del proyecto se citan de lo ya medido y commiteado, no re-medidos hoy:

| Hecho del repo citado | Valor | Fuente en git |
|---|---|---|
| FlyWire v783 (mosca entera) | 138.639 neuronas, 15.091.983 aristas, 6.032.681 inhibitorias | `CONTEXTO-drosophila-fep.md`, respuesta 2026-10-14-001 |
| Parquet idéntico al de Shiu | blob `d386555d` | respuesta 2026-10-14-046 |
| R2 (recorte) | 33.489 neuronas, 4.031.897 aristas | 2026-10-13-007 |
| H_CABLEADO_CE | 0,9465 vs SL 0,6488 / T 0,7596 | 2026-10-14-001 |
| H_ESCALA (cerebro entero vs R2) | REFUTADA, +0,01 pt, IC90 [-0,01; +0,04] | 2026-10-14-001 |
| H_TAU (tau elegida por CV) | SOSTENIDA, +1,78 pt | 2026-10-14-015 |
| H_RIVAL (ridge sobre las mismas 564 entradas) | REFUTADA para la mosca, -5,03 pt | 2026-10-14-034 |
| H_PARES_DATOS | SOSTENIDA: 240 rasgos de la mosca superan a PCA y a proyección aleatoria con pocas etiquetas | 2026-10-14-061 |
| H_REUSO_ESTRICTO | FlyWire 88,35 % / BANC 82,60 % contra nulos, Holm 0,0199 | 2026-11-01-005 |
| H_MECANISMO_DNp04 | SOSTENIDA_EN_MODELO, fila DNp04 a PVLP010 = 40,6 % del freno | 2026-11-02-006 |
| BANC v888 | meta md5 `8c2b93a6`, aristas md5 `08542b07` | 2026-10-14-002 |
| HC-2 SparseLTC | empata 48/48 con el control lineal | `mojo-absoluto` |
| HC-3b DBC3 | AULC 0,823 vs 0,635 | `mojo-absoluto` |
| HLC-4 (Líquido-Cristal) | SIN SEÑAL DETECTABLE; composición y exactitud extremo a extremo NO demostradas | `dualbrain/docs/agents/estado/2026-11-10` |

## 4. Lo que ya está en git (mosca y DualBrain), porque la literatura se juzga contra esto

- **La mosca:** FlyWire v783 completo y verificado byte a byte contra el `Connectivity_783.parquet` de Shiu, con signo por neurotransmisor predicho; **BANC v888** como segundo conectoma natural con pareja de tipo y `fafb_783_match_id`; el recorte **R2**; y el cerebro entero corriendo en numpy disperso con la ecuación SparseLTC (3,7 s y 2,25 GB por corrida en brain-env). El banco sellado compara el cableado real **contra sus propios barajados** (SL: destinos permutados; T: tipos) y **contra el plano idealizado de la mosca con los mismos sensores**.
- **DualBrain / DBC3:** compuerta vectorial frente a LSTM (AULC 0,823 vs 0,635); SparseLTC empata con su control lineal 48/48 (HC-2); la neurona «líquida» nativa es la familia LTC (Hasani et al., AAAI 2021) y la entrenada es una GRU sin reset (Cho et al., EMNLP 2014), con LayerNorm; antecedentes directos: LTC sobre cableado tipo *C. elegans* (Lechner et al., Nat Mach Intell 2020) y tau entrenadas por tipo sobre 45.669 neuronas del sistema visual de la mosca (Lappalainen et al., Nature 2024).
- **El límite honesto que este mapa tiene que respetar:** nada medido fuera de simulación; la vara externa es el modelo LIF de Shiu, no la mosca viva; FlyWire **no trae uniones eléctricas**, y eso ya está identificado como causa probable de que el freno del giro no aparezca a dos saltos (H_FRENO REFUTADA, 2026-10-14-024).

## 5. Alemania

Alemania es, de los tres, el único país con las tres capas completas: conectómica/estructura de la mosca, dinámica teórica de redes, y hardware analógico continuo.

| # | Institución / autores / trabajo | Tipo | Conexión con la premisa |
|---|---|---|---|
| DE-1 | **MPI for Biological Intelligence (Martinsried)** · Alexander Borst, J. Haag, A. Mauss · *How fly neurons compute the direction of visual motion* (J Comp Physiol A, 2019, doi 10.1007/s00359-019-01375-9); Haag et al., eLife 2016 (17421); eLife 2017 (29044) | **Directa** | La selectividad direccional de T4/T5 **ya está resuelta en la columna**: cuatro subtipos por columna, cada uno proyectando a una capa distinta de la lobula plate, con excitador central rápido, amplificador retrasado del lado preferido e inhibidor retrasado del lado nulo. No hay aprendizaje: hay cableado + retardo. Es el mejor caso alemán de «la estructura computa». |
| DE-2 | **Hermann Cuntz** (Frankfurt; antes MPI con Borst) · *Optimization principles of dendritic structure* (Theor Biol Med Model, 2007, 4:21); *The Morphological Identity of Insect Dendrites* (PLoS Comput Biol, 2008, 1000251); *Preserving Neural Function under Extreme Scaling* (PLoS ONE, 2013) | **Directa (estructural)** | Una **sola regla de ramificación** (minimizar cableado, maximizar «democracia sináptica») reproduce dendritas de LPTC indistinguibles de las reales: el programa genético del branching sería constante y sólo el campo de cobertura sería específico de tipo. Es tu premisa en su forma más limpia: la forma se genera por optimización, no por pesos. |
| DE-3 | **FU Berlin, Institute of Biology** · P. Robin Hiesinger · *Activity-Independent Prespecification of Synaptic Partners* (Curr Biol, 2006); *Serial synapse formation...* (Dev Cell, 2019); *Autophagy-dependent filopodial kinetics...* (Nat Commun, 2020); libro *The Self-Assembling Brain* (Princeton UP, 2021); proyecto VW «The Information Content of Brain Wiring» (1,12 M EUR, desde ene-2026, con *Drosophila*) | **Directa (premisa)** | Los socios sinápticos se prescriben antes de la actividad; el número de sinapsis lo fija un programa autónomo de la célula; y el proyecto formal es literalmente **cuánta información hace falta para tener este cableado y cuánto comprime**. Es el marco teórico que tu «la estructura ya codifica la función» necesita citar, y el que te obliga a no decir «ahorro» sin medirlo. |
| DE-4 | **HU Berlin + FU Berlin** · Silvan Hürkey, Jan-Hendrik Schleimer, Stefanie Ryglewski, **Susanne Schreiber**, Carsten Duch · *Gap junctions desynchronize a neural circuit to stabilize insect flight* (Nature, 2023, doi 10.1038/s41586-023-06099-0) | **Directa** | El CPG del vuelo asíncrono produce una **secuencia fija de activación** a partir de sinapsis eléctricas débiles + excitabilidad intrínseca + arquitectura; el patrón no se aprende, emerge. Doble uso: (i) confirma que la temporalidad está en la estructura; (ii) recuerda que **FlyWire no tiene eléctricas**, así que un modelo sólo-químicas pierde un canal entero. |
| DE-5 | **Bernstein Center Freiburg** · Stefan Rotter (con Gürel, Egert, Pernice, Deger, Jovanović) · *Functional identification of biological neural networks using reservoir adaptation* (J Comput Neurosci, 2009); *The relevance of network micro-structure for neural dynamics* (Front Comput Neurosci, 2013); *Extending Stability Through Hierarchical Clusters in ESNs* (Front Neuroinform, 2010) | **Indirecta / método** | Reservorio con **tau de fuga adaptadas** y prueba explícita de que la micro-estructura (clusters, jerarquía) cambia estabilidad y dinámica. Es el control que tu H_TAU necesita: en la literatura la tau se adapta, no se hereda. |
| DE-6 | **U. Potsdam** · Michael Rosenblum, Arkady Pikovsky · *Inferring connectivity of an oscillatory network via the phase dynamics reconstruction* (Front Netw Physiol, 2023) | **Indirecta / método** | Reconstrucción de acoplamiento dirigido desde fases o desde trenes de espigas. Herramienta directa para auditar tus lazos S-X-D sin creerle al ranking anatómico (que ya te falló: LHAD1g1 con 399 sinapsis lleva el 2 % del freno). |
| DE-7 | **Kirchhoff-Institut, Heidelberg** · Johannes Schemmel, Mihai Petrovici, Karlheinz Meier (+) · BrainScaleS-2 (*arXiv 2201.11063*; *From clean room to machine room*, Neuromorph Comput Eng, 2023) + **cerebro de insecto embebido**: Schreiber et al., *Emulating insect brains for neuromorphic navigation* (arXiv 2401.00473) | **Directa (hardware)** | Emulación **física** en tiempo continuo, 512 neuronas y 131k sinapsis por chip, 1.000x más rápida que la biología; y una abeja virtual integrando camino **entera dentro de un chip**, ajustada por estrategia evolutiva, no por descenso de gradiente. Es tu «ejecución ligera acoplada a sensores analógicos» ya construida por otros. |
| DE-8 | **TU Dresden** (Christian Mayr, Johannes Partzsch, Bernhard Vogginger) + HBP · *Neuromorphic hardware for sustainable AI data centers* (arXiv 2402.02521) | **Indirecta** | Estado del arte de integración neuromórfica en centros de datos; útil para el encuadre de costo energético, no para la premisa. |
| DE-9 | **U. Colonia** (Martin Nawrot) + **U. Bielefeld** (Elisabetta Chicca) con Indiveri (ETH) · *A neuromorphic model of olfactory processing and sparse coding in the Drosophila larva brain* (Neuromorph Comput Eng, 2021, doi 10.1088/2634-4386/ac3ba6) | **Directa** | Con **<200 neuronas y <1.000 sinapsis** del lóbulo olfatorio larval, más inhibición recurrente y adaptación, sale código disperso en hardware mixed-signal en tiempo real. Es la prueba de que el circuito chico y estructurado ya hace el trabajo: no hay entrenamiento de la red. |
| DE-10 | **Jacobs U. Bremen / UKE Hamburg** · Fatemeh Hadaeghi · *Neuromorphic Electronic Systems for Reservoir Computing* (arXiv 1908.09572) | **Indirecta / revisión** | Mapa de reservorios sobre hardware (analógico, FPGA, memristor). Buen punto de entrada si querés justificar el reservorio como sustrato barato. |

**Lectura alemana en una línea:** Alemania ya demostró, en la mosca y con hardware, casi todos los eslabones de tu premisa por separado (DE-1 a DE-4 y DE-7 a DE-9). Lo que **no** tiene es el banco que compara el cableado real contra su propio plano con los mismos sensores. Ese hueco es tu novedad, y sigue siendo «búsqueda acotada» hasta una revisión sistemática.

## 6. Rusia

Rusia no tiene conectómica de *Drosophila*. Tiene, en cambio, la mejor línea del mundo en **modulación astrocítica de SNN** y una escuela fuerte de dinámica no lineal; y cubre el eje «hardware analógico» con memristores.

| # | Institución / autores / trabajo | Tipo | Conexión con la premisa |
|---|---|---|---|
| RU-1 | **Lobachevsky State University (Nizhny Novgorod) + Innopolis + MIPT** · Susanna Gordleeva, Victor Kazantsev, Yuliya Tsybina, Sergey Stasenko, Sergey Lobov, Valeri Makarov, Alexey Mikhaylov · *Modeling Working Memory in a Spiking Neuron Network Accompanied by Astrocytes* (Front Cell Neurosci, 2021, 631485); *Information Encoding in Bursting SNN Modulated by Astrocytes* (Entropy, 2023); *Astrocyte control bursting mode of SNN with memristor-implemented plasticity* (Chaos, 2024, 114648); *Neuromorphic Navigation... Dual-Timescale Neuron-Astrocyte Memory* (arXiv 2604.15391, v2 oct-2026); *Toward Reflective SNN Exploiting Memristive Devices* (Front Comput Neurosci, 2022, 859874) | **Directa (indirecta en especie)** | Es tu eje «modulación glial/astrocítica» con números: la memoria de trabajo de segundos la sostiene la **tau lenta del astrocito**, no un peso entrenado; y en el trabajo de 2026 la exploración sale de una «memoria de contexto topológico» que suprime estados ya visitados. Si tu premisa es «la constante de tiempo es parte del cómputo», este grupo ya la publicó, en otro sustrato. |
| RU-2 | **Institute of Applied Physics RAS (Nizhny Novgorod)** · Vladimir Nekorkin, Vladimir Klinshov, Oleg Maslennikov, A. Dmitrichev · *Nonlinear dynamical models of neurons: Review* (Izv. VUZ, 2019); *Nonlinear oscillations and waves in neurodynamics* (Phys.-Usp., 2008); memoria de corto plazo como clusters de actividad periódica (2004) | **Indirecta (herramientas)** | Bifurcaciones, sincronización y patrones localizados: el vocabulario para demostrar que una dinámica dada es inevitable por la estructura y no por los pesos. Útil para el paper, no para el banco. |
| RU-3 | **Kurchatov NBIC / MIPT** (hoy LIMS, Londres) · Mikhail Burtsev · *Patterns of Spiking Activity of Neuronal Networks in Vitro as Memory Traces* (2016); laboratorio de sistemas neuromórficos y cognitivos (2005-2012) | **Indirecta** | Cultivos con MEA leídos como trazas de memoria: el sustrato biológico sin entrenamiento. Su línea actual es LLMs; citarlo como antecedente, no como programa vivo en Rusia. |
| RU-4 | **St. Petersburg Electrotechnical University «LETI»** · Denis Butusov, Timur Karimov, Vyacheslav Rybin, V. Pchelko, V. Kholkin, O. Druzhina · *Comparing Reservoir ANN and SNN in Machine Fault Detection* (BDCC, 2023); *Experimental Validation and Reservoir Computing Capability of Spiking Neuron Based on Threshold Selector and Tunnel Diode* (BDCC, 2026, doi 10.3390/bdcc10040115); librería **RCNet** | **Directa (método y hardware)** | LSM con topología aleatoria espacialmente dependiente que llega a **97,9 % en MNIST** con una neurona de umbral + diodo túnel, comparable a implementaciones FPGA/memristor. Es el competidor más cercano a tu «reservorio barato» y el lugar donde tu ventaja tendría que ser medida, no afirmada. |

**Vacíos rusos:** no se encontró ningún grupo ruso con conectoma de *Drosophila*, FlyWire, ni modelado de neuropilos; tampoco reciprocidad sináptica medida contra nulos. Si aparece, será en genética de la mosca (Novosibirsk/Moscú), no en conectómica.

## 7. Ucrania

Ucrania es el caso más delgado y conviene decirlo sin maquillaje: **no hay conectómica de insectos ni modelado de la mosca**. Lo que hay es una escuela teórica de neurona y una escuela de arquitectura de neurocomputadores, ambas soviéticas de origen y activas en parte.

| # | Institución / autores / trabajo | Tipo | Conexión con la premisa |
|---|---|---|---|
| UA-1 | **Bogolyubov Institute for Theoretical Physics, Kyiv (Depto. de Sinergética)** · Alexander K. Vidybida (con O. Shchur) · *Information processing at single neuron level* (2007); *Output stream of binding neuron with feedback* (EPJ B, 2008); *Testing of information condensation in a model reverberating SNN* (Int J Neural Syst, 2011); *From chaos to clock in recurrent neural net* (BioSystems, 2022); *Simulating LIF with integers* (2015) | **Directa (método y concepto)** | La **«binding neuron»** tiene memoria finita y exacta: la ventana temporal *es* el cómputo, y con eso describe analíticamente la distribución de intervalos entre espigas y la «condensación de información» en una red reverberante sin aprendizaje. Es la formalización más limpia del eje «constantes de tiempo como cómputo», y encima da un instrumento de estadística exacta para comparar redes. |
| UA-2 | **Vinnytsia National Technical University** · O. K. Kolesnytskyi · *Principios de construcción de la arquitectura de neurocomputadores de espigas* (Visnyk VNTU) | **Indirecta (hardware)** | Arquitectura de neurocomputador con SNN como unidad operativa. Interés histórico-arquitectónico; sin resultados que compitan con LETI o Heidelberg. |
| UA-3 | **IMMSP, NASU (Kyiv)** · A. M. Reznik y depto. de neurotecnología · neurocomputadores y métodos no iterativos de entrenamiento | **Indirecta** | Antecedente institucional de neurocomputación ucraniana; sin conectoma ni SNN moderno publicado que se haya podido verificar. |
| UA-4 | **Institute of Mathematics, NASU** · O. Samoilenko · *Neuromorphic Computing: Is It Worth It?* (conferencia de jóvenes matemáticos, 2023) | **Indirecta (señal)** | Indica interés y lectura del campo, no un programa con resultados. Se cita como señal, no como evidencia. |

**Vacío ucraniano, explícito:** cero publicaciones indexadas de conectómica de *Drosophila*, FlyWire v783, neuropilos o motivos recíprocos con nulos. El eje que sí aportan es el de la neurona como cómputo temporal (UA-1). Cualquier afirmación sobre «Ucrania y el conectoma de la mosca» que exceda esto sería inventada.

## 8. Comparadores fuera de los tres países que hoy tocan tu premisa de frente

No los pediste, pero omitirlos te dejaría el mapa mintiendo por comisión:

- **Fly-CfC** (Zenodo, 11-nov-2026, doi 10.5281/zenodo.24137243): red CfC **restringida por el conectoma entero** de la mosca (1.683 VPN + 1.961 recurrentes + 1.300 DN, 34.882 sinapsis activas de 7,15 M pares), con teorema de fuga de gradiente cero para congelar topología, 0,45 ms/paso y supervivencia 100 % en slalom 3D. Es **exactamente** el cruce LTC x conectoma x borde que venías reclamando como propio: hay que leerlo antes de escribir «primero».
- **Li et al. 2026** (bioRxiv): modelo de cerebro entero restringido por FlyWire ajustado a calcio espontáneo; encuentra un **núcleo de neuropilos** compacto y un conjunto disperso de hubs inhibitorios con sinapsis recíprocas como necesarios y suficientes. Dialoga directo con tu H_MECANISMO (inhibición recurrente D-X-D) y con el aislamiento por neuropilo.
- **arXiv 2606.17745** (2026): el conectoma larval completo como operador de tasa congelado; **los grados y pesos explican el comportamiento grueso y el cableado exacto explica el ruteo y los modos del cuerpo de hongo**. Es la separación «estadística vs cableado» que vos ya mediste con H_PARES_DATOS y con el nulo estricto, publicada por fuera.
- **An 2026** (bioRxiv): esparsificación que preserva función; con 6 % de aristas sobrevive 79 % de la conducta de alimentación, con un acantilado en k* aprox. 9 sinapsis, y azar/grados/pesos barajados la destruyen. Confirma tu lectura de que **importa cuáles y cuántas**, no el volumen.
- **Wang et al. 2025** (arXiv 2508.16792): FlyWire entero en 12 chips Loihi 2, órdenes de magnitud más rápido y la ventaja crece con la dispersión. Es el techo de hardware contra el que se mide tu «C puro».

## 9. Evidencia cruda (verbatim, recomputable)

Consultas web ejecutadas, en este orden, todas con `detail: brief`:

1. `Drosophila connectome circuit structure function Max Planck Bernstein Center Germany electrophysiology`
2. `Peter Robin Hiesinger self-assembling brain Drosophila synapse development information`
3. `Burtsev reservoir computing spiking neural networks MIPT Russia neuromorphic`
4. `Kazantsev neuromorphic memristive spiking neural network Lobachevsky Nizhny Novgorod astrocyte Gordleeva`
5. `Ukraine neuromorphic spiking neural network reservoir computing computational neuroscience research group`
6. `BrainScaleS analog neuromorphic hardware Heidelberg Mayr Dresden spiking neuromorphic Germany`
7. `Alexander Borst Drosophila T4 T5 motion detection direction selectivity Max Planck Martinsried`
8. `Stefan Rotter reservoir computing network topology dynamics Freiburg Pikovsky synchronization Potsdam`
9. `Vidybida Bogolyubov Institute neuron coincidence detection Ukraine spiking neural network theoretical`
10. `"liquid time-constant" network spiking neuron robot control 2025 2026`
11. `Nekorkin Institute of Applied Physics RAS nonlinear dynamics neuron network oscillatory`
12. `Ukraine neuromorphic computing spiking hardware Kyiv Lviv research 2025 insect brain model`
13. `whole-brain Drosophila connectome model simulation FlyWire 2025 2026 network dynamics Germany`
14. `Hermann Cuntz dendritic structure function Drosophila lobula plate model Frankfurt`

DOIs y rutas devueltos y usados arriba (sin inventar): 10.1007/s00359-019-01375-9; eLife 17421; eLife 29044; 10.1371/journal.pcbi.1000251; 10.1371/journal.pone.0071540; 10.1038/s41586-023-06099-0; 10.1007/s10827-009-0176-0; 10.3389/fncom.2013.00072; 10.3389/fninf.2010.00011; 10.1371/journal.pcbi.1004963; 10.3389/fnetp.2023.1298228; arXiv 2201.11063; arXiv 2401.00473; arXiv 2402.02521; 10.1088/2634-4386/ac3ba6; arXiv 1908.09572; 10.3389/fncel.2021.631485; 10.3390/e25050745; 10.1016/j.chaos.2024.114648; arXiv 2604.15391; 10.3389/fncom.2022.859874; 10.1142/S0129065711002742; 10.1140/epjb/e2008-00360-1; 10.1016/j.biosystems.2022.104739; 10.3390/bdcc10040115; 10.3390/bdcc7020110; 10.5281/zenodo.24137243; arXiv 2508.16792; arXiv 2606.17745.

Lecturas de git con su SHA, ya listadas en §2.

## 10. Archivos generados

- Este archivo: `docs/agents/respuestas/2026-11-29-001-mapa-literatura-ru-ua-de-conectoma-y-liquidas.md`.
- Doc espejo en ClickUp (Space del proyecto), título con el hallazgo, no con el tema.

## 11. NO MEDIDO

- **Cobertura:** ninguna de las tres listas es exhaustiva. Es un barrido de 14 consultas en un índice web general, no una revisión sistemática (sin Scopus/WoS/Google Scholar paginado, sin búsqueda por idioma nativo salvo lo que el índice trajo en ruso y ucraniano). Faltan tesis, congresos locales (Izv. VUZ «Applied Nonlinear Dynamics», Visnyk VNTU completos) y preprint servers regionales.
- **Afiliaciones al día:** Rusia y Ucrania tienen migración científica grande desde 2022; la institución que figura en el paper puede no ser la actual (Burtsev ya está en Londres). Cada entrada se cita por la afiliación del trabajo, no por el domicilio de la persona.
- **Nada de esto se midió contra el repo:** no se re-corrió ningún brazo, no se comparó numéricamente contra LETI, Loihi 2, Fly-CfC ni el operador congelado larval. La frase «es la primera vez que...» sigue **NO MEDIDA** hasta una revisión sistemática.
- **Leads sin leer el texto completo:** Fly-CfC (Zenodo), Li et al. (bioRxiv), arXiv 2606.17745 y An 2026 se citan por resumen. Leer los cuatro completos es el paso siguiente y puede mover la novedad de los Papers 2 y 3.
- **Ucrania:** el vacío declarado vale para lo indexado y accesible; no prueba que no exista trabajo no publicado.
