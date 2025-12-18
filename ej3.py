from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class MiServidor(BaseHTTPRequestHandler):

    def do_GET(self):
        # Ruta raíz → HTML estático
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()

            html = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>Servidor Python</title>
            </head>
            <body>
                <h1>Servidor HTTP en Python</h1>
                <p>Ruta /</p>
                <p>Ir a <a href="/saludo">/saludo</a></p>
            </body>
            </html>
            """
            self.wfile.write(html.encode("utf-8"))

        # Ruta /saludo → JSON
        elif self.path == "/saludo":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            data = {"msg": "Hola"}
            self.wfile.write(json.dumps(data).encode("utf-8"))

        # Ruta no encontrada (PLUS)
        else:
            self.send_response(404)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"404 - Recurso no encontrado")


# Crear servidor
server = HTTPServer(("localhost", 8000), MiServidor)
print("Servidor corriendo en http://localhost:8000")
server.serve_forever()