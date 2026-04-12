# Importación de la librería requests
# Esta librería permite que el cliente (pruebas.py) haga peticiones HTTP a la API
import requests

# Función para probar el endpoint GET /libros
# Verifica que la API responde correctamente con el mensaje de bienvenida
def prueba_get():
    respuesta = requests.get("http://127.0.0.1:8000/libros")
    # Imprime el contenido JSON devuelto por el servidor y el código de estado HTTP
    print(respuesta.json(), respuesta.status_code)

# Se ejecuta la función inmediatamente
prueba_get()

# Función para probar el manejo de error 404 en /libro/{id}
# Se consulta un ID inexistente (99) para comprobar que el servidor devuelve el error
def prueba_error():
    respuesta = requests.get("http://127.0.0.1:8000/libro/99")
    # Imprime el detalle del error y el código de estado (404 Not Found)
    print(respuesta.json(), respuesta.status_code)

# Se ejecuta la función inmediatamente
prueba_error()

# Función para probar el endpoint POST /libro con parámetros (query params)
# Envía un título como parámetro y el servidor lo agrega a la "biblioteca"
def prueba_post_params():
    respuesta = requests.post("http://127.0.0.1:8000/libro", params={"titulo": "Nuevo libro"})
    # Imprime la respuesta JSON con el nuevo ID y título, además del código de estado
    print(respuesta.json(), respuesta.status_code)

# Se ejecuta la función inmediatamente
prueba_post_params()

# Función para probar el endpoint POST /libro-body con datos en formato JSON
# Envía un objeto JSON con título, autor y páginas, que el servidor recibe y valida
def prueba_post_json():
    respuesta = requests.post("http://127.0.0.1:8000/libro-body",
                              json={"titulo": "Sin novedad en el frente", 
                                    "autor": "Erich Maria Remarque", 
                                    "paginas": 200})
    # Imprime la respuesta JSON validada y el código de estado (201 Created)
    print(respuesta.json(), respuesta.status_code)

# Se ejecuta la función inmediatamente
prueba_post_json()
