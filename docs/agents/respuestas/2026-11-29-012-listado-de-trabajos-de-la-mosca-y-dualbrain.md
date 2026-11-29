# 2026-11-29-012 · Listado de tus trabajos de la mosca y de DualBrain: diez líneas, de los tres papers a la literatura de esta semana

Pedido: «haz un listado de todos mis trabajos relacionados con la mosca y dualbrain». Herramientas: lectura de git (índice del conectoma del 19-oct, carpetas de respuestas de los dos repos, README de dualbrain); no corrió nada ni gastó cuota ajena.

## Tus trabajos de la mosca y de DualBrain, por línea (al 29-nov-2026)

Fuente: dos repos en git (`drosophila-fep-connectome` y `dualbrain`), cada respuesta es un archivo con evidencia. Los títulos son los de tus propias entregas; no releí cada archivo para este listado. Las respuestas anteriores al 19-oct salen del índice generado ese día; las del 1 al 7 de noviembre las describo sólo por el nombre del archivo, sin abrirlas. Hay además unas 78 respuestas que viven sólo en ramas, no en main.

Carpetas completas: [conectoma](https://github.com/gatehot59-star/drosophila-fep-connectome/tree/main/docs/agents/respuestas) · [dualbrain](https://github.com/gatehot59-star/dualbrain/tree/main/docs/agents/respuestas)

## 1. Los tres papers

- **Paper 1**: v1.0 y v2 en Zenodo. Concept DOI 10.5281/zenodo.19136947 (hoy resuelve a la v2). La respuesta 2026-10-14-035 cita la v2 como 10.5281/zenodo.23393412; no verifiqué hoy esa segunda referencia. Erratum y correcciones: 2026-08-24-042, -046, -059; 2026-10-12-007; 2026-10-13-012 y -014.
- **Paper 2**: esqueleto en 2026-10-14-005 (cinco resultados medidos, dos huecos para H_CONSENSO y H_TAU); alcance en -006. La 035 dice que quedó viejo en tres apuestas tras H_RIVAL.
- **Paper 3**: esqueleto en 2026-10-14-019; en la -044 la pregunta ya la había respondido BANC y lo propio que queda es el nulo.
- En criollo, de qué trata cada uno: 2026-10-14-007.

## 2. Conectoma de la mosca: anatomía, nulos y reciprocidad

- Null de grado a 2 saltos y null anatómico (08-24-061, -062; luego en rama la 063 a 071, con LC6 a GF y `sel_post` como mejor resultado del expediente).
- Pivote de reciprocidad y comparación con Lin y BANC (Nature, jun-2026): 08-24-052, -053, -054, -057, -058.
- Qué salida controla cada clase, nulo por permutación, nulo regional y correcciones múltiples: 10-10-004 a 10-10-009.
- Tabla 7 reconstruida: 10-10-002. Catálogo de circuitos en FlyWire: 10-12-002.
- H4 (actividad neural y conducta, datos Aymanns): cierre 10-02-002; trials, generalización y estabilidad 10-02-005 a 013; el resto en rama.

## 3. Dinámica líquida: motor complejo, SparseLTC y la mosca entera

- Motor complejo, padre e hijo con SparseLTC, y su corrección a "instrumento, no hallazgo": 08-23-001; 08-24-027, -028, -029.
- Escape en lazo cerrado y la τ líquida: 10-11-009 a 10-11-016 (la líquida entrenada paga en el escape; la ventaja de la diagonal era de parámetros; la plena aguanta el control).
- Mosca entera con SparseLTC contra Shiu y Lappalainen: 10-14-045 a 10-14-056 (el conjunto pasa, MN9 queda sin decidir; el LIF de Shiu no llega a MN9 en ningún barajado).
- Cerebro entero en Kaggle, igual que R2: 10-13-015 a 10-13-017; 10-14-001, -002.

## 4. Mosca a robot: escape, aterrizaje y Topo

- Dron del escape (11-oct): 10-11-007. Arquitectura por etapas: 10-12-001. Escape o aterrizaje con DBC3: 10-12-003, -004.
- Factoriales 1 a 4 (cableado de 1.504 neuronas contra su diseño, R2, 33.489 neuronas): 10-12-019 y 10-13-002 a 10-13-011.
- Topo, el lenguaje topológico: v0 10-14-011; v0.1 -020; fiel refutada -022; v0.2 -026; para qué sirve -013.
- Qué frena el giro de DNp06: 10-14-023 a 10-14-027.

## 5. Falsadores frente a rivales

- H_RIVAL (un ridge le gana a la mosca por 5 puntos): 10-14-032 a 034. H_LECTOR: 036 a 038. H_TAU_LIBRE: 039 a 041. H_REUSO sostenida en FlyWire y BANC: 029, 030; 11-01-005; 11-02-001. H_PARES_DATOS: 10-14-059, -061.
- Reflejos que se repiten entre dos moscas: 10-13-018.

## 6. Topo inverso, mecanismo y A1/G1 (nov)

Sólo por nombre de archivo: topo inverso (11-01-001, -002); mecanismo, corridas 1 y 2, DNp04 (11-02-002 a -006); corte causal con 16 relevos y enmienda (11-02-009, -010); A1 sellado, corrido 8.540 de 8.540 y abierto ("freno 17 de 22") (11-03-005 a -012); G1a sostenida en las dos moscas pero es homofilia, no veto (11-07-001, -002).

## 7. BICAMERALITY y el origen de DualBrain

- BICAMERALITY abierto, auditado y su relación con DualBrain: 08-23-012, -014, -015; 08-24-016 a -019.
- A/B gate escalar contra vectorial (cerrado 4/4) y bias de flujo: 08-24-020 a -026.

## 8. DualBrain y DBC3 (repo `dualbrain`)

- Documentos: paper de feb-2026, benchmarks extendidos, DBC3-v3 (6.888 parámetros, 5/5 contra LSTM), bloques y swarm en C (32 bloques, 4 topologías), informe técnico para revisores y auditorías, en la carpeta `docs/`.
- El README declara dos faltantes: falta `dbc3_motor.h` y el script de Python del benchmark v3.
- Arquitectura colmena DualBrain y ESP (31-oct): 2026-10-31-01. Evidencia del motor DBC3 y bytes exactos (11-27-03, -04); paridad contra export real de Kaggle (11-28-02).

## 9. Líquido-Cristal, HLC-4 y Strata (en dualbrain)

- Expertos por área y Strata: 11-08-01 a 11-08-07; humos E0 y E0b: 11-09-01 a 11-09-15; E1p1: 11-10-01 a 11-10-04.
- Líquido-Cristal v2 auditada y HLC-4: 11-10-05, -08, -11, -12; informe para revisores y devolución: 11-11-01 a 11-11-04.
- Plan de lote Kaggle e1p2 / hlc4v3 (11-27-01), prerregistro PR-SONDA-1 y analizador de la sonda (11-28-07, -08), volcado de Strata en T4 (11-28-09, -10).

## 10. Esta semana

- Mapa de literatura de Rusia, Ucrania y Alemania y sus ampliaciones, solicitud a eLibrary, correos a autores rusos, descarga y verificación de 32 papers, copias y citantes de los 21 restantes: respuestas 2026-11-29-001 a 011 en el repo del conectoma.

## NO MEDIDO

- Que cada título refleje el contenido actual del archivo.
- Las 78 respuestas de ramas, salvo las que nombro.
- Trabajo que viva sólo en ClickUp o en Kaggle sin archivo en git.
