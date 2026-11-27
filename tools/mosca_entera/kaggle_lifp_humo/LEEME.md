# Humo LIFP en Kaggle (preparado el 2026-11-26, NO lanzado)

Sello: `tools/mosca_entera/SELLO-LIFPROPIO-YAMADA.md` (2dc6359), seccion 12. Instrumento: `lifp_entera.py` (blob c8b0f8ad), prueba: `prueba_lifp.py` (blob 186356e3), ambos en el commit 966e7755.

## Que hace el kernel
1. Crea un venv con las versiones de la 049 (numpy 2.5.3, pandas 3.0.5, scipy 1.18.1, pyarrow 25.0.1). Si no puede, sigue con las del kernel y lo escribe como `ENTORNO_DISTINTO` en `estado_kernel.json`.
2. Baja los 4 `.py` al commit 966e7755 y aborta si algun blob de git no coincide.
3. Baja los datos publicos (Shiu @91bdd1e7, flywire_annotations @17fc5772) y `lif_real.json` (aborta si su md5 no es f6383d18...). El pin de md5 del instrumento hace el resto.
4. Corre `prueba_lifp.py`, despues el humo del sello: el real con otro estimulo (20 neuronas no sensoriales, semilla 99) y un nulo k99 de SHUF_W y uno de SHUF_G con azucar. **No corre ninguno de los 80 nulos.**
5. Guarda todo en `/kaggle/working/out` con `MD5SUMS.txt`. Si existe el secreto `GH_TOKEN`, lo commitea a `results/lifp_humo_2026-11-26/kaggle/` de la rama; si no, queda en el output del kernel.

## Lo que tenes que hacer vos (yo no puedo)
- **Lanzarlo:** el host de brain-env no tiene la CLI de Kaggle (`kaggle: not found`, medido el 26-nov) y el gateway solo busca y descarga. Opcion A: con la CLI y las credenciales de `fabiomurillohot`, `kaggle kernels push -p tools/mosca_entera/kaggle_lifp_humo`. Opcion B: crear un kernel nuevo en la UI de Kaggle con esa cuenta, pegar `kernel.py`, **Internet: ON**, sin GPU, privado.
- **Secreto (opcional pero recomendado):** en el kernel, Add-ons > Secrets, crear `GH_TOKEN` con un token fino de GitHub limitado a este repo, permiso Contents: Read and write, con vencimiento corto. Sin el, tenes que bajar el output a mano y subirlo.
- Internet en Kaggle exige la cuenta verificada por telefono.

## Que mirar cuando termine
`estado_kernel.json` (exit de cada paso, segundos, `entorno_distinto`), `real_humo.log` (la linea `CALIB`), y los dos `nulo_*_k99.log`. El humo pasa si: prueba exit 0; el real termina; `CALIB` llega a `estado=OK` o se declara que no; y los nulos corren. Memoria: el campo `maxrss_hijos_acumulado_mb` es el maximo ACUMULADO de los procesos hijos, no por paso; sirve de tope, no de medida fina.

## Declarado
- **Probado en local con datos sinteticos de 2.999 neuronas** (sandbox de ClickUp, `LOCAL_TOOLS`/`LOCAL_DATA`): los cuatro pasos salieron con exit 0. Linea cruda: `RESUMEN pasos: {"prueba": 0, "real_humo": 0, "nulo_SHUF_W_k99": 0, "nulo_SHUF_G_k99": 0}` y `HUMO LIFP FIN 13 s`.
- **NO MEDIDO:** que Kaggle instale las versiones pineadas (depende de su Python), la publicacion con `GH_TOKEN` (no se ejercito: no hay token), y el tiempo y la memoria sobre el conectoma real. Estimacion de tiempo del humo: del orden de 15 minutos, sin medir.
- Los numeros del humo no valen como resultado: no se lee MN9 como hallazgo.
- Antes de CORRER los 80 nulos: auditoria con instancia fresca (sello, seccion 13).
