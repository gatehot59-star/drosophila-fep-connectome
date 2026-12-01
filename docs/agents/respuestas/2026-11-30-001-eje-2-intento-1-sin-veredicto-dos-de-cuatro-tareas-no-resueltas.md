# 2026-11-30-001 · Eje 2, intento 1: SIN VEREDICTO. El control de resolubilidad falló (2 de 4 tareas) y por regla sellada no se dice nada del cableado ni de la τ

Cierra la respuesta 2026-11-29-025, que había quedado «en curso, sin leer».

## 1. Pedido

«Eje 2» (29-nov) y «revisa [...] audita y mejora» (30-nov). Esta respuesta sólo registra la lectura del resultado; el juicio sobre el diseño está en la auditoría `docs/auditorias/2026-11-30-01-jornada-del-29-nov-mapa-ru-ua-de-y-ejes-1-y-2.md`.

## 2. Herramientas y máquina

Lectura por GitHub de la rama `titan/eje2-temporal-2026-11-29` (commit `2fe330e7`, escrito por el runner el 2026-11-29 23:24:41 UTC, run `46320313761`, Actions x64, sin costo). Recalculo en el sandbox de ClickUp. No se lanzó ninguna corrida nueva.

## 3. Qué se midió

- 32 de 32 celdas, 20 semillas cada una, ninguna faltante.
- Humo: generadores 4 de 4 PASS; equivalencia con el banco de octubre con diferencia relativa 0,0 y 3,3e-06.
- **Control de resolubilidad (sello, punto 3): FALLA, 2 de 4.**

| Tarea | MSE de A | Trivial | A / trivial | ¿Resuelta (≤ 0,5)? |
|---|---|---|---|---|
| Rec4 | 0,00124 | 0,333 | 0,004 | sí |
| Rec10 | 0,20862 | 0,333 | 0,626 | **no** |
| Xor14 | 0,10148 | 1,000 | 0,101 | sí |
| Xor28 | 0,87903 | 1,000 | 0,879 | **no** |

- **Veredicto sellado: «TAREAS NO RESUELTAS POR EL TECHO». T1, T2a, T2b, T3 y T4 quedan SIN VEREDICTO.**

## 4. Evidencia cruda

`results/eje2_2026-11-29/intento_1/run.log`, verbatim:

```
RESOLUBLE Rec4: A=0.00124 contra trivial=0.33333 -> si
RESOLUBLE Rec10: A=0.20862 contra trivial=0.33333 -> NO
RESOLUBLE Xor14: A=0.10148 contra trivial=1.00000 -> si
RESOLUBLE Xor28: A=0.87903 contra trivial=1.00000 -> NO
CONTROL DE RESOLUBILIDAD: 2/4 tareas resueltas por el techo -> FALLA
```

La tabla completa, los contrastes y el JSON están en esa carpeta de la rama. El agregador imprime además qué texto «habría sido» cada veredicto: **no se toma como resultado**.

## 5. Archivos

Este archivo. La evidencia del recalculo está en `docs/auditorias/evidencia/2026-11-30-01/`.

## 6. NO MEDIDO

- Todo lo que el eje 2 preguntaba: si el cableado de la mosca rinde mejor que su barajado en tareas temporales y si la τ líquida paga.
- Por qué Rec10 y Xor28 no se resuelven (tamaño, 2000 pasos o las τ de 0,06 a 0,18): no se probó.
- Si este banco puede distinguir un cableado de otro: no tiene control positivo (auditoría, sección 2.2).
- El sello no se enmienda después de ver el resultado. Un intento 2 necesita sello nuevo.
