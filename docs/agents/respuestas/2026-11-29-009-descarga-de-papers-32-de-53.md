# 2026-11-29-009 · Descarga de los papers de los tres barridos: 32 de 53 bajaron en PDF a tu portátil; 21 no, por muro de pago, DOI roto o revista rusa sin salida

## 1. Pedido

«Bajá todo.» Descargar los papers citados en los informes 001, 002 y 003 (Rusia, Ucrania, Alemania).

## 2. Herramientas y máquina

- **Host** (`conectarigualdad`, Debian 4.19) vía gateway, carpeta `~/Descargas/mosca-ru-ua-de/` (137 MB, 32 PDF). **Los PDF no están en git ni en ClickUp**: son de terceros y quedan sólo en tu portátil.
- Pasada 1: API de Unpaywall + Zenodo (21 PDF). Pasada 2: OpenAlex y arXiv. Pasada 3: etiqueta `citation_pdf_url` de cada página. Pasada 4: MDPI y OA restantes con `fetch` dentro de tu Chrome (puerto 9225).
- Criterio de validez: el archivo empieza con `%PDF`. **No abrí los PDF para confirmar que el contenido sea el paper citado**; el título viene de Unpaywall/OpenAlex por DOI.

## 3. Bajaron (32)

| DOI | Título | Bytes | sha256 (12) |
|---|---|---|---|
| 10.1007/s00359-019-01375-9 | How fly neurons compute the direction of visual motion | 8599229 | 9014bc820e9d |
| 10.1007/s10827-009-0176-0 | Functional identification of biological neural networks using reservoir adaptation | 1217671 | 4e23361fd1f1 |
| 10.1016/j.biosystems.2022.104739 | From chaos to clock in recurrent neural net. Case study | 660832 | 022df0ed34b7 |
| 10.1016/j.chaos.2024.114648 | Astrocyte control bursting mode of spiking neuron network with memristor-implemented plasticity | 1393445 | a56bb3082db4 |
| 10.1016/j.physleta.2017.02.034 | New type of chimera structures in a ring of bistable FitzHugh-Nagumo oscillators | 6430093 | 0d36d49434d9 |
| 10.1038/s41586-023-06099-0 | Gap junctions desynchronize a neural circuit to stabilize insect flight | 14736012 | 06b91b773f1d |
| 10.1063/1.5009375 | New type of chimera and mutual synchronization of spatiotemporal structures | 1417385 | 083758054440 |
| 10.1088/1367-2630/acfd4f | Traveling spiral wave chimeras in coupled oscillator systems | 4325070 | 3cabf71fac07 |
| 10.1088/2634-4386/ac3ba6 | A neuromorphic model of olfactory processing and sparse coding | 9043459 | af64f88e1842 |
| 10.1103/PhysRevLett.116.114101 | Tweezers for Chimeras in Small Networks | 10128720 | 3457c8d6fa8d |
| 10.1140/epjb/e2008-00360-1 | Output stream of binding neuron with instantaneous feedback | 171815 | 54f5facad7ca |
| 10.1140/epjst/e2020-900279-x | Spiral wave chimeras for coupled oscillators with inertia | 6787581 | 90bada6e2a66 |
| 10.1142/S0129065711002742 | Testing of information condensation in a model reverberating spiking neural network | 262286 | 42c225b2a440 |
| 10.1142/S0218127414400148 | Cascades of Multiheaded Chimera States for Coupled Phase Oscillators | 8586558 | d5ceb9dbd044 |
| 10.1371/journal.pcbi.1000251 | The Morphological Identity of Insect Dendrites | 948674 | 428438d3602e |
| 10.1371/journal.pcbi.1004963 | Interplay between Graph Topology and Correlations of Third Order in Spiking Neuronal Networks | 1387060 | 2da431a0cff0 |
| 10.1371/journal.pone.0071540 | Preserving Neural Function under Extreme Scaling | 1397938 | 2cb104ac1029 |
| 10.24412/2712-8849-2023-1067-499-513 | Aplicaciones de las redes neuronales pulsantes en ramas de la economia | 3447015 | d5d603c3c250 |
| 10.3389/fams.2018.00067 | Control of Chimera States in Multilayer Networks | 2325077 | 9919a185e932 |
| 10.3389/fncel.2021.631485 | Modeling Working Memory in a Spiking Neuron Network Accompanied by Astrocytes | 4009543 | 5454a43fd519 |
| 10.3389/fncom.2013.00072 | The relevance of network micro-structure for neural dynamics | 3049837 | 647add9c76d7 |
| 10.3389/fncom.2022.859874 | Toward Reflective Spiking Neural Networks Exploiting Memristive Devices | 8278609 | 72c9dc304ec2 |
| 10.3389/fnetp.2023.1298228 | Inferring connectivity of an oscillatory network via the phase dynamics reconstruction | 853357 | 59635dda97c2 |
| 10.3389/fninf.2010.00011 | Extending stability through hierarchical clusters in Echo State Networks | 5314528 | b1940cc37b21 |
| 10.3390/bdcc10040115 | Experimental Validation and Reservoir Computing Capability of Spiking Neural Networks | 7021642 | 891fc1902aa8 |
| 10.3390/bdcc7020110 | Comparing Reservoir Artificial and Spiking Neural Networks in Machine Learning | 8654515 | 36b04dedac3b |
| 10.3390/bdcc8030022 | Comparison of Bagging and Sparsity Methods for Connectivity Reduction in Spiking Neural Networks | 1228723 | a1e3c19820c5 |
| 10.3390/e25050745 | Information Encoding in Bursting Spiking Neural Network Modulated by Astrocytes | 4597450 | bb23b8d53f6a |
| 10.3390/electronics14244965 | Neurosynaptic Core Prototype for Memristor Crossbar Arrays Diagnostics | 14111575 | e278ff58aa79 |
| 10.3390/math9243237 | Modeling the Dynamics of Spiking Networks with Memristor-Based STDP | 340865 | c9bf883222ba |
| 10.3390/photonics12121236 | State Space Expansion with Nonlinear Transformation and Upsampling in Photonic Reservoir Computing | 743462 | 59cd10df29dd |
| 10.5281/zenodo.24137243 | Fly-CfC: Connectome-Constrained Closed-Form Continuous-Time Neural Networks | 1291192 | eb6a752bcf38 |

