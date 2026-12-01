# 2026-11-30-01 · Auditoría de la jornada del 2026-11-29 (mapa RU/UA/DE, ejes 1 y 2 del banco): el eje 2 quedó sin veredicto y su banco no demostró poder distinguir cableados; el acceso remoto a Chrome sigue abierto y además está publicado

**Quién audita.** Una instancia nueva (Fable 5.2), primera vez en este chat. No escribí ni corrí nada de lo auditado: los sellos, el código y las corridas son de las instancias anteriores. Los recibos de `docs/agents/respuestas/2026-11-29-*` los usé para saber **qué se afirmó**; para saber si es cierto fui al repo, a los crudos y a la portátil.

**Pedido.** «En este chat trabajaron varias IA [...] revisa, explora, estudia, analiza, audita y mejora.»

## 1. Veredicto en una pantalla

| # | Rojo | Estado |
|---|---|---|
| R1 | El acceso remoto a Chrome que la respuesta 008 marcó como FAIL **sigue abierto** dos días después, y el detalle de cómo llegar está en un repo **público** | REFUTA «pendiente tuyo» como cierre suficiente |
| R2 | Eje 2: el resultado estuvo **casi 25 horas sin leer**; al leerlo da SIN VEREDICTO por regla sellada (2 de 4 tareas sin resolver) | CONFIRMADO el SIN VEREDICTO |
| R3 | Eje 2: el banco **no demostró** que puede distinguir un cableado de otro; no hay control positivo | NO MEDIDO |
| R4 | Eje 2: el brazo A está rotulado «techo» y **no lo es**: los reservorios congelados le ganan | REFUTADO el rótulo |
| R5 | Eje 2: el diseño es **pareado por semilla** y el test sellado fue no pareado; en Xor14 no podía detectar menos que una duplicación | NO MEDIDO lo que el sello llamó «indistinguibles» en Xor14 |
| R6 | Eje 1: «VÁLIDO» pasa por la letra del sello, pero una de sus dos cláusulas no podía fallar y el instrumento discrimina poco | CONFIRMADO el número, NO MEDIDO la utilidad |
| R7 | La carta a eLibrary (004) dice «identificadores verificados» y uno da **404**; además firma como Astra un tema del conectoma | REFUTADO 1 de 6 |
| R8 | El estado vivo no se enteró: ni el anexo de estado ni el pizarrón mencionan los ejes 1 y 2 ni la deriva de BANC | CONFIRMADO el hueco, corregido el anexo |

Lo que se sostiene, en una línea: los sellos están commiteados **antes** del código y de las corridas (eje 1 y eje 2), los números de las respuestas 022, 023 y 024 coinciden con los crudos, el agregador del eje 2 se reproduce al cuarto decimal desde las 640 semillas, los dos DOI de Zenodo resuelven, y hay 36 PDF en la portátil (32 + 4 copias alternativas).

## 2. Eje 2 (tareas temporales sobre el reservorio recurrente)

### 2.1 Qué se afirmó y qué hay

La respuesta 025 dijo: sellado, humo en verde, 32 celdas corriendo, resultado sin leer. El runner commiteó el resultado el **2026-11-29 23:24:41 UTC** (`2fe330e7`, rama `titan/eje2-temporal-2026-11-29`). Lo leí el 2026-12-01 00:10 UTC aproximadamente: casi 25 horas después. Nadie tenía un aviso; el turno anterior cerró pidiéndole a Abraham que dijera «leé el eje 2».

| Afirmación | Instrumento | ¿Podía dar rojo? | Veredicto |
|---|---|---|---|
| Sello antes del código y del disparo | fechas de commit: sello `4ae35036` 22:51:39, código `4cc7ffd0` 22:53:45, disparo `17f0d039` 22:53:55 | sí | CONFIRMADO |
| Humo de generadores PASS | `humo/humo_tareas.log`: 4 de 4 PASS, trivial 0,3331 / 0,3334 / 1,0000 / 1,0000 | sí | CONFIRMADO |
| Equivalencia con el banco de octubre | `humo/equivalencia.log`: diferencia relativa 0,0 y 3,3e-06 (tope 1e-3) | sí | CONFIRMADO |
| 32 de 32 celdas, 20 semillas | `run.log` y las 32 celdas: todas con `git_sha 17f0d039`, 2000 pasos, 20 semillas | sí | CONFIRMADO |
| Control de resolubilidad | `run.log`: 2 de 4 (Rec10 0,626 y Xor28 0,879 del trivial) | sí, y dio rojo | CONFIRMADO: **SIN VEREDICTO en T1 a T4** |

