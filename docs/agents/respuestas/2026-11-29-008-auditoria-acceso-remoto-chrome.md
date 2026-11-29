# 2026-11-29-008 · El binding local de Chrome está bien, pero `--remote-allow-origins=*` y un relay sin auth en 172.17.0.1:9226 dan control total del navegador a cualquier contenedor del bridge

## 1. Pedido

«Revisá la seguridad del acceso remoto a Chrome.» Auditoría del canal que se usó hoy para enviar los tres correos.

## 2. Herramientas y máquina

- **Máquina:** el host (`Linux conectarigualdad 4.19.0-27`, Debian 4.19.316-1), vía servicio `host` del gateway. Usuario `estudiante`.
- **Lectura:** `ss -ltnp`, `/proc/7864/cmdline`, `/proc/8037/cmdline`, `docker inspect`, `ls -l`, handshake WebSocket crudo con `python3` desde 172.17.0.1.
- No se modificó nada. No se mató ningún proceso.

## 3. Lo medido

### PASS: el binding de Chrome es correcto

```
/usr/bin/google-chrome --remote-debugging-port=9225 --remote-debugging-address=127.0.0.1
  --remote-allow-origins=* --disable-blink-features=AutomationControlled
  --user-data-dir=/home/estudiante/brain-chrome-profile
```

```
LISTEN 0 10 127.0.0.1:9225 0.0.0.0:* users:(("chrome",pid=7864,fd=83))
```

Sólo loopback. La LAN no lo alcanza: `wlan0` es `192.168.1.4/24` y ni 9225 ni 9226 escuchan ahí. Archivos sensibles con permisos correctos:

```
drwxr-xr-x 37 estudiante estudiante   4096 nov 29 13:49 /home/estudiante/brain-chrome-profile
-rw-------  1 estudiante estudiante 229376 nov 29 13:56 .../Default/Cookies
-rw-------  1 estudiante estudiante  40960 nov  3 22:51 .../Default/Login Data
```

### FAIL 1: `--remote-allow-origins=*`

Ese flag apaga el control de origen que Chrome puso justamente para esto. Sin él, Chrome rechaza el WebSocket de DevTools si el `Origin` no está permitido; con `*`, acepta cualquiera. Consecuencia: **una página web abierta en ese perfil puede hablar con `ws://127.0.0.1:9225` y manejar el navegador**, incluida la lectura de cookies de sesión. En la sesión de hoy conté más de una docena de pestañas autenticadas (Gmail de `profeabrahamm@gmail.com`, Upwork, Workana, Outlier, Mindrift, micro1, OpenTrain).

*Nota de honestidad:* lo del flag es semántica documentada del propio Chrome, no lo verifiqué explotándolo con una página hostil. Lo que sí verifiqué abajo es que no hay ninguna autenticación.

### FAIL 2: relay sin auth de 9226 a 9225

```
python3 -c import socket... s.bind(('172.17.0.1',9226)); s.listen(10)
  t.connect(('127.0.0.1',9225))   # reenvío crudo, sin auth, sin log
```

Handshake crudo, sin header `Origin`, sin token:

```
HTTP/1.1 101 WebSocket Protocol Handshake
```

Y `/json/version` por el relay devuelve `Chrome/140.0.7339.127` y un `webSocketDebuggerUrl` vivo. O sea: **quien alcance 172.17.0.1:9226 maneja el navegador entero.** No es poético, lo probé desde un contenedor cualquiera del bridge y respondió.

### FAIL 3: la vecindad del bridge

```
brain-env   -> bridge
multi-tor   -> bridge
freellmapi  -> bridge
```

Los tres ven 172.17.0.1:9226. `freellmapi` es un proxy de API con superficie de red y `multi-tor` es un proxy: comprometer cualquiera de los dos entrega Gmail. Los contenedores deliberadamente vulnerables (`astra-min-juice`, `astra-min-dvwa`) **no** están en el bridge sino en `astra-lab-min_lab_net` (10.10.30.0/24), así que por ahora no llegan; es un detalle que cambia si alguien los mueve de red.

### Contexto que agrava

- Chrome lleva `1-01:12:46` corriendo: la sesión estuvo expuesta todo ese tiempo.
- El relay es un `python3 -c` ad hoc: sin unidad systemd, sin cron, sin log, sin kill switch. No sobrevive un reinicio, pero tampoco deja rastro de quién lo usó.
- Sin reglas de firewall legibles para `estudiante` (`iptables -S INPUT` no devuelve nada con `sudo -n`). No pude verificar si hay filtro; se declara NO MEDIDO.

## 4. Remediación, en orden de impacto

1. **Sacar `--remote-allow-origins=*`.** Si hace falta el puerto, `--remote-allow-origins=http://127.0.0.1:<puerto-del-proxy>`. Mejor: `--remote-debugging-pipe` en lugar de puerto, que no expone TCP.
2. **Matar el relay 9226.** Si un contenedor necesita CDP, que sea con token y proxy autenticado, no un `socket` pelado.
3. **Mover `freellmapi` y `multi-tor` a su propia red.** No compartir bridge con el navegador con sesiones.
4. **Perfil separado para automatización.** El perfil con Gmail y seis bolsas de trabajo no debería ser el que tiene CDP abierto.
5. **Regla `DOCKER-USER`** que bloquee `172.17.0.0/16 -> 172.17.0.1:9226`.
6. **Rotar sesiones.** Las cookies de ese perfil fueron alcanzables por tres contenedores durante un día. Cambiar contraseñas y cerrar sesiones remotas en Gmail, Upwork y Workana es lo prudente, no lo paranoico.

## 5. Archivos generados

- Este archivo: `docs/agents/respuestas/2026-11-29-008-auditoria-acceso-remoto-chrome.md`.
- Página en el Doc del mapa RU/UA/DE.

## 6. NO MEDIDO

- Si hubo acceso no autorizado: no revisé logs de conexión al 9225/9226 (no existen, el relay no loguea) ni historial de Chrome.
- Reglas de firewall reales.
- Si el flag `--remote-allow-origins=*` es explotable con una página hostil concreta en este perfil: es documentado, no reproducido acá.
- Contenido exacto de cada pestaña; sólo leí títulos y URLs.
