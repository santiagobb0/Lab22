from wsgiref.simple_server import make_server
from ej5 import app

with make_server("localhost", 8000, app) as server:
    print("Servidor WSGI corriendo en http://localhost:8000")
    server.serve_forever()