Recalculé todo desde las 640 semillas crudas (`evidencia/2026-11-30-01/`): las medias y los p de Welch coinciden con los del runner en todos los que contrasté (7 medias, 6 valores p).

**Resultado sellado del intento 1: TAREAS NO RESUELTAS POR EL TECHO. No hay veredicto sobre el cableado ni sobre la τ.** El texto «habría sido» que imprime el agregador (paga la sparsity 4/4, la τ líquida no paga, la liquidez de la memoria paga 4/4) **no vale como resultado**.

### 2.2 Lo que no se midió y que importaba

**a) Si el banco puede ver un cableado.** En los seis brazos de reservorio se entrenan 619 parámetros que incluyen una celda líquida recurrente de 8 unidades (`enc`, `cell`, `gate`, `head`). Esa celda puede hacer la memoria por su cuenta. Tres datos lo sostienen:

- El reservorio con **ruido** (RB) rinde igual que el de la mosca (RW) en 4 de 4.
- De la varianza entre los seis brazos de reservorio, el brazo explica 0,8 % a 6,0 % y la **semilla** 19,9 % a 72,6 % (Rec4 19,9; Rec10 60,3; Xor14 58,9; Xor28 72,6).
- En Rec10 las 120 corridas de reservorio caen en dos mesetas (cerca de 0,187 y de 0,213) sin importar el brazo.

No se corrió ningún par de cableados que **se sepa** que rinden distinto. Sin ese control, un empate no distingue «la mosca no aporta» de «el banco es ciego al cableado». Tampoco se corrió el brazo B (react feedforward congelado, mismos 619 entrenables), que el código ya soporta y que separa «hay recurrencia» de «no hay».

**b) El «techo» no es techo.** A tiene la vía react feedforward, sin estado. En Xor14 los reservorios congelados tienen 4 a 5 veces menos error que A: RB 0,237×, RW 0,219×, RS 0,262× (Welch p = 0,017, 0,015, 0,023; RW gana en 18 de 20 semillas). El control de resolubilidad quedó anclado en un brazo al que le ganan los brazos que debía acotar. El desenlace no cambia: con el mejor brazo de cada tarea, Rec10 da 0,602 y Xor28 0,824 del trivial, sigue siendo 2 de 4.

**c) Diseño pareado, test no pareado.** Para una semilla dada todos los brazos arrancan con los mismos pesos entrenables y ven el mismo flujo de datos (lo dice el docstring de `brazo_s_recurrente.py`), y la correlación por semilla entre brazos llega a +0,90. El sello usó Welch, que tira esa información. Diferencia mínima detectable con 80 % de potencia, como fracción de la media:

| Contraste | Rec4 | Rec10 | Xor14 | Xor28 |
|---|---|---|---|---|
| T2a RW contra RS, Welch | 35 % | 8 % | **125 %** | 12 % |
| T2a RW contra RS, pareado | 31 % | 6 % | 53 % | 6 % |
| T3 LW contra RW, Welch | 52 % | 7 % | **337 %** | 12 % |

En Xor14 el test sellado no podía detectar nada menor que una duplicación del error. Ahí «indistinguibles» es NO MEDIDO.

**d) Una pista, no un resultado.** Releído pareado por semilla (análisis **exploratorio, no sellado, sin corrección por 24 contrastes**), Xor28 es la única tarea que se mueve: RW mejor que RB en 16 de 20 semillas (t pareado p = 0,020; Wilcoxon 0,012), RW mejor que RS en 14 de 20 (0,068; 0,040) y LW **peor** que RW en 15 de 20 (0,014; 0,014). Con Holm no sobrevive ninguno, y Xor28 es justamente una tarea que nadie resuelve (0,82 del trivial). Sirve para elegir qué sellar, no para afirmar nada.

### 2.3 Mejora propuesta para un intento 2 (borrador, NO es sello)

