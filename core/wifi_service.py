import network, time

AUTH_OPEN = 0  # MicroPython authmode

class WiFiService:
    def __init__(self):
        self.sta = network.WLAN(network.STA_IF)
        self.ap  = network.WLAN(network.AP_IF)

    def connect(self, ssid, password, timeout=15):
        if not ssid or not ssid.strip():
            raise OSError("Wifi SSID Invalid")
        self.ap.active(False)
        self.sta.active(True)
        self.sta.connect(ssid, password or "")
        t0 = time.ticks_ms()
        while not self.sta.isconnected():
            if time.ticks_diff(time.ticks_ms(), t0) > timeout*1000:
                return False
            time.sleep(0.5)
        print("✅", self.sta.ifconfig())
        return True

    def start_ap(self, ssid="ESP32_Setup"):
        self.sta.active(False)
        self.ap.active(True)
        self.ap.config(essid=ssid, authmode=AUTH_OPEN)
        return self.ap.ifconfig()[0]

    def scan(self):
        self.sta.active(True)
        nets = self.sta.scan()  # (ssid,bssid,channel,rssi,authmode,hidden)
        out = []
        for n in nets:
            out.append({
                "ssid": n[0].decode(),
                "rssi": n[3],
                "locked": n[4] != AUTH_OPEN
            })
        # ordenar por señal desc
        out.sort(key=lambda x: x["rssi"], reverse=True)
        return out
