# 2026-11-29-024 · Instrumento alternativo del eje 1: con 12 ensayos de 10 s el correlograma cruzado queda VÁLIDO (AUC 0,6648; A 0,6719, B 0,6246; estratificada por tasa 0,6661), pero es una recuperación modesta de aristas excitatorias directas en simulación

## 1. Pedido

Abraham dijo «hazlo» a la propuesta de sellar un segundo intento con más ensayos y más segundos por ensayo (respuesta 023). Interpreté que eligió esa opción y no pasar al eje 2.

## 2. Herramientas y máquina

GitHub (rama `titan/eje1-aplicabilidad-2026-11-29`, sin merge); sandbox de BRAIN para escribir y probar con redes sintéticas; Actions x64 (run 46318009859, repo público, sin costo) para la simulación de Shiu y el análisis. Nada gastó cuota ajena.

## 3. Qué se midió

Sello `tools/eje1/SELLO-INSTRUMENTO-ALT2.md` (commit `dadb4b00`), antes del código (`54aac7b0`) y del disparo (`4a84e9ba`).

**Veredicto sellado: VÁLIDO.** AUC 0,6648, IC95 [0,6636; 0,6659], sobre 257.441 pares con arista excitatoria y 6.867.013 sin arista.

| Condición sellada | Resultado | Umbral |
|---|---|---|
| Primario | 0,6648 | >= 0,65 y piso >= 0,60 |
| Régimen A (6 ensayos) | 0,6719 | >= 0,60 |
| Régimen B (6 ensayos) | 0,6246 | >= 0,60 |
| Estratificada por tasa (9 estratos usados) | 0,6661 | >= 0,60 |
| Reproducción de la huella del humo | OK | igual a fe00b8c895f58703 |

Por ensayo: A entre 0,6692 y 0,6743; B entre 0,6195 y 0,6276.

## 4. Evidencia cruda

`results/eje1_2026-11-29/alt2_intento_1/`: `aplicar.log`, `reproduccion.log`, `resultado.json`, `prueba_correlograma.log` y los doce `.npz`. Control de reproducción verbatim: `HUELLA_NUEVA fe00b8c895f587036af27752a0b5ec58cc479ea6cffb53b1c9f7fb33affeef9e` y `REPRODUCCION OK`. La prueba sintética del instrumento pasó en el mismo run (paso en verde).

## 5. Lectura honesta

- **Qué es:** un instrumento que, a partir de espigas, recupera las conexiones excitatorias directas conocidas del modelo mejor que el azar de forma estable en 12 de 12 ensayos y en ambos regímenes. La mejora vino de 10 veces más tiempo por ensayo; pasó de 0,60 a 0,66.
- **Qué no es:** un detector fuerte. Un AUC de 0,66 es una recuperación modesta, y pasó el umbral 0,65 por 0,0148.
- **El IC95 está sobrestimado en precisión:** Hanley-McNeil trata los pares como independientes, y comparten neuronas y red. El intervalo real es más ancho. Lo que sí hay es consistencia entre los 12 ensayos.
- **Una sola red y un solo sujeto:** los 12 ensayos son de R01 con entradas Bernoulli a tasa fija.
- **No confirma ni refuta el 7/7.** Falta el sello de aplicación a los 17 relevos, con su propia hipótesis y falsador.

## 6. Archivos

Rama `titan/eje1-aplicabilidad-2026-11-29`: sello, `tools/eje1/dump_largo.py`, `tools/eje1/correlograma2.py`, `.github/workflows/eje1-alt2.yml`, `tools/eje1/CORRER_ALT2` y `results/eje1_2026-11-29/alt2_intento_1/`.

## NO MEDIDO

- Aristas inhibitorias (excluidas del veredicto por el sello).
- Influencia de varios saltos, que es la que importa para un freno a dos o tres relevos.
- Otros sujetos, otros regímenes de entrada y las semillas del plan.
- Cuánto mejora el AUC con aun más tiempo.
- Cualquier relación con la mosca viva.
