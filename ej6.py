import json

# Base de datos en memoria
libros = [
    {"id": 1, "titulo": "1984", "autor": "George Orwell", "anio": 1949}
]

def app(environ, start_response):
    path = environ.get("PATH_INFO", "")
    method = environ.get("REQUEST_METHOD", "GET")

    # a) LISTAR LIBROS → GET /libros
    if path == "/libros" and method == "GET":
        start_response("200 OK", [("Content-Type", "application/json")])
        return [json.dumps(libros).encode("utf-8")]

    # b) REGISTRAR LIBRO → POST /libros
    elif path == "/libros" and method == "POST":
        try:
            length = int(environ.get("CONTENT_LENGTH", 0))
            body = environ["wsgi.input"].read(length)
            data = json.loads(body)

            # Validación de campos
            if not all(k in data for k in ("titulo", "autor", "anio")):
                start_response("400 Bad Request", [("Content-Type", "application/json")])
                return [json.dumps({"error": "Faltan campos obligatorios"}).encode("utf-8")]

            nuevo_libro = {
                "id": len(libros) + 1,
                "titulo": data["titulo"],
                "autor": data["autor"],
                "anio": data["anio"]
            }

            libros.append(nuevo_libro)

            start_response("201 Created", [("Content-Type", "application/json")])
            return [json.dumps(nuevo_libro).encode("utf-8")]

        except Exception:
            start_response("400 Bad Request", [("Content-Type", "application/json")])
            return [json.dumps({"error": "JSON inválido"}).encode("utf-8")]

    # c) CONSULTAR LIBRO POR ID → GET /libros/<id>
    elif path.startswith("/libros/") and method == "GET":
        try:
            libro_id = int(path.split("/")[-1])
            libro = next((l for l in libros if l["id"] == libro_id), None)

            if libro:
                start_response("200 OK", [("Content-Type", "application/json")])
                return [json.dumps(libro).encode("utf-8")]
            else:
                start_response("404 Not Found", [("Content-Type", "application/json")])
                return [json.dumps({"error": "Libro no encontrado"}).encode("utf-8")]

        except ValueError:
            start_response("400 Bad Request", [("Content-Type", "application/json")])
            return [json.dumps({"error": "ID inválido"}).encode("utf-8")]

    # Ruta no válida
    else:
        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"404 - Recurso no encontrado"]