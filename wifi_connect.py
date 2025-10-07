# import network
# import json
# import time

# def connect_wifi():
#     try:
#         with open("config.json") as f:
#             cfg = json.load(f)
#     except:
#         print("⚠️ No hay config guardada.")
#         return False

#     ssid = cfg.get("ssid")
#     password = cfg.get("password")

#     wlan = network.WLAN(network.STA_IF)
#     wlan.active(True)
#     wlan.connect(ssid, password)

#     print("🔄 Conectando a", ssid)
#     for _ in range(20):
#         if wlan.isconnected():
#             print("✅ Conectado:", wlan.ifconfig())
#             return True
#         time.sleep(1)

#     print("❌ No se pudo conectar.")
#     return False
