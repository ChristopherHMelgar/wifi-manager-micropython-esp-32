"""
main.py
---------
Lógica principal de la aplicación.
Se ejecuta solo cuando ya hay conexión Wi-Fi activa.
Cumple con el principio de única responsabilidad (S de SOLID).
"""

import urequests
import time

def get_time():
    """Obtiene la hora actual desde un servicio HTTP simple."""
    try:
        response = urequests.get("http://worldtimeapi.org/api/ip")
        if response.status_code == 200:
            data = response.json()
            print("🕒 Hora actual:", data["datetime"])
        else:
            print("⚠️ Error HTTP:", response.status_code)
        response.close()
    except Exception as e:
        print("❌ Error de red:", e)

def main_loop():
    """Bucle principal de la aplicación."""
    print("🚀 Aplicación iniciada. Ejecutando tareas periódicas...")
    while True:
        get_time()
        time.sleep(10)

if __name__ == "__main__":
    main_loop()
