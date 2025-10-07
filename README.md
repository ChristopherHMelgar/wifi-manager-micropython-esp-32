# 🌐 ESP32 Wi-Fi Setup Portal (MicroPython)

Proyecto para crear un **portal de configuración Wi-Fi** en un **ESP32** usando **MicroPython**, diseñado bajo principios **SOLID** con separación clara entre lógica, red y presentación (HTML UI).  
Permite que el usuario:
- Conecte el ESP32 a una red Wi-Fi existente.
- Escanee redes disponibles desde el navegador.
- Guarde credenciales y reinicie automáticamente.
- Muestre información del dispositivo desde `/info`.

---

## 🧠 Estructura general del proyecto

```text
ESP32/
├── boot.py # Punto de entrada, inicia setup o main
├── main.py # App principal (si ya hay Wi-Fi configurado)
├── core/
│ ├── config_manager.py # Manejo del archivo config.json
│ ├── web_server.py # Servidor HTTP básico (sin dependencias)
│ └── wifi_service.py # Manejo de Wi-Fi STA/AP y escaneo
└── ui/
└── templates.py # HTML y CSS embebido, layout responsivo
```

---

## 🧩 Funcionalidades principales

| Componente | Descripción |
|-------------|--------------|
| **boot.py** | Orquesta el flujo: si hay config → conecta a Wi-Fi, sino inicia modo AP y lanza el portal. |
| **wifi_service.py** | Controla el Wi-Fi (modo estación, modo AP, escaneo). |
| **web_server.py** | Mini servidor HTTP nativo, sin dependencias externas. |
| **templates.py** | Contiene el HTML y CSS del portal web, usando `.format()` para evitar errores con `%`. |
| **config_manager.py** | Guarda y carga las credenciales Wi-Fi desde `config.json` en la flash del ESP32. |

---

## 🧰 Requisitos

### 🔹 Hardware
- **ESP32-WROOM-32D** (o compatible con MicroPython)
- Cable USB
- PC con Windows/macOS/Linux

### 🔹 Software
| Programa | Versión recomendada | Descripción |
|-----------|--------------------|--------------|
| **Python** | 3.11 o superior | Necesario para herramientas CLI y esptool |
| **PIP** | 23+ | Administrador de paquetes |
| **esptool.py** | 4.7+ | Para flashear MicroPython |
| **MicroPython firmware** | v1.24.1 | Compatible con ESP32 (genérico) |
| **Visual Studio Code** | Última versión | Entorno de trabajo |
| **Pymakr** | 2.22.5 | Extensión para subir y ejecutar código en el ESP32 |

---

## ⚙️ Instalación paso a paso

### 1️⃣ Instalar dependencias
```
pip install esptool
```

### 2️⃣ Descargar firmware MicroPython

👉 Desde la web oficial:
https://micropython.org/download/ESP32/

Ejemplo del archivo:
esp32-2024-11-29-v1.24.1.bin

### 3️⃣ Flashear el ESP32

Conectá el ESP32 por USB y ejecutá:

```
esptool.py --port COM7 erase_flash
esptool.py --chip esp32 --port COM7 --baud 460800 write_flash -z 0x1000 esp32-2024-11-29-v1.24.1.bin
```

Reemplazá COM7 por el puerto que te corresponda (en Linux/Mac suele ser /dev/ttyUSB0)

### 4️⃣ Verificar instalación

Conectate por REPL (en VSCode con Pymakr o en Thonny) y deberías ver:

```
MicroPython v1.24.1 on 2024-11-29; Generic ESP32 module with ESP32
Type "help()" for more information.
```

## 🧱 Configurar entorno de trabajo en VS Code

1. Instalar la extensión Pymakr (versión 2.22.5).

2. Crear una carpeta con la estructura anterior.

3. Conectar el ESP32 (Pymakr detectará el puerto automáticamente).

4. Verificar conexión con:

```
[Pymakr] Connected to COM7
```

5. Subir todos los archivos (Upload Project o Ctrl+Alt+U).

## 🚀 Ejecución
### Primera vez (sin config.json)

- El ESP32 inicia en modo Access Point (AP).

- Crea una red Wi-Fi:

```
SSID: ESP32_Setup
IP: 192.168.4.1
```

- Conectate desde tu celular o PC.

- Abrí en el navegador:
👉 http://192.168.4.1

### Ahí verás el portal:

- Botón “Buscar redes” → /networks

- Lista de redes disponibles (con señal y candado)

- Seleccionás una → vuelve a / con el SSID elegido

- Ingresás contraseña y presionás “Guardar y conectar”

- El dispositivo guarda config.json y se reinicia automáticamente.

### Luego del reinicio

- El ESP32 intenta conectarse a la red guardada.

- Si se conecta → ejecuta main.py.

- Si falla → vuelve al modo setup.

## 📁 Archivo config.json

Guardado automáticamente en la flash:

```
{
  "ssid": "TuRedWiFi",
  "password": "TuContraseña"
}
```
