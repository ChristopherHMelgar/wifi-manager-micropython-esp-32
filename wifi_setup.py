# import network
# import socket
# import json

# def start_hotspot():
#     ap = network.WLAN(network.AP_IF)
#     ap.active(True)
#     ap.config(essid="ESP32_Setup", authmode=network.AUTH_OPEN)
#     print("📶 Punto de acceso activo:", ap.ifconfig())

#     html = """<!DOCTYPE html>
# <html>
#   <head><title>Configuración WiFi</title></head>
#   <body>
#     <h2>Conectar a WiFi</h2>
#     <form action="/save" method="get">
#       SSID: <input name="ssid"><br>
#       Password: <input name="password" type="password"><br>
#       <input type="submit" value="Conectar">
#     </form>
#   </body>
# </html>
# """

#     s = socket.socket()
#     s.bind(('0.0.0.0', 80))
#     s.listen(1)

#     while True:
#         conn, addr = s.accept()
#         req = conn.recv(1024).decode()
#         if "/save?" in req:
#             # Extraer SSID y password del query
#             try:
#                 params = req.split(" ")[1].split("?")[1]
#                 data = {}
#                 for kv in params.split("&"):
#                     k, v = kv.split("=")
#                     data[k] = v.replace("%20", " ")

#                 with open("config.json", "w") as f:
#                     json.dump(data, f)

#                 conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
#                 conn.send("<h3>✅ Datos guardados. Reiniciando...</h3>")
#                 conn.close()
#                 import machine
#                 machine.reset()
#             except Exception as e:
#                 conn.send("HTTP/1.1 400 Bad Request\r\n\r\nError: " + str(e))
#         else:
#             conn.send("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
#             conn.send(html)
#         conn.close()
