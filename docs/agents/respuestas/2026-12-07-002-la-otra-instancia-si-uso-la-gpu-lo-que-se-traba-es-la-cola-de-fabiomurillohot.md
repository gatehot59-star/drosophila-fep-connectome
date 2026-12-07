# 2026-12-07-002 · La otra instancia sí usó la GPU: sus tres corridas dicen Tesla T4; lo que se traba es la cola de fabiomurillohot

**Receta:** docs/agents/KAGGLE-GPU.md · **Evidencia:** docs/agents/evidencia/2026-12-07-002-kaggle-gpu-otra-instancia/ · **Doc de ClickUp:** subpágina de la 001, nombrada en el chat.

## Veredicto

- **La otra instancia sí tuvo GPU.** Sus kernels piloto-minimind-facturas imprimen «GPU: Tesla T4 | torch 2.11.0+cu130» en fabiomurillohot y en abrahammendieta (SMOKE, bajados 2026-12-07T02:25Z) y en la corrida de hoy de abrahammendieta (COMPLETO, cuatro entrenamientos de 130 a 136 s). Su script corta con «Falta GPU» si torch.cuda.is_available() da False, así que esa línea podía dar rojo. Su variante CPU del 6-dic se armó con enable_gpu false: es una decisión del script, no una falla medida de Kaggle.
- **Lo que se traba es la cola de fabiomurillohot.** Mi quema de 240 s quedó en QUEUED 69 de 69 lecturas (17:54Z a 18:19Z) y seguía así a las 18:27:45Z. La misma sonda en abrahammendieta, lanzada a las 18:28:44Z, pasó a RUNNING en 16,7 s y volvió a dar 2 T4 (fp32 4,05, fp16 27,31 TFLOPS). La cola es de esa cuenta o de esa sesión, no de Kaggle entero; su causa no está medida.
- **La receta quedó en la memoria de Brain y en docs/agents/KAGGLE-GPU.md,** que cualquier instancia puede leer.
- **El commit de la 001 está verificado:** 16 de 16 archivos bajados de GitHub iguales byte a byte a los del taller.

## Pedido

Abraham, 7-dic-2026 15:23 ART: «deja en tu memoria de clickup, un detalle tecnico para como usar desde aqui kaggle y gpu dentro de caggle, ya que brain en otra instancia de clickup, no puede usar gpu, ingresa a kaggle pero no logra usar gpu, segun brain es un proglma de kaggle, ingrso a las dos cuntas que tu conoces».

## Herramientas y máquina

- **brain-env:** lectura de /workspace/pilot-minimind (trabajo de la otra instancia, sólo lectura); kernels output del log de la corrida de hoy de abrahammendieta/piloto-minimind-facturas (sólo el .log); una sonda más en abrahammendieta (versión 2, 33,5 s del push al COMPLETE); verificación post-push contra raw.githubusercontent.com.
- **Kaggle:** una sesión GPU nueva en abrahammendieta. La quema de fabiomurillohot sigue en la cola de Kaggle; si arranca, gasta hasta 10 min de GPU sin que nadie la lea (fila 25 de trabajos_vivos).
- **Memoria de Brain:** la receta, condensando líneas viejas para no pasar el tope.
- **GitHub y Nexus.**

## Qué se midió

| Afirmación | Instrumento | ¿Podía dar rojo? | Veredicto |
|---|---|---|---|
| La otra instancia tuvo GPU | línea GPU: del stdout de sus kernels | Sí: el script hace assert de cuda y su variante CPU imprime «dispositivo: cpu» | medido: T4 en 3 de 3 corridas con GPU |
| La cola es de la cuenta, no de Kaggle entero | quema en fabiomurillohot contra sonda nueva en abrahammendieta, al mismo tiempo | Sí: abrahammendieta podía quedar en cola también | medido: RUNNING en 16,7 s con fabiomurillohot en QUEUED |
| El commit 5ba6637 es lo que corrió | md5 remoto contra taller | Sí | 16 de 16 iguales |
| El testigo de cobro de la quema | lanzar_quema.py | **No:** dio ROJO, pero el kernel nunca salió de la cola | **NO MEDIDO** |

## Evidencia cruda

extracto_otra_instancia.txt copia las líneas que deciden de cada log, con tamaño y md5 del archivo completo. extracto_quema.txt cuenta las 69 líneas de estado y copia el resto del log, sin los espacios finales. abraham_v2.log y out_abraham_v2/sonda_gpu.json van verbatim, igual que verificacion_post_push.log.

## Errores propios

1. **lanzar_quema.py rotuló push_fallo y ROJO a una corrida que nunca salió de la cola.** Lo había anticipado en la 001 para el rótulo; el ROJO es peor, porque parece una medición de cuota. El testigo tiene que exigir estado complete antes de leer la cuota.
2. **La 001 dijo que el error del SQL múltiple iba a la tabla decisiones** y no lo había anotado. Entra ahora.

## NO MEDIDO

- Lo que la otra instancia hizo por la web de Kaggle. abrahammendieta/notebook9a4f1eeb31 (12:24Z) da 404 en el estado de sesión; si «no logra usar GPU» viene de ahí, no lo vi.
- La causa de la cola de fabiomurillohot, y si la quema corre más tarde.
- Qué parte de las 1,53 h de abrahammendieta es de cada corrida.

## Archivos

docs/agents/KAGGLE-GPU.md y, en la carpeta de evidencia: extraer.py (2.341 B, 81dff02f…), extracto_otra_instancia.txt (1.435 B, df57f554…), extracto_quema.txt (2.158 B, abbfbdce…), lanzar_abraham_v2.py (2.353 B, 36950e47…), abraham_v2.log (1.893 B, 8128bf1e…), out_abraham_v2/sonda_gpu.json (788 B, 37a41332…), verificacion_post_push.log (1.918 B, 723a18d3…). Los logs completos de Kaggle quedan en el taller, con su md5 en los extractos.

```plain
--- METODO PROMETEO ---
Accion delicada: NO (lectura, una sesion GPU de 33 s, documentacion)
Modo aplicado:   LIGERO
Maquina:         brain-env + Kaggle (abrahammendieta) + sandbox
Rubrica:         sin rubrica (entrega chica)
N/A declarados:  -
Review externo:  ninguno
Instrumento:     linea GPU: de los kernels ajenos, sonda d548d886, md5 remoto contra taller
Artefactos:      este archivo + docs/agents/KAGGLE-GPU.md + subpagina del Doc nombrada en el chat
```