## 4. No bajaron (21)

| Estado | DOI | Título |
|---|---|---|
| NO_OA | 10.1007/s11071-017-3805-6 | Chimera states in ensembles of bistable elements with regular and chaotic dynamics |
| NO_OA | 10.1016/j.neunet.2023.07.031 | Memristor-based spiking neural network with online reinforcement learning |
| OA_PERO_NO_PDF | 10.1038/s41586-026-11195-y | Connectome simulations identify a central pattern generator for fly walking |
| NO_OA | 10.1063/1.4962647 | Correlation analysis of the coherence-incoherence transition in a ring |
| OA_PERO_NO_PDF | 10.1063/5.0127661 | Impact of filtering on photonic time-delay reservoir computing |
| NO_OA | 10.1063/5.0193265 | Adaptive myelination causes slow oscillations in recurrent neural loops |
| OA_PERO_NO_PDF | 10.1103/PhysRevE.111.035313 | Reservoir computing with state-dependent time delay |
| NO_OA | 10.1109/cnn67635.2025.11177478 | CPG-based neural control for a flapping-wing ornithopter |
| NO_OA | 10.1109/dcna59899.2023.10290453 | Synchronization in a Network of Neuronlike Oscillators with Memristive coupling |
| NO_OA | 10.1109/dcna63495.2024.10718596 | Intermittent synchronization in a population of neurons with adaptive myelination |
| NO_OA | 10.1109/piers.2017.8262292 | Synchronization of hidden chaotic attractors |
| NO_OA | 10.1134/s2635167622010050 | Arrays of Nanocomposite Crossbar Memristors |
| NO_OA | 10.1134/s263516762560052x | Modeling of Hardware Dopamine-Like Learning in a Spiking Neural Network |
| NO_OA | 10.1140/epjs/s11734-025-01512-3 | Spike-timing dependent plasticity learning of small spiking neural networks |
| OA_SIN_PDF_DIRECTO | 10.18500/0869-6632-003085 | Synchronisation of the ensemble of nonidentical FitzHugh-Nagumo oscillators with memristive coupling (PND 2024) |
| OA_SIN_PDF_DIRECTO | 10.18500/0869-6632-2020-28-1-77-89 | Dinamica seti diskretnykh modelnykh neyronov (PND 2020) |
| ERROR | 10.18500/0869-6632-2022-22-4-310-319 | DOI sin título en Unpaywall y 404 en doi.org |
| OA_SIN_PDF_DIRECTO | 10.18500/1817-3020-2022-22-4-310-319 | Control of collective dynamics in multiplex networks of bistable time-delayed systems |
| ERROR | 10.25728/icct.2024.042 | Razrabotka samoobuchayushcheysya sistemy upravleniya mobilnym robotom |
| NO_OA | 10.3103/s002713492570300x | Probabilistic Spiking Neural Network with Correlation-Based Memristive plasticity |
| NO_OA | 10.3367/UFNe.2019.01.038518 | Spatio-temporal structures in ensembles of coupled chaotic systems |

`NO_OA`: sin copia abierta localizada (13 casos). `OA_PERO_NO_PDF`: figura abierta pero no hubo PDF directo. `OA_SIN_PDF_DIRECTO`: página sin enlace a PDF accesible.

## 5. Hallazgo para revisar en el informe 002

`10.18500/0869-6632-2022-22-4-310-319` devuelve **404 en doi.org** y Unpaywall no lo conoce, mientras que `10.18500/1817-3020-2022-22-4-310-319` sí trae título en Unpaywall. Los dos aparecen en mis informes: uno es casi seguro un error mío de tipeo. No verifiqué cuál es el correcto de punta a punta (el segundo tampoco abrió en el navegador), así que **hay que revisarlo en el 002 antes de citarlo**.

## 6. NO MEDIDO

- Que cada PDF contenga el paper citado (sólo verifiqué cabecera `%PDF`).
- Si lo bajado desde tu Chrome (`s00359`, `s10827`, MDPI) era de acceso abierto o entró por tu sesión.
- Licencia de redistribución de cada uno.
- Los 13 `NO_OA`: sólo por eLibrary, la editorial o los autores (tres correos enviados hoy).
