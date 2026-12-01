# 2026-11-30-003 · El reenvío sin autenticación quedó apagado; Chrome sigue con el flag comodín hasta que se reinicie. Y en criollo: hay potencial, pero angosto, y pasa por cerrar un paper y replicar en la segunda mosca

## 1. Pedido

«Hazlo, pero en criollo y aquí entre nos, ¿tiene potencial esto, hacia dónde vamos?» El «hazlo» responde a mi pregunta de si mataba el reenvío de la respuesta 2026-11-29-008.

## 2. Herramientas y máquina

Servicio `host` del gateway, en la portátil. Una escritura: `kill` de un proceso. Chrome no se tocó. Sin corridas ni cuota ajena. Se omiten puertos y direcciones porque el repo es público.

## 3. Qué se midió

| Qué | Antes (21:30:50 ART) | Después (21:31:01 y 21:31:42 ART) |
|---|---|---|
| Reenvío de la 008 (proceso `python3 -c`, vivo desde el sáb 28-nov 12:43:50, 2 días 8 h 47 min) | en LISTEN | **no existe, no escucha** |
| Pedido sin credenciales al reenvío | `http=200` (medido 21:08) | `http=000` (sin conexión) |
| Depuración de Chrome en loopback | en LISTEN, `http=200` | igual: **sigue abierta en loopback** |
| ¿Revivió a los 40 s? | | no; el padre era `systemd --user`, sin unidad que lo relance |

## 4. Evidencia cruda

```
kill_exit=0
pid 8037 ya no existe
relay http=000
chrome loopback http=200
```

Antes de matar leí su línea de comando: era el reenvío crudo de sockets que describe la 008, no otra cosa.

## 5. Lo que queda abierto de la 008

- **FAIL 1 sigue:** Chrome corre con el flag de origen comodín. Sacarlo exige reiniciar Chrome, y eso cierra las pestañas. No lo hice.
- Los contenedores ya no llegan al navegador. Consecuencia: `brain-env` tampoco, hasta que se arme un camino con autenticación.
- Rotar sesiones y decidir si la 007 y la 008 siguen públicas: sin hacer.
- No hay registro de quién usó el reenvío en esos dos días: no logueaba. NO MEDIDO y ya no medible.

## 6. En criollo: ¿tiene potencial, y hacia dónde?

Lo que sigue es opinión apoyada en el anexo de estado del repo (`CONTEXTO-drosophila-fep-ESTADO-2026-11-29.md`). Esas cifras **no las re-verifiqué** una por una.

**Lo que hay de verdad.** El cableado real de la mosca le gana a sus barajados **en la tarea propia de la mosca** (H_TOPO_NUEVO: 6 de 6 contra 600 barajados; H_CABLEADO: 0,9465 contra 0,666 y 0,760). En tareas genéricas no: empate tres veces en octubre, y el eje 2 sin veredicto. El cerebro entero no suma sobre el núcleo (H_ESCALA refutada), un ridge le gana (H_RIVAL refutada) y la jerarquía del Paper 1 cayó.

**Qué significa.** No es un motor de IA mejor ni un producto. Es un resultado científico angosto y honesto: *el cableado paga en la función para la que evolucionó y no como computadora de propósito general.* Los negativos, con sello y con nulos de grado exacto, son lo que le da credibilidad. Eso es poco común en un investigador independiente y es el activo real.

**El riesgo.** No es la ciencia, es la dispersión: 27 respuestas en un día, dos ejes nuevos abiertos, ningún paper cerrado, y la pregunta general del Paper 3 ya la contestó BANC.

**Hacia dónde.**

1. **Un solo paper**, con esa frase como tesis: el positivo en la función propia más los negativos. Hay que decidir F05 / Tabla 8 antes.
2. **Un solo experimento nuevo: H_COMPARADOR**, la misma prueba en la segunda mosca (BANC). Es réplica independiente y es lo que más sube el valor del positivo.
3. **Frenar ejes.** El eje 2 sólo vuelve con control positivo; el instrumento del eje 1 se estaciona hasta medir precisión.
4. **Plata:** esto no paga cuentas en el corto plazo. Sirve como credencial (Zenodo, paper) para las postulaciones, no como ingreso.

## 7. Archivos

Este archivo y su página en el Doc de ClickUp.

## 8. NO MEDIDO

- Si alguien usó el reenvío mientras estuvo abierto.
- Si el flag comodín es explotable con una página concreta (igual que en la 008).
- Las cifras del anexo de estado en las que se apoya la sección 6.
- Que un paper con esa tesis pase revisión: es mi lectura, no un dato.
