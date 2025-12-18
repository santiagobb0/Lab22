from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class SumaServidor(BaseHTTPRequestHandler):

    def do_POST(self):
        # Solo aceptamos POST en cualquier ruta
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        
        try:
            data = json.loads(body)
            a = data.get("a")
            b = data.get("b")

            # Validar que a y b sean números
            if isinstance(a, (int, float)) and isinstance(b, (int, float)):
                resultado = a + b
                respuesta = {"resultado": resultado}

                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps(respuesta).encode('utf-8'))
            else:
                # Error: a o b no son números
                self.send_response(400)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                error = {"error": "Los campos 'a' y 'b' deben ser números"}
                self.wfile.write(json.dumps(error).encode('utf-8'))

        except json.JSONDecodeError:
            # Error: JSON inválido
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            error = {"error": "JSON inválido"}
            self.wfile.write(json.dumps(error).encode('utf-8'))

    def do_GET(self):
        # Para evitar errores, devolvemos 404 para GET
        self.send_response(404)
        self.end_headers()


# Crear y correr servidor
server = HTTPServer(("localhost", 8000), SumaServidor)
print("Servidor corriendo en http://localhost:8000")
server.serve_forever()