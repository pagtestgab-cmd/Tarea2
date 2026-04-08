import requests

def prueba_get():
    respuesta = requests.get("http://127.0.0.1:8000/libros")
    print(respuesta.json(), respuesta.status_code)

def prueba_error():
    respuesta = requests.get("http://127.0.0.1:8000/libro/99")
    print(respuesta.json(), respuesta.status_code)

def prueba_post_params():
    respuesta = requests.post("http://127.0.0.1:8000/libro", params={"titulo": "Nuevo libro"})
    print(respuesta.json(), respuesta.status_code)

def prueba_post_json():
    respuesta = requests.post("http://127.0.0.1:8000/libro-body",
                              json={"titulo": "Libro JSON", "autor": "Autor X", "paginas": 200})
    print(respuesta.json(), respuesta.status_code)
