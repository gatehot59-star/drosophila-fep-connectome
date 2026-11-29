# 2026-11-29-025 · Eje 2 (tareas temporales sobre el reservorio recurrente): sellado, humo en verde y 32 celdas corriendo en Actions; el resultado está sin leer

## 1. Pedido

Abraham respondió «eje 2» a la pregunta de si sellar la aplicación del instrumento a los 17 relevos o pasar al eje 2.

## 2. Herramientas y máquina

GitHub (rama `titan/eje2-temporal-2026-11-29`, creada desde `titan/brazo-s-recurrente-2026-10-11`, sin merge); sandbox de BRAIN para probar el agregador con tres escenarios sintéticos (con un stub local de las funciones estadísticas, porque no hay torch acá); Actions x64 en repo público, sin costo, run `46320313761`.

## 3. Qué se midió hasta ahora

- Sello `tools/eje2/SELLO-EJE2-TEMPORAL.md`, commit `4ae35036`, antes del código (`4cc7ffd0`) y del disparo (`17f0d039`).
- **Humo en verde** (job `humo`, `completed success`): control 1 (generadores), control 2 (equivalencia con el banco anterior) y control 3b (el agregador da sus tres veredictos sintéticos, que también pasó localmente con un stub). Los logs del humo los commitea el runner en `results/eje2_2026-11-29/intento_1/humo/`; **no los leí todavía**, sólo vi el estado del job.
- **Matriz de 32 celdas** (4 tareas x 8 brazos, 20 semillas): 20 corriendo y 12 en cola al momento de escribir esto.

## 4. Evidencia

Run `46320313761`. El resultado final queda en `results/eje2_2026-11-29/intento_1/` de la rama, escrito por el runner.

## 5. Corrección al sello

El sello dice que leí «el texto del PDF, no solo el resumen» del PRE de ITMO. Es exagerado: leí la primera página y fragmentos buscados con `grep`, no el artículo entero. Lo que sí vi es que menciona una tarea XOR retardada y una de Iris. Las definiciones de las tareas del sello son mías, como el sello declara.

## 6. NO MEDIDO

Todo el resultado: veredictos T1 a T4, resolubilidad de las tareas y los logs del humo.
