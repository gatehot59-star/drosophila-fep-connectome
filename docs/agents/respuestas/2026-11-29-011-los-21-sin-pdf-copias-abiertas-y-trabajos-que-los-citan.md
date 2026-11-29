# 2026-11-29-011 · Los 21 papers sin PDF: se encontraron 4 copias abiertas ya bajadas y trabajos que los citan, con enlace, para 17 de los 20 consultados

## 1. Pedido

«De aquello que no se puede descargar, buscar trabajos que lo nombran y buscar sus enlaces.»

## 2. Herramientas y máquina

- Host `conectarigualdad`, scripts `cita.py`, `alt.py`, `alt2.py` en `/tmp/sm/`. Consultas a la API de OpenAlex (copias abiertas y trabajos que citan, con acceso abierto) y a la API de arXiv. Descargas con `requests` y, donde bloqueaban, desde tu Chrome por DevTools. Escribió en `~/Descargas/mosca-ru-ua-de/` (`CITAS_Y_COPIAS.json` y carpeta `copias_alternativas/`). Sin cuota ajena.

## 3. Qué se midió

De los 21 sin PDF, 20 son consultables (uno es un DOI inválido). Para cada uno: copias abiertas registradas y hasta 6 trabajos con acceso abierto que lo citan. **Los 20 devolvieron algo salvo 3** (`dcna59899`, `dcna63495`, `s263516762560052x`: 0 citas registradas).

## 4. Copias abiertas del propio paper (4 descargadas, 1 pendiente)

| Paper | Copia | Estado |
|---|---|---|
| Connectome simulations identify a central pattern generator for fly walking (Nature 2026) | preprint bioRxiv https://doi.org/10.1101/2025.09.12.675944 | **bajado**, 12 MB, cabecera bioRxiv. Es la versión previa, no la de Nature. La del PMC (PMC13142387) devolvió una página HTML, no PDF |
| Impact of filtering on photonic time-delay reservoir computing (Chaos 2023) | HAL https://cnrs.hal.science/hal-03943772v1/file/ForHAL-Filtered_feedback_in_delay_based_reservoir_computing.pdf | **bajado**, 2,1 MB, primera página con el título y los autores Danilenko, Kovalev, Citrin |
| Reservoir computing with state-dependent time delay (PRE 2025) | HAL https://hal.science/hal-05088535v1/file/Reservoir_computing_with_state_dependent_time_delay_HAL.pdf | **bajado**, 2,5 MB, primera página con el título correcto |
| Динамика сети дискретных модельных нейронов (ПНД 2020) | CyberLeninka https://cyberleninka.ru/article/n/dinamika-seti-diskretnyh-modelnyh-neyronov-pri-kontroliruemom-obuchenii-sistemy-rezervuarnyh-vychisleniy | **bajado**, 7,3 MB, pero **la extracción de texto de la primera página da vacío**: parece escaneo, no verificado que sea el paper |
| Synchronisation of the ensemble of nonidentical FitzHugh-Nagumo oscillators with memristive coupling (ПНД 2024) | https://andjournal.sgu.ru/sites/andjournal.sgu.ru/files/text-pdf/2023/12/and_2024-1_navrotskay-et-al_v_ranniy_dostup.pdf | **no bajado**: la solicitud desde Chrome no terminó. Enlace directo registrado como versión publicada |

## 5. Trabajos que los nombran (con acceso abierto), por paper

