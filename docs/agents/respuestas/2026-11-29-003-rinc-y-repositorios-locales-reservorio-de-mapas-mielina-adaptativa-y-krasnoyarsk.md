# 2026-11-29-003 · Barrido ruso en repositorios locales: aparece el reservorio de neuronas-mapa de Nekorkin, la mielina adaptativa como constante de tiempo computacional, y una escuela entera (Krasnoyarsk) que el mapa no tenía

## 1. Pedido

«Ampliá el barrido ruso en РИНЦ y repositorios locales.» Cerrar el sesgo que la devolución al 002 todavía dejaba abierto: literatura rusa indexada en РИНЦ y publicada en repositorios locales (КиберЛенинка, Известия вузов ПНД, Письма в ЖТФ, actas del seminario de Krasnoyarsk, registro de proyectos РНФ), sin inventar citas.

## 2. Herramientas y máquina

- **Máquina:** ninguna corrida. Lectura y búsqueda.
- **Lo que NO se pudo hacer:** **eLibrary.ru / РИНЦ requiere cuenta institucional**; no se pudo consultar el índice directamente ni paginar por autor o por rúbrica. Tampoco hay acceso a Scopus, WoS ni РИНЦ-API en este entorno. Eso se declara como límite, no se disimula.
- **Sustitutos usados, que es donde vive el texto completo ruso:** `cyberleninka.ru` (КиберЛенинка, que indexa revistas con código **EDN** de РИНЦ; por ejemplo `EDN: TQNUKG`), `andjournal.sgu.ru` (Известия вузов «Прикладная нелинейная динамика», con EDN), `journals.ioffe.ru` (Письма в ЖТФ), `journals.rcsi.science` (Russian Microelectronics, Technical Physics Letters), `spsl.nsc.ru/FullText` (actas completas del seminario de Krasnoyarsk), `rscf.ru/project/` (registro público de proyectos РНФ), `person.unn.ru`, `vestnik.utmn.ru`, `fizika.sgu.ru`, `lib.physcon.ru`.
- **Búsqueda:** 6 consultas nuevas, **5 de ellas íntegramente en ruso**, sin apellidos en 3 de las 6 (§5).
- **Escritura:** este archivo + página nueva bajo el Doc del mapa.

## 3. Qué se midió

Nada experimental. **Verificación de existencia y afiliación** de 8 entradas nuevas más una capa secundaria, todas con DOI, EDN o número de proyecto РНФ. Y una conclusión fuerte que sí es un hallazgo: **el reservorio con neuronas-mapa de Nekorkin (2020) es un antecedente ruso directo de «la estructura computa sin integrar»**, y nadie en el mapa lo tenía.

## 4. Lo nuevo, por eje

### 4.1 El hallazgo: reservorio hecho con neuronas de mapa

| # | Institución / autores / trabajo | Tipo | Conexión con la premisa |
|---|---|---|---|
| RU-14 | **Institute of Applied Physics RAS (Nizhny Nóvgorod)** · M. M. Pugavko, O. V. Maslennikov, V. I. Nekorkin · *Dinámica de una red de neuronas modelo discretas bajo aprendizaje controlado de un sistema de computación de reservorio* (Изв. вузов. ПНД, 2020, t. 28, vyp. 1, pp. 77-89; doi 10.18500/0869-6632-2020-28-1-77-89) | **Directa** | Reservorio cuya unidad es el **neurón de mapa de Kurbatov-Nekorkin**: un mapa puntual, sin integración numérica. Con FORCE entrenan sólo la salida, y **la red pasa de desorden espacio-temporal a clusters regulares de actividad de espigas** durante el aprendizaje, con coeficientes de acople óptimos que minimizan el error. Es tu eje (b) resuelto por otros y publicado hace seis años: la dinámica útil emerge de la red de unidades con su propia dinámica, no de pesos entrenados en la capa oculta. **Es el antecedente ruso que le faltaba al estado del arte de SparseLTC.** |

### 4.2 La constante de tiempo como estructura física

