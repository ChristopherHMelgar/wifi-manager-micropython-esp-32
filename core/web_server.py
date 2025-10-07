import socket
import ujson
import ure

class WebServer:
    def __init__(self, host="0.0.0.0", port=80):
        self.host = host
        self.port = port
        self.routes = {}

    # ✅ Decorador seguro
    def route(self, path):
        def decorator(func):
            self.routes[path] = func
            return func
        return decorator

    # ✅ Inicia el servidor HTTP
    def start(self):
        s = socket.socket()
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((self.host, self.port))
        s.listen(1)
        print("🌐 Servidor iniciado en http://%s:%s" % (self.host, self.port))

        while True:
            conn, addr = s.accept()
            req = conn.recv(1024).decode()
            path = self._path(req)
            print("📥 Petición desde", addr, "→", path)
            handler = self.routes.get(path)

            if handler:
                try:
                    body = handler(req)
                except Exception as e:
                    print("⚠️ Error en handler:", e)
                    body = self._html("<h1>Error interno</h1><p>%s</p>" % str(e), 500)
            else:
                body = self._html("<h1>404 Not Found</h1><p>Ruta no registrada</p>", 404)

            try:
                conn.send(body)
            except Exception as e:
                print("⚠️ Error enviando respuesta:", e)
            finally:
                conn.close()

    # ======================
    # Métodos auxiliares
    # ======================

    def _path(self, req):
        try:
            return req.split(" ")[1].split("?")[0]
        except:
            return "/"

    def query(self, req):
        try:
            qs = req.split(" ")[1].split("?", 1)[1]
        except:
            return {}
        out = {}
        for kv in qs.split("&"):
            if "=" in kv:
                k, v = kv.split("=", 1)
                out[self._dec(k)] = self._dec(v)
        return out

    def _dec(self, s):
        return s.replace("%20", " ").replace("%2F", "/").replace("%3A", ":").replace("%40", "@")

    # ======================
    # Respuestas HTTP
    # ======================

    def _html(self, content, code=200):
        # 🚫 No usamos formateo con %, concatenamos todo
        response = (
            "HTTP/1.1 " + str(code) + " OK\r\n"
            "Content-Type: text/html; charset=utf-8\r\n\r\n"
            + content
        )
        return response.encode("utf-8")

    def _json(self, data, code=200):
        # 🚫 Sin %, mismo estilo
        body = ujson.dumps(data)
        response = (
            "HTTP/1.1 " + str(code) + " OK\r\n"
            "Content-Type: application/json; charset=utf-8\r\n\r\n"
            + body
        )
        return response.encode("utf-8")