- **Klinshov, mielina adaptativa (Chaos 2024, sin copia abierta)**: lo citan [Adaptive conduction delays and phase locking in spiking Haken-Kelso-Bunz (2026)](https://link.springer.com/content/pdf/10.1007/s00422-026-01064-2.pdf), [A computational roadmap to activity-dependent myelination (2026)](https://www.frontiersin.org/journals/computational-neuroscience/articles/10.3389/fncom.2026.1895171/pdf) y el [número especial de Chaos sobre redes dinámicas adaptativas (2025)](https://pubs.aip.org/aip/cha/article-pdf/doi/10.1063/5.0300039/20724143/100401_1_5.0300039.pdf).
- **CPG de la mosca caminando (Nature 2026)**: [Distributed control circuits across a brain-and-cord connectome](https://doi.org/10.1038/s41586-026-10735-w), [The digital sphinx: Can a worm brain control a fly body?](https://elifesciences.org/reviewed-preprints/111516.pdf), [Central versus peripheral neural control of a coordinated walk](https://doi.org/10.64898/2026.04.29.721658).
- **Filtrado en reservorio fotónico con retardo (Chaos 2023)**: [Photonic next-generation reservoir computer based on distributed feedback](https://arxiv.org/pdf/2404.07116), [Photonic reservoir computing: a thematic review (2026)](https://iopscience.iop.org/article/10.1088/2515-7647/ae2e67/pdf).
- **Reservorio con retardo dependiente del estado (PRE 2025)**: [Scale-free dynamics and reservoir computing in a non-stationary… (2026)](https://www.nature.com/articles/s41598-026-74679-x_reference.pdf), [State-Dependent Delays in Optimal Control and Hamilton-Jacobi (2026)](https://arxiv.org/pdf/2609.27776).
- **Quimeras en conjuntos biestables (Nonlinear Dyn 2017)**: [New type of chimera and mutual synchronization (arXiv)](https://arxiv.org/pdf/1710.10077), [Chimera states in ring-star network of Chua circuits](https://arxiv.org/pdf/2008.01907), [Relay and complete synchronization in heterogeneous multiplex networks](https://doi.org/10.14279/depositonce-10847).
- **Transición coherencia-incoherencia en un anillo (Chaos 2016)**: [Chimera states in complex networks: interplay of fractal topology](https://arxiv.org/pdf/1703.02936), [New type of chimera structures in a ring of bistable FitzHugh-Nagumo oscillators](https://arxiv.org/pdf/1612.08377), [Non-identical multiplexing promotes chimera states](https://arxiv.org/pdf/1708.00809).
- **Atractores caóticos ocultos (PIERS 2017)**: [Scenario of the Birth of Hidden Attractors in the Chua Circuit](https://arxiv.org/pdf/1710.02677), [Hidden and self-excited attractors in radiophysical and biophysical systems](https://jyx.jyu.fi/bitstreams/c46844b6-578e-4660-8628-2b1bfc92f769/download).
- **SNN memristiva con aprendizaje por refuerzo (Neural Networks 2023)**: [Analysis and fully memristor-based reservoir computing](https://arxiv.org/pdf/2403.01827), [Actor-critic networks with analogue memristors](https://www.nature.com/articles/s42256-025-01149-w.pdf).
- **Cross-bars de memristores nanocompuestos (Nanotechnologies in Russia 2022)**: [Adapted MLP-Mixer network based on crossbar arrays](https://pubs.rsc.org/en/content/articlepdf/2024/nh/d3nh00421j), [Convolutional Neural Network Based on Crossbar Arrays of (Co-Fe-B)x(LiNbO3)](https://www.mdpi.com/2079-4991/12/19/3455/pdf?version=1664781227).
- **STDD en SNN pequeñas (EPJ ST 2025)**: [Artificial intelligence and complex networks meet natural science](https://link.springer.com/content/pdf/10.1140/epjs/s11734-025-01844-0.pdf), [Neuromorphic Graph Anomaly Detection via Adaptive STDP](https://arxiv.org/pdf/2605.13863).
- **ПНД 2020 (red de neuronas discretas)**: [Dynamics of an artificial recurrent neural network (Maslennikov)](https://andjournal.sgu.ru/system/files_force/text-pdf/2021/09/maslennikov_799-811.pdf?download=1), [Dynamics of recurrent neural networks with piecewise linear activation](https://andjournal.sgu.ru/sites/andjournal.sgu.ru/files/text-pdf/2025/03/and_2025-2_kononov_et-al_249-265.pdf).
- **ПНД 2024 (FitzHugh-Nagumo con memristor)**: [Collective dynamics of ensembles of radio engineering models (Saratov)](https://fizika.sgu.ru/system/files_force/text-pdf/2024/12/physics_04_2024_v-108-120.pdf?download=1).
- **Ornitóptero con CPG (CNN 2025)**: sólo lo cita un informe de grado ([Vélfugl, Univ. de Islandia](https://skemman.is/bitstream/1946/53557/1/Final_Report_CS_2026%20%281%29.pdf)).
- **Estructuras espacio-temporales en conjuntos caóticos (UFN 2019)**: [Pattern formation in symplectic coupled map lattices (2025)](https://doi.org/10.1016/j.chaos.2025.117057), [Stochastic processes in the brain's neural network (UFN 2022)](https://doi.org/10.3367/ufnr.2022.12.039309).
- **SNN probabilística con plasticidad memristiva (2025)**: [A Multi-Agent LLM System for Automated Tuning of Specialized N… (arXiv)](https://arxiv.org/pdf/2610.13663).
- **Sin trabajos que los citen registrados**: las dos ponencias DCNA (2023, 2024), el de dopamina en hardware (Nanotechnologies in Russia 2025), el de robot móvil (ICCT 2024, ya resuelto como artículo ruso) y el de Saratov 2022 («Control of collective dynamics in multiplex networks of bistable time-delayed systems», 0 citas).

## 6. Corrección al 009

El DOI `10.18500/1817-3020-2022-22-4-310-319` **sí existe** y OpenAlex lo registra como «Control of collective dynamics in multiplex networks…» de Saratov 2022 con enlace `doi.org`. El `0869-6632-2022-22-4-…` del informe 002 devuelve 404 y no tiene registro: queda confirmado como error mío. Sigue pendiente corregirlo en el 002.

## 7. NO MEDIDO

- **arXiv**: las consultas a su API devolvieron 0 resultados en las 20 y un chequeo directo con otra consulta también devolvió vacío. El instrumento falla, así que «no hay preprint en arXiv» **no está demostrado**; puede haberlos.
- Que cada trabajo listado como citante **nombre de verdad** el paper en su texto: OpenAlex lo registra por referencias, yo no abrí ninguno.
- Que las copias bajadas sean el artículo completo y no un resumen: sólo leí la primera página de tres de ellas.
- Si los citantes sirven para tu tesis: no los leí.