| # | Institución / autores / trabajo | Tipo | Conexión con la premisa |
|---|---|---|---|
| RU-15 | **IAP RAS + HSE** · V. V. Klinshov, V. I. Nekorkin (con A. Zlobin) · *Adaptive myelination causes slow oscillations in recurrent neural loops* (Chaos 34, 033101, 2024; doi 10.1063/5.0193265); *Intermittent synchronization in a population of neurons with adaptive myelination* (DCNA 2024; doi 10.1109/dcna63495.2024.10718596) | **Directa (central)** | La mielinización dependiente de actividad **cambia el retardo axonal**, y con retardo plástico aparece una **oscilación lenta que es imposible con retardo fijo**. Traducido: la constante de tiempo no es un hiperparámetro, es un estado del sistema, y produce regímenes que no existen sin ella. Es la mejor formalización rusa de tu premisa en su versión más fuerte, y además es una advertencia: tu modelo con tau fija **no puede** reproducir ese régimen por construcción. |
| RU-16 | **IAP RAS** · V. I. Nekorkin, investigador principal · proyecto РНФ **24-12-00245**, «Redes dinámicas coevolutivas: teoría y aplicaciones». Resultado 2024: red oscilatoria con **acoples simplécticos plásticos de alto orden**; en red homogénea aparecen regímenes de clúster mono y multifrecuencia **y estados quiméricos** según la regla de plasticidad | **Directa (conceptual)** | Estructura de orden superior (símplices) más plasticidad de la estructura: la heterogeneidad funcional sale del motivo, no de los pesos de una capa densa. Es el puente formal entre la escuela de quimeras de RU-5 y tu pregunta por los motivos recíprocos. |

### 4.3 La línea financiada de Saratov en SNN

| # | Institución / autores / trabajo | Tipo | Conexión |
|---|---|---|---|
| RU-17 | **Saratov State University** · proyecto РНФ **23-12-00103** (investigadora principal: T. E. Vadivasova), «Dinámica no lineal de redes neuronales de espigas complejas...»: palabras clave incluyen **hiperredes, redes funcionales, neurona especializada, experimento radiofísico**; proyecto РНФ **21-72-00142** (investigador principal: O. V. Maslennikov), «Redes neuronales de espigas funcionales: dinámica no lineal y aprendizaje automático»; proyecto СГУ 2025 sobre impulsos potentes y dinámica de redes | **Directa (agenda)** | Confirma que la línea de Saratov no es sólo quimeras: tienen financiamiento activo para SNN, hiperredes y redes funcionales, con experimento radiofísico. Es el «quién está financiado» que faltaba para juzgar solidez. |

### 4.4 Krasnoyarsk: la escuela que el mapa no tenía

| # | Institución / autores / trabajo | Tipo | Conexión |
|---|---|---|---|
| RU-18 | **Institute of Computational Modelling SB RAS (Krasnoyarsk) + SibFU + CNII RTK (San Petersburgo)** · seminario anual **«Neuroinformática, sus aplicaciones y análisis de datos»** (actas completas 2021-2024 en `spsl.nsc.ru/FullText/KONFE/`), con trabajos de: **A. V. Bakhshiev, F. V. Gundelakh** (reproducción de trayectorias de robot con red neuronal de espigas jerárquica); **A. M. Korsakov** y col. (modelo segmentado de neurona de espigas **CSNM**, implementado en amplificadores operacionales y en **FPGA**); **A. V. Boyko, T. T. Isakov** (clasificación con CSNM en FPGA); **D. I. Antonov, S. V. Sukhov** (regularización de pesos en SNN); **B. B. Batuev, S. V. Sukhov** (predicción de secuencias con SNN); **L. A. Astapova** (modelo segmentado en clasificación de patrones de impulsos) | **Directa (neurona nativa de hardware y control)** | Escuela propia, con actas anuales, que construye una **neurona segmentada pensada para silicio** y la usa para reproducir trayectorias de robot. Su lógica es la tuya al revés pero complementaria: en vez de simular la mosca en Python, diseñan el modelo de neurona para que **quepa y compute en hardware**. Y opera en la intersección que te importa: estructura interna de la neurona más control. |
| RU-19 | **LETI (San Petersburgo)** · V. S. Kholkin, V. A. Pchelko, V. L. Klenin, T. I. Karimov, E. E. Kopets · *Implementación e investigación de un computador de reservorio basado en el modelo hardware de una neurona de impulsos de tres elementos* (КиберЛенинка) | **Directa (hardware)** | Detalle del reservorio LSM que el 002 citó de refilón: **7.480 neuronas y ~254.000 conexiones** con **topología generada por algoritmo biológicamente motivado**, neurona de tres elementos (memristor volátil + diodo túnel + condensador), **93 % en MNIST**, un orden de magnitud más rápido y 3-4 órdenes más eficiente que los análogos. Es el número concreto contra el que se mide cualquier «reservorio barato». Además, LETI anunció en 2025 un «neurón artificial» de cinco elementos para interfaces cerebro-computadora. |