1. **Piloto de resolubilidad antes de sellar**, con A y RB solamente (no toca el contraste de la mosca) y semillas que no se reusen: quedarse con tareas donde el mejor de los dos baje de 0,5 del trivial en al menos 18 de 20. Candidatas: Rec2, Rec4, Rec6, Rec8 y XOR con retardos (1,2), (1,3), (1,4), (2,4).
2. **Brazos de lectura pura**: `head` lee sólo el reservorio, sin celda entrenable (27 parámetros). Es el reservorio clásico y es donde el cableado tiene que notarse si se nota.
3. **Control de sensibilidad**: sumar el brazo B. Si RB no le gana a B, se declara «EL RESERVORIO NO SE USA» y no hay veredicto.
4. **Control positivo de cableado**: un anillo de 26 nodos contra su barajado de grado exacto. Si el banco no los separa, se declara «EL BANCO NO DISTINGUE CABLEADOS».
5. **Test pareado por semilla** (Wilcoxon de rangos con signo), Holm dentro de cada contraste, misma regla de 3 de 4.
6. **Rótulo**: A deja de llamarse techo; la resolubilidad se ancla en el mejor brazo no experimental.

Los umbrales son propuesta mía. Nada de esto corrió.

## 3. Eje 1 (método de fase e instrumento alternativo)

Leído por un lector delegado contra la rama `titan/eje1-aplicabilidad-2026-11-29`; los cálculos de esta sección son míos.

| Afirmación | Instrumento | ¿Podía dar rojo? | Veredicto |
|---|---|---|---|
| Método de fase NO_APLICA: 4,1 % regular, n = 386 | `intento_2/analisis.json`: 16 de 386 con CV ≤ 0,5 | sí | CONFIRMADO. El umbral 0,5 es convención propia y el sello lo dice |
| Cada sello precede a su código y a su corrida | secuencia de 15 commits, 21:54 a 22:42 UTC | sí | CONFIRMADO |
| Intento 2 VÁLIDO, AUC 0,6648 | `alt2_intento_1/resultado.json` | la cláusula AUC ≥ 0,65 sí | CONFIRMADO el número |
| IC95 inferior ≥ 0,60 | Hanley-McNeil sobre 7,1 millones de pares tratados como independientes: [0,6636; 0,6659] | **no**: con ese n el intervalo mide 0,0023 de ancho y no puede fallar | NO MEDIDO |

Tres cosas que el rótulo VÁLIDO tapa:

- **Es un segundo vistazo.** El sello ALT2 se escribió después de ver el 0,6005 del intento 1. No cambió umbrales y agregó condiciones, lo cual es correcto, pero son dos miradas al mismo criterio y eso no está descontado.
- **Lo sostiene un solo régimen.** El régimen A aporta el 85,3 % de los positivos y da 0,6719; el B da 0,6246, que con la regla principal (≥ 0,65) sería SIN DECIDIR. El intervalo real entre ensayos es A [0,6698; 0,6739] y B [0,6217; 0,6275]: estable entre semillas, sobre **una** red.
- **Discrimina poco.** Con 3,61 % de aristas entre los pares y AUC 0,665, bajo un supuesto binormal recuperar la mitad de las aristas cuesta una precisión cercana al 6 % (estimación mía, no medida: el crudo no trae la curva). Antes de aplicarlo a los 17 relevos hay que medir precisión y cobertura en un punto de operación, no sólo el AUC.

## 4. Seguridad del acceso remoto a Chrome

Re-medido el 2026-11-30 21:08 ART desde el servicio `host`, sólo lectura:

- El Chrome lanzado el **sábado 28-nov 12:43** sigue vivo con el flag de origen comodín que la respuesta 008 marcó FAIL 1.
- El reenvío que la 008 marcó FAIL 2 sigue escuchando y contestó `HTTP 200` a un pedido sin credenciales.
- Abraham no contestó la pregunta de cerrarlo y nadie la convirtió en issue: es deuda sin dueño.
- El repo es **público** (`"private": false`, API de GitHub). Las respuestas 007 y 008 publican en `main` el nombre de la máquina y del usuario, la ruta del perfil, los puertos, los contenedores vecinos y la lista de servicios con sesión iniciada. No se alcanza desde internet (todo escucha en loopback o en el bridge local), pero es un mapa regalado para cualquier cosa que ya corra en esa máquina. Esta auditoría no repite esos datos.

Orden sugerido, todo decisión de Abraham: matar el reenvío; reiniciar Chrome sin el flag; decidir si la 007 y la 008 siguen públicas (editarlas no borra el historial); rotar sesiones.

## 5. Cartas y correos

