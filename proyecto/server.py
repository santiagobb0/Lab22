from wsgiref.simple_server import make_server
import json
import os

equipos = [
    {"id": 1, "nombre": "Real Madrid", "ciudad": "Madrid", "nivelAtaque": 10, "nivelDefensa": 9},
    {"id": 2, "nombre": "Barcelona", "ciudad": "Barcelona", "nivelAtaque": 9, "nivelDefensa": 8},
    {"id": 3, "nombre": "Melgar", "ciudad": "Arequipa", "nivelAtaque": 5, "nivelDefensa": 4}
]

next_id = 4

def response_json(start_response, status, data):
    start_response(status, [
        ('Content-Type', 'application/json'),
        ('Access-Control-Allow-Origin', '*')
    ])
    return [json.dumps(data).encode('utf-8')]


def response_404(start_response):
    start_response('404 Not Found', [('Content-Type', 'text/plain')])
    return [b'Recurso no encontrado']


def serve_static(start_response, path):
    file_path = os.path.join('static', path.replace('/static/', ''))

    if not os.path.isfile(file_path):
        return response_404(start_response)

    content_type = 'text/plain'
    if file_path.endswith('.html'):
        content_type = 'text/html'
    elif file_path.endswith('.css'):
        content_type = 'text/css'
    elif file_path.endswith('.js'):
        content_type = 'application/javascript'

    start_response('200 OK', [('Content-Type', content_type)])

    with open(file_path, 'rb') as f:
        return [f.read()]

def app(environ, start_response):
    global next_id

    method = environ['REQUEST_METHOD']
    path = environ['PATH_INFO']

    if path.startswith('/static/'):
        return serve_static(start_response, path)
    
    if path == '/equipos' and method == 'GET':
        return response_json(start_response, '200 OK', equipos)

    if path == '/equipos' and method == 'POST':
        try:
            length = int(environ.get('CONTENT_LENGTH', 0))
            body = environ['wsgi.input'].read(length)
            data = json.loads(body)

            nuevo = {
                "id": next_id,
                "nombre": data['nombre'],
                "ciudad": data['ciudad'],
                "nivelAtaque": data['nivelAtaque'],
                "nivelDefensa": data['nivelDefensa']
            }

            equipos.append(nuevo)
            next_id += 1

            return response_json(start_response, '201 Created', nuevo)

        except:
            start_response('400 Bad Request', [('Content-Type', 'text/plain')])
            return [b'JSON invalido']

    if path.startswith('/equipos/') and method == 'GET':
        try:
            equipo_id = int(path.split('/')[-1])
            for eq in equipos:
                if eq['id'] == equipo_id:
                    return response_json(start_response, '200 OK', eq)

            return response_404(start_response)

        except:
            return response_404(start_response)

    return response_404(start_response)

if __name__ == '__main__':
    print("Servidor corriendo en http://localhost:8000")
    with make_server('', 8000, app) as server:
        server.serve_forever()