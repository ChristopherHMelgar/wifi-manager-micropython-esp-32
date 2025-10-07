from core.config_manager import ConfigManager
from core.wifi_service import WiFiService
from core.web_server import WebServer
from ui.templates import home, networks_list, info_page, signal_bars
from machine import Timer
import os

config = ConfigManager()
wifi   = WiFiService()

def restart_soon(ms=3000):
    def cb(t):
        import machine
        machine.reset()
    Timer(-1).init(period=ms, mode=Timer.ONE_SHOT, callback=cb)

def start_setup_server():
    ip = wifi.start_ap("ESP32_Setup")
    server = WebServer()

    @server.route("/")
    def root(req):
        # Permitir volver con ?ssid=X desde /networks
        q = server.query(req)
        return server._html(home(message="Elige tu red y guarda la contraseña.", ssid=q.get("ssid","")))

    @server.route("/networks")
    def networks(req):
        # cada visita (o con ?refresh=1) re-escanea
        nets = wifi.scan()
        items = []
        for n in nets:
            lock = "🔒" if n["locked"] else "🔓"
            bars = signal_bars(n["rssi"])
            # cada caja es link que vuelve al home con ?ssid=...
            items.append(
                '<a class="box row" href="/?ssid=%s">'
                '<div><strong>%s</strong><div class="small">%s dBm</div></div>'
                '<div class="badge">%s %s</div>'
                '</a>' % (n["ssid"], n["ssid"], n["rssi"], lock, bars)
            )
        return server._html(networks_list("".join(items) or "<p class='small center'>No se encontraron redes.</p>"))

    @server.route("/save")
    def save(req):
        q = server.query(req)
        ssid = (q.get("ssid") or "").strip()
        pwd  = q.get("password") or ""
        if not ssid:
            return server._html("<h3>⚠️ SSID vacío</h3><a href='/'>Volver</a>", 400)
        config.save({"ssid": ssid, "password": pwd})
        html = "<h3>✅ Guardado. Reiniciando…</h3><p class='small'>Intentaremos conectarnos a <b>%s</b>.</p>" % ssid
        restart_soon(1500)
        return server._html(html)

    @server.route("/info")
    def info(req):
        return server._html(info_page())

    print("AP activo: %s, servidor en http://%s" % ("ESP32_Setup", ip))
    server.start()

# ORQUESTACIÓN
if config.exists():
    creds = config.load()
    try:
        ok = wifi.connect(creds.get("ssid"), creds.get("password"), timeout=18)
    except OSError as e:
        ok = False
    if ok:
        import main  # corre tu app
    else:
        start_setup_server()
else:
    start_setup_server()