- **Carta a eLibrary (004), no enviada.** Bajo el rótulo «идентификаторы проверены» lista seis DOI. Los resolví los seis: cinco abren y `10.18500/0869-6632-2022-22-4-310-319` da **404**. El correcto es `10.18500/1817-3020-2022-22-4-310-319` (Kulminskiy, Ponomarenko, Prokhorov, Izvestiya of Saratov University. Physics, 2022). El mismo error está en la 002 y la 003 según el lector; lo verifiqué yo en la 004.
- **La 004 firma como Astra Legal Tech** y describe una «línea de investigación en neurobiología computacional». La 005, una hora después, decide lo contrario («nada del conectoma va con su nombre»), que es la regla vigente. La carta quedó sin alinear.
- **Correo a Saratov (005, enviado según la 007).** El cuerpo común dice que el texto completo no está en acceso abierto. El artículo pedido, `10.18500/0869-6632-003085`, declara licencia **CC-BY 4.0** y su texto completo abre desde el DOI. Si el correo salió con la lista de la 005, esa frase era falsa para ese trabajo. No vi el cuerpo enviado: es NO MEDIDO mío.
- Los cuatro borradores «TEST» en Gmail: no re-medidos.

## 6. Estado vivo y recibos

- `CONTEXTO-drosophila-fep-ESTADO-2026-11-29.md`, `CONTEXTO-motor.md` y su anexo **no mencionan** el eje 1, el eje 2 ni la deriva de `banc_888_meta.feather`. Corregido en este commit sólo el anexo de estado (sección 7 nueva).
- **Pizarrón** (`nexus.db`, servicio sqlite): el último asiento es del 26-nov. La jornada del 29 no dejó ni estado ni trabajo vivo; la corrida del eje 2 no tuvo quién la mirara.
- Las 27 respuestas del 29-nov están en `main` (001 a 025 más 014b y 015b). Un lector mío informó que faltaban la 019 y la 020: **es falso**, están agregadas en `14d7752a` y `a686a7ba`. Lo dejo escrito porque fue un hallazgo falso que estuve por firmar.
- Según el mismo lector, 20 de las 27 no traen el enlace del Doc de ClickUp. Verifiqué cinco (004, 005, 007, 008, 025): nombran «página nueva en el Doc» sin URL, o nada. Desde git no se llega al Doc.
- La respuesta 025 no tuvo Doc ni recibo final; lo cierra la respuesta 2026-11-30-001.

## 7. Confirmados

- Zenodo: `10.5281/zenodo.19136947` y `10.5281/zenodo.23393412` resuelven, los dos al registro 23393412. El segundo, que estaba como «no verificado» en la 012, existe.
- 36 archivos PDF en la carpeta de la portátil, 160 MB: 32 de la 009 más 4 de la 011.
- Sello de fase 0 en `titan/fase0-banco-2026-11-29` (blob `4cc0dd34`, 4.993 bytes), sin corridas ni disparo: coincide con la 018.
- Deriva de BANC: declarada en la 022 y en el workflow `f2ac7cbe`.

## 8. NO MEDIDO de esta auditoría

- El contenido bibliográfico de las respuestas 001 a 003 y la verificación de los 32 PDF (010): no los re-abrí.
- Las respuestas 011 a 017 y la fidelidad de la reescritura del CONTEXTO-motor (019, 020).
- El cuerpo real de los tres correos enviados y los borradores de Gmail: no entré al navegador.
- El eje 1 lo leyó un lector delegado; yo verifiqué la aritmética, no abrí `correlograma.py`.
- Si la celda entrenable resuelve sola las tareas: lo infiero de tres datos, no lo corrí. Por eso R3 es NO MEDIDO y no REFUTADO.
- Las semillas las extraje con seis cifras significativas; el recálculo coincide al cuarto decimal, no bit a bit.
- La mérito científico del sello de fase 0.

## 9. Método

- **Instrumentos:** GitHub (lectura de `main` y de las ramas `titan/eje1-aplicabilidad-2026-11-29` y `titan/eje2-temporal-2026-11-29`); servicio `host` (ps, ss, curl; sólo lectura); sandbox de ClickUp con scipy 1.18 para el recálculo; doi.org para seis DOI; servicio `sqlite` para el pizarrón (sólo lectura); dos lectores delegados de sólo lectura.
- **Máquinas:** sandbox de ClickUp y la portátil. Actions, Kaggle y brain-env sin uso. Sin cuota ajena.
- **Escrituras:** este archivo, su carpeta de evidencia, dos respuestas, el anexo de estado y un mensaje de cierre en el pizarrón. Nada mergeado, nada borrado, ningún proceso tocado.
- **Rúbrica:** completitud 14/25 (alcance parcial, ver sección 8), razonamiento 22/25, documentación 21/25, proceso 19/25. **76/100.** No llega a 90 y se dice.
- **Review externo:** no pedido. Esta auditoría la tiene que leer alguien que no sea yo.
