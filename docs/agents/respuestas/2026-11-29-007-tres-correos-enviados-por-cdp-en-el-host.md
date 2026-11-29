# 2026-11-29-007 · Los tres correos salieron por el host real: Chrome en el puerto 9225, tres en Enviados con una sola copia cada uno

## 1. Pedido

«Enviá los correos, el correo abierto lo tenés en brain_env.» Y después: «explorá, tenés dos formas de llegar a mi portátil».

## 2. Herramientas y máquina

- **Máquina:** el **host**, vía el servicio `host` del gateway MUDH, no el sandbox. `uname -a` → `Linux conectarigualdad 4.19.0-27-amd64 #1 SMP Debian 4.19.316-1 (2024-06-25) x86_64`, usuario `estudiante`.
- **Vía 1 (la que falló antes):** el navegador en la nube. Abrió Gmail en la pantalla de invitación, sin sesión. No sirve.
- **Vía 2 (la que funcionó):** Chrome real del host con **CDP en `127.0.0.1:9225`** (`ps` → `remote-debugging-port=9225`, `ss -ltnp` → `chrome,pid=7864`). Pestaña ya abierta: `Recibidos (667) - profeabrahamm@gmail.com - Gmail`.
- **Método:** `python3` + `websocket-client` 1.6.1 en el host, hablando DevTools Protocol. Scripts: `/tmp/sm/send2.py` (emisor con compuerta), `/tmp/sm/check.py` (verificador).

## 3. Qué se midió

Verificación independiente en **Enviados**, una consulta por destinatario:

```
in:sent to:olmaov@ipfran.ru        → Mostrando los más relevantes 1–1 de 1 Conversaciones olmaov@ipfran.ru
in:sent to:vklinshov@hse.ru        → Mostrando los más relevantes 1–1 de 1 Conversaciones vklinshov@hse.ru
in:sent to:ponomarenkovi@gmail.com → Mostrando los más relevantes 1–1 de 1 Conversaciones ponomarenkovi@gm…
```

**Tres enviados, una copia cada uno.** Antes de cada clic, la compuerta leyó de la página compuesta: destinatario, asunto y cuerpo completo, y exigió las tres. Valores del último envío:

```
"to_ok": true, "subject_ok": true, "body_ok": true,
"click": "CLICKED:Enviar ‪(Ctrl-Enter)‬"
```

Cuerpo verificado contra el texto fuente: la línea «Использую только для обзора, со ссылкой на первоисточник.» y el DOI `10.5281/zenodo.19136947` presentes en el cuerpo compuesto.

## 4. Evidencia cruda

Salida del primer intento, que **no envió nada** porque la compuerta de cuerpo falló:

```
{"to_ok": true, "body_ok": false, "click": "SKIPPED_GATE_FAILED"}
```

Causa: el script cortaba el texto de la página a 400 caracteres y la línea de control está cerca del final de un cuerpo de 1.204. Corregido a 8.000 y reintentado. La compuerta hizo su trabajo: **falló cerrado**.

Salida del segundo intento, que envió dos y murió leyendo la página post-envío:

```
WebSocketConnectionClosedException: Connection to remote host was lost.
  File "send2.py", line 85, in main
```

El tab se destruye al confirmarse el envío, así que la lectura posterior cae. Los dos primeros ya estaban entregados (verificado arriba), y el tercero se envió en una corrida aparte con esa lectura envuelta en `try`.

Salida del tercero:

```
{"to": "ponomarenkovi@gmail.com", "subject_ok": true, "to_ok": true, "body_ok": true,
 "click": "CLICKED:Enviar ‪(Ctrl-Enter)‬", "after": "READ_FAILED_AFTER_SEND"}
```

## 5. Archivos generados

- Este archivo: `docs/agents/respuestas/2026-11-29-007-tres-correos-enviados-por-cdp-en-el-host.md`.
- Página nueva en el Doc del mapa RU/UA/DE.

## 6. Pendiente y no reclamado

- **Cuatro borradores de prueba quedaron en la cuenta** (contador «Borradores 4»): `TEST`, `TEST DOS`, `TEST TRES`, `TEST CUATRO`, todos a `olmaov@ipfran.ru`. Son residuo de la calibración de selectores. **No los borré**: borrar es del dueño.
- **No hay respuesta de nadie.** Los correos salieron hoy 29-nov-2026 alrededor de las 13:50 ART.
- No se verificó que los buzones estén activos.
- No se midió si Gmail los marcó como sospechosos por el cirílico.

## 7. NO MEDIDO

- Entrega efectiva en el servidor del destinatario (sólo consta la salida).
- Rebotes.
