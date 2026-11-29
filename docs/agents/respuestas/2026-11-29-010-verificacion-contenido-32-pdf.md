# 2026-11-29-010 · Verificación del contenido de los 32 PDF: los 32 corresponden al título esperado en su primera página; 8 son preprints o manuscritos de autor y no la versión publicada

## 1. Pedido

«Verificá el contenido real de los 32 PDF» (los bajados en el 009, carpeta `~/Descargas/mosca-ru-ua-de/` del host).

## 2. Herramientas y máquina

- Host `conectarigualdad` vía gateway: `pdftotext` y `pdfinfo` (poppler) sobre cada archivo, dos scripts en `/tmp/sm/` (`verif.py`, `verif2.py`). Python 3.7. No escribí nada en tus archivos; sólo lectura.

## 3. Qué se midió

Para cada PDF: páginas (`pdfinfo`), caracteres extraídos, y fracción de palabras de 4 o más letras del título esperado que aparece en la **primera página** (`own`), comparada con el mejor puntaje que obtiene el título de **cualquiera de los otros 31** sobre ese mismo texto (`otro`). La prueba puede dar rojo: un PDF equivocado tendría `own` bajo y `otro` alto. Umbral: `own >= 0,80` y `own > otro`.

## 4. Resultado

- **30 de 32 pasan el umbral.** Los 32 tienen entre 6 y 29 páginas y entre 5.713 y 19.031 caracteres de texto extraído: ninguno está vacío ni truncado a la vista.
- **2 marcados REVISAR, resueltos leyendo la primera página:**
  - `10.1103/PhysRevLett.116.114101`: `own` 0,75 contra `otro` 0,80. La página dice «A Tweezer for Chimeras in Small Networks · Iryna Omelchenko, Oleh E. Omel'chenko, Anna Zakharova…»: es el artículo; la diferencia es «Tweezer» contra «Tweezers», o sea un título de preprint.
  - `10.1371/journal.pone.0071540`: empate `own` 1,00 y `otro` 1,00. La página dice «Preserving Neural Function under Extreme Scaling · Hermann Cuntz… Alexander Borst»: es el artículo; el empate lo produce otro título cuyas palabras están todas contenidas en este texto.
- `10.24412/2712-8849-2023-1067-499-513` (ruso): la primera lectura dio 0,00 porque mi expresión sólo contaba letras latinas; con letras Unicode da `own` 1,00 y `otro` 0,00. La página dice «ВЕСТНИК НАУКИ №1 0 (67), октябрь 2023 · Агарков Ю.Ю. · ПРИКЛАДНЫЕ ПРИМЕНЕНИЯ СПАЙКОВЫХ НЕЙРОСЕТЕЙ В ОТРАСЛЯХ НАРОДНОГО ХОЗЯЙСТВА»: es el artículo. Autor: ingeniero de una empresa privada (ООО «Поликетон»), no un grupo académico.

## 5. Lo que hay que saber de lo bajado

El archivo es el paper correcto, pero **no siempre es la versión publicada**. Por el encabezado de la primera página, **8 son preprints o manuscritos de autor**:

- `10.1016/j.biosystems.2022.104739`: arXiv:2202.10984v1, título «From chaos to clock in **reverberating** neural net» (la revista dice «recurrent»).
- `10.1088/2634-4386/ac3ba6`: preprint de bioRxiv.
- `10.1140/epjb/e2008-00360-1`: arXiv:0706.0163v2, con encabezado «Biological Cybernetics manuscript».
- `10.1142/S0129065711002742`: arXiv:1012.0490v2.
- `10.1142/S0218127414400148`: manuscrito de autor con plantilla World Scientific fechado 20-oct-2018.
- `10.1140/epjst/e2020-900279-x`: manuscrito «EPJ manuscript No. (will be inserted by the editor)».
- `10.1103/PhysRevLett.116.114101`: título «Tweezer», probable preprint.
- `10.5281/zenodo.24137243` (Fly-CfC): preprint de un **investigador independiente en Bangkok**, sin revisión por pares.

Para citar números, páginas o figuras de estos ocho, hay que cotejar con la versión publicada.

## 6. Evidencia cruda

Salida de `verif2.py` (extracto, mismo formato para los 32): `OK 10.1007/s00359-019-01375-9 own=1.00 otro=0.40 chars_p1=4225`; `REVISAR 10.1103/PhysRevLett.116.114101 own=0.75 otro=0.80 chars_p1=5420`; `REVISAR 10.1371/journal.pone.0071540 own=1.00 otro=1.00 chars_p1=6133`; `OK 10.24412/2712-8849-2023-1067-499-513 own=1.00 otro=0.00 chars_p1=1961`; cierre `REVISAR: 2 de 32`. Los sha256 de cada archivo están en el 009.

## 7. NO MEDIDO

- Que el **cuerpo** de cada PDF (páginas 2 en adelante) sea coherente con la primera página; sólo cotejé esa página y el conteo de páginas.
- Que las afirmaciones de mis informes 001, 002 y 003 sobre cada paper sean correctas: no las contrasté con el texto completo.
- Si los 8 preprints difieren de la versión publicada.
- Si cada archivo es de acceso abierto o entró por tu sesión de Chrome.