### 4.5 Capa aplicada en КиберЛенинка: SNN rusa en robótica

| # | Autores / trabajo | Tipo | Conexión |
|---|---|---|---|
| RU-20 | **A. I. Kobrin, V. A. Aleksandrov, O. Yu. Sinyavskiy** (polígono de pruebas más controlador de espigas para robot móvil, 2011); **O. Yu. Sinyavskiy, A. I. Kobrin** (aprendizaje por refuerzo de una SNN que controla un agente, con leyes de pesos «cercanas a la plasticidad sináptica real» y **reducción modulada de la entropía de información del neurón**); **T. T. Isakov** (descomposición de SNN para implementación hardware de navegación neuromórfica de un robot con obstáculos dinámicos); **E. S. Gorina, N. M. Ershov** (2026: planificación descentralizada de trayectorias multiagente con **reservorio** y actualización online sólo de la capa de salida); **I. V. Ushakov, M. A. Mishchenko, V. V. Matrosov** (2024: SNN con plasticidad de largo plazo que aprende a detener un robot antes del obstáculo) | **Directa (aplicada)** | Ojo con Sinyavskiy: escriben explícitamente que la información de objetivo «puede estar incorporada en la red antes de funcionar, **copiando estructuras de redes neuronales de organismos vivos**». Es tu premisa, en ruso, publicada hace más de una década, y con un criterio de aprendizaje que no es backprop sino minimización de entropía. |

### 4.6 Capa secundaria rusa sobre la «mosca digitalizada»

| # | Fuente | Tipo | Conexión |
|---|---|---|---|
| RU-21 | Cobertura y reseñas en ruso de los trabajos de conectoma de la mosca: `cta.ru` (2026-11-23), «Компьютерра» (2026-03-11), `habr.com` sobre el proyecto **DOOMFLY** (2026-09-08, que **declara resultados negativos**: no logró aprendizaje visual ni de condicionamiento), y una **reseña de D. M. Kazachkin (Yadro, 15-sep-2026)** que separa tres niveles: conectoma / modelo de actividad / modelo de conducta | **Indirecta (divulgación y reseña)** | Sirve para una cosa concreta: **en ruso existe el discurso de «la mosca digital», pero no la investigación primaria**. La reseña de Yadro llega a la misma distinción de tres niveles que vos usás (estructura, actividad, conducta) y es útil como referencia en ruso para lectores locales. DOOMFLY es además un dato honesto: el conectoma entero sin dinámica calibrada no aprende. |

### 4.7 Comparador no ruso que apareció por este barrido y hay que leer

- **Pugliese et al., *Connectome simulations identify a central pattern generator for fly walking* (Nature, 2026, doi 10.1038/s41586-026-11195-y).** Simulaciones del conectoma del cordón ventral identifican DNg100 como el mayor conductor de actividad rítmica, y el podado aísla un **CPG mínimo de tres interneuronas, necesario y suficiente en cuatro conectomas**, con predicción confirmada por optogenética (DNb08). Es el mejor soporte externo que existe hoy para «la estructura computa» y, a la vez, un antecedente directo del CPG del ornitóptero de MIPT (RU-12). No es ruso: entra como comparador, marcado.

## 5. Evidencia cruda (verbatim, recomputable)

Consultas nuevas, todas con `detail: brief`:

1. `спайковые нейронные сети резервуарные вычисления робототехника КиберЛенинка`
2. `нейроморфные вычисления мемристор спайковая сеть пластичность 2024 2025 Россия`
3. `коннектом дрозофилы нейропили нейронная сеть модель движения насекомого Россия`
4. `динамика нейронных сетей синхронизация мемристивные связи Некоркин Клиньшов 2024`
5. `Красноярск Новосибирск нейродинамика спайковые нейронные сети Институт вычислительного моделирования`
6. `Klinshov Nekorkin adaptive myelination slow oscillations recurrent neural loops Chaos 2024`

Identificadores devueltos y usados, ninguno inventado: doi 10.18500/0869-6632-2020-28-1-77-89; doi 10.1063/5.0193265; doi 10.1109/dcna63495.2024.10718596; РНФ 24-12-00245; РНФ 23-12-00103; РНФ 21-72-00142; doi 10.18500/0869-6632-003085 (EDN TQNUKG); doi 10.18500/0869-6632-2022-22-4-310-319; doi 10.1109/dcna59899.2023.10290453; doi 10.25728/icct.2024.042; doi 10.24412/2712-8849-2023-1067-499-513; doi 10.1038/s41586-026-11195-y; actas NEU-2023 y NEU-2024 en `spsl.nsc.ru`; proyecto СГУ 2025 (nota de prensa del 21-ene-2025); 10.3390/bdcc10040115; 10.1109/cnn67635.2025.11177478.

## 6. Qué cambia y qué no

**Cambia, y bastante.** Aparecen tres cosas que el mapa no tenía y que tocan la premisa de frente: (i) un **reservorio con neuronas de mapa** que muestra cómo la red pasa de desorden a clusters regulares con sólo entrenar la salida (RU-14), que es el antecedente ruso exacto del eje SparseLTC/reservorio; (ii) la **mielina adaptativa** (RU-15), que convierte la constante de tiempo en variable de estado y produce un régimen que ningún modelo de tau fija puede dar; (iii) una **escuela de Krasnoyarsk** con neurona segmentada nativa de FPGA y reproducción de trayectorias de robot (RU-18), más la capa aplicada de КиберЛенинка (RU-20).

**No cambia.** Sigue sin haber ni un grupo ruso (ni ucraniano) que modele el conectoma de *Drosophila*, ni neuropilos, ni reciprocidad medida contra nulos. La «mosca digitalizada» en ruso es divulgación, no investigación primaria. Y sigue en pie que nadie compara el cableado real contra su propio plano con los mismos sensores.

**Consecuencia para tu escritura:** RU-14 y RU-15 hay que citarlos en la introducción del Paper 2, no en la discusión. Establecen que «la dinámica útil emerge de la estructura» y que «tau es estado, no parámetro» ya tienen prior art ruso con nombre y DOI, y que tu aporte tiene que ubicarse **después** de esos dos, no antes. RU-15 además te obliga a una línea de limitación explícita: tu modelo con tau fija no reproduce la oscilación lenta por mielina, y decirlo te blinda.

## 7. Archivos generados

- Este archivo: `docs/agents/respuestas/2026-11-29-003-rinc-y-repositorios-locales-reservorio-de-mapas-mielina-adaptativa-y-krasnoyarsk.md`.
- Página nueva bajo el Doc del mapa (mismo documento).

## 8. NO MEDIDO

- **РИНЦ / eLibrary no se pudo consultar**: requiere cuenta y no hay acceso desde este entorno. Lo cubierto es КиберЛенинка (revistas con EDN), ПНД, ЖТФ, RCSI y las actas de Krasnoyarsk; **no** es el universo РИНЦ. Un barrido real por eLibrary con cuenta sigue pendiente y lo tiene que hacer alguien con acceso.
- **Actas de seminario no son revisadas por pares.** RU-18 se cita como actas, no como artículo indexado.
- **Todo leído por resumen**, salvo títulos, revistas y números de proyecto. No leí el texto completo de RU-14 ni de RU-15.
- **Nada se re-midió** contra el repo. La comparación «reservorio de mapas vs SparseLTC» es una idea de lectura, no un experimento.
- **Sesgo residual:** siguen faltando Novosibirsk (Instituto de Biofísica, matemática aplicada), Ekaterimburgo, Rostov y todo lo publicado sólo en ruso sin DOI. Y siguen faltando tesis.
