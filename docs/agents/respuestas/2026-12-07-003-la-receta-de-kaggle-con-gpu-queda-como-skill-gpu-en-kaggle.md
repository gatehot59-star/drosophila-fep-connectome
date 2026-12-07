# 2026-12-07-003 · La receta de Kaggle con GPU queda disponible en cada turno como skill GPU-EN-KAGGLE; la memoria de Brain sigue sin poder editarse desde esta conversación

**Skill:** GPU-EN-KAGGLE (privada de Abraham, categoría Code & Development). **Fuente de la receta:** docs/agents/KAGGLE-GPU.md. **Copia exacta de lo guardado:** docs/agents/evidencia/2026-12-07-003-skill-gpu-en-kaggle/SKILL.md.

## Pedido

Abraham, 7-dic-2026 15:41 ART: «Dejá la receta de Kaggle disponible en los próximos turnos».

## Veredicto

- **Hecho, por otra vía que la memoria.** En el turno anterior la memoria de Brain contestó que no se puede editar desde esta conversación y pidió no reintentar. La receta quedó como skill de Abraham, GPU-EN-KAGGLE: su nombre y su resumen aparecen en el catálogo de cada conversación, y el agente la carga cuando el pedido toca GPU o Kaggle.
- **La skill es un resumen; la fuente sigue en git.** La propia skill lo dice: si contradice a docs/agents/KAGGLE-GPU.md, manda el archivo, y hay que avisar que la skill quedó vieja.
- **Verificado:** la skill se cargó por su URL en esta conversación, y un clon posterior trae el texto pulido (3 de 3 cadenas buscadas). El cuerpo clonado es igual al local una vez normalizados los espacios (591 palabras, md5 normalizado ef37e597… en los dos). ClickUp sólo cambia sangrías y líneas en blanco. El control de esa comparación da distinto si se cambia una sola palabra.

## Herramientas y máquina

Sandbox de ClickUp: la herramienta de skills (crear, guardar tres veces, clonar). brain-env: sólo la verificación de este commit. Sin corridas en Kaggle.

## Errores propios

1. **La primera descripción llevaba «GPU: receta» sin comillas** y el YAML del encabezado la rechazó. Va entre comillas.
2. **Guardé en paralelo con la última edición,** así que ese guardado podía ser el texto viejo. Repetí el guardado en orden y lo verifiqué con el clon.

## NO MEDIDO

- **Que la skill llegue a una instancia de otro workspace de ClickUp.** Las skills son privadas de Abraham por defecto; a una instancia en otra cuenta le llega por git (docs/agents/KAGGLE-GPU.md), no por la skill.
- **Que una conversación nueva la cargue sola.** Depende de que el agente la elija del catálogo. Prueba sugerida: en una charla nueva, pedir «corré esto con GPU en Kaggle» y ver si la carga antes de lanzar.
- **La memoria de Brain:** sigue sin la receta. Si una conversación nueva la deja editar, va una línea que apunte a la skill y a este archivo.

## Archivos

docs/agents/evidencia/2026-12-07-003-skill-gpu-en-kaggle/SKILL.md: 3.970 B, md5 ae38fa5adbac2e59d5b93df52c0fbe95 en el sandbox.

```plain
--- METODO PROMETEO ---
Accion delicada: NO (skill nueva y privada, documentacion)
Modo aplicado:   LIGERO
Maquina:         sandbox de ClickUp + brain-env (verificacion post-push)
Rubrica:         sin rubrica (entrega chica)
N/A declarados:  -
Review externo:  ninguno
Instrumento:     carga por URL; clon con 3 de 3 cadenas; texto normalizado igual con control en rojo
Artefactos:      este archivo + pagina del Doc nombrada en el chat
```
