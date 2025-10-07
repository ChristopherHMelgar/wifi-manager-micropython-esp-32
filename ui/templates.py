def layout(body, title="Configurar Wi-Fi"):
    html = """<!doctype html><html><head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{}</title>
<style>
:root{{--pri:#0a74d7;}}
body{{font-family:system-ui,Arial;margin:0;background:#f5f7fa;color:#223;}}
.container{{max-width:480px;margin:16px auto;padding:16px;}}
.card{{background:#fff;border-radius:14px;box-shadow:0 6px 18px rgba(0,0,0,.08);padding:20px;}}
h1{{margin:0 0 6px 0;font-size:26px}}
p.muted{{margin:4px 0 16px;color:#667}}
.btn{{display:block;width:100%;padding:12px 14px;border-radius:10px;border:0;background:var(--pri);color:#fff;font-weight:600}}
.btn.secondary{{background:#eef;border:1px solid #ccd;color:#234}}
.input,select{{width:100%;padding:11px 12px;border:1px solid #ccd;border-radius:10px}}
.box{{border:1px solid #e2e6ef;border-radius:12px;padding:12px;margin:8px 0;background:#fff}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:8px}}
.badge{{font-size:12px;padding:2px 6px;border-radius:6px;border:1px solid #ccd;background:#f6f8fc}}
.small{{font-size:12px;color:#778}}
.center{{text-align:center}}
.mt8{{margin-top:8px}}.mt12{{margin-top:12px}}.mt16{{margin-top:16px}}
</style></head><body><div class="container">{}</div></body></html>"""
    return html.format(title, body)


def home(message="", ssid=""):
    body = """
<div class="card">
  <h1>Configurar Wi-Fi</h1>
  <p class="muted">%s</p>
  <a class="btn" href="/networks">🔍 Buscar redes</a>
  <div class="mt12">
    <label class="small">Red seleccionada</label>
    <input class="input" value="%s" placeholder="(ninguna)" readonly>
  </div>
  <div class="mt8">
    <label class="small">Contraseña</label>
    <input class="input" type="password" id="pwd" placeholder="Introduce la contraseña">
  </div>
  <button class="btn mt12" onclick="save()">Guardar y conectar</button>
  <a class="btn secondary mt8" href="/info">ℹ️ Información</a>
  <p id="status" class="small mt12"></p>
</div>
<script>
function q(n){return document.querySelector(n)}
function get(name){const p=new URLSearchParams(location.search);return p.get(name)||""}
const ssid = get("ssid"); if (ssid) { document.querySelector('.input').value = ssid }
function save(){
  const s = document.querySelector('.input').value.trim();
  const p = q('#pwd').value;
  if(!s){ q('#status').textContent="Selecciona una red primero"; return;}
  q('#status').textContent="Guardando...";
  fetch(`/save?ssid=${encodeURIComponent(s)}&password=${encodeURIComponent(p)}`)
    .then(r=>r.text()).then(html=>document.body.innerHTML=html);
}
</script>
""" % (message or "Conecta tu dispositivo a tu Wi-Fi para continuar.", ssid or "")
    return layout(body, "Configurar Wi-Fi")

def networks_list(items_html):
    body = """
<div class="card">
  <div class="row">
    <h1 style="margin:0">Redes disponibles</h1>
    <a class="btn small" style="width:auto;padding:8px 10px" href="/networks?refresh=1">⟳ Refrescar</a>
  </div>
  %s
  <a class="btn secondary mt16" href="/">⬅ Volver</a>
</div>
""" % items_html
    return layout(body, "Redes Wi-Fi")

def info_page():
    body = """
<div class="card">
  <h1>Información del producto</h1>
  <p class="muted">Modelo: ESP32 WROOM • Firmware: MicroPython • Setup vía Access Point.</p>
  <ul class="small">
    <li>Solo redes 2.4 GHz.</li>
    <li>Los datos se guardan cifrados en la flash (puedes borrarlos desde el modo setup).</li>
    <li>Soporte: example@tu-marca.com</li>
  </ul>
  <a class="btn mt12" href="/">Entendido</a>
</div>
"""
    return layout(body, "Información")

def signal_bars(rssi):
    # rssi ~ -30 (excelente) a -90 (muy débil)
    if rssi >= -55: return "▇▇▇▇"
    if rssi >= -65: return "▇▇▇▁"
    if rssi >= -75: return "▇▇▁▁"
    return "▇▁▁▁"
