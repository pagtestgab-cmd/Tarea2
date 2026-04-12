# Importaciones necesarias de FastAPI y Pydantic
from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

# Inicialización de la aplicación FastAPI
app = FastAPI()

# Endpoint GET en la ruta /libros
# Sirve como punto de entrada para verificar que la API está activa
@app.get("/libros")
def obtener_libros():
    return {"mensaje": "Bienvenido a la API de libros, un gusto verte por aquí"}

# Diccionario que simula una base de datos de para los libros
biblioteca = {
    0: "Halo the flood",
    1: "Guerra de los mundos",
    2: "Metro 2033",
    3: "Alita the battle Angel"
}

# Endpoint GET con parámetro de ruta
# Permite obtener un libro por su ID
@app.get("/libro/{id}")
def obtener_libro(id: int):
    if id in biblioteca:
        # Si el ID existe, devuelve el libro
        return {"id": id, "titulo": biblioteca[id]}
    else:
        # Si el ID no existe, lanza un error 404 
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "id": id,
                "error": "Libro no encontrado",
                "tip": "Verifica que el ID exista en la biblioteca"
            }
        )

# Endpoint POST para agregar un libro
# Recibe un título como parámetro y lo guarda en el diccionario
@app.post("/libro")
def agregar_libro(titulo: str):
    nuevo_id = len(biblioteca)  # El ID se genera contando los elementos existentes
    biblioteca[nuevo_id] = titulo
    return {"id": nuevo_id, "titulo": titulo, "mensaje": "Libro agregado correctamente"}

# Modelo de respuesta con Pydantic
# Define la estructura de datos que se devolverá en ciertos endpoints
class LibroRespuesta(BaseModel):
    id: int
    titulo: str
    autor: str | None = None  # Campo opcional
    paginas: int | None = None  # Campo opcional

# Endpoint POST que usa un modelo de respuesta
# Crea un libro y devuelve un objeto estructurado según LibroRespuesta
@app.post("/libro-modelo", response_model=LibroRespuesta,
          status_code=status.HTTP_201_CREATED)
def crear_libro(titulo: str, autor: str = "Desconocido", paginas: int = 100):
    nuevo_id = len(biblioteca)
    biblioteca[nuevo_id] = titulo
    return {"id": nuevo_id, "titulo": titulo, "autor": autor, "paginas": paginas}

# Modelo con validaciones usando Field
# Se asegura que el ID sea mayor o igual a 0 y que el título tenga mínimo 3 caracteres
class LibroValidado(BaseModel):
    id: int = Field(ge=0)
    titulo: str = Field(min_length=3)
    autor: str | None = None

# Modelo para recibir datos desde el body (JSON)
# Define los campos que el cliente debe enviar
class LibroEntrada(BaseModel):
    titulo: str
    autor: str
    paginas: int

# Endpoint POST que recibe datos en formato JSON
# Usa LibroEntrada como entrada y devuelve una respuesta validada
@app.post("/libro-body", response_model=LibroValidado,
          status_code=status.HTTP_201_CREATED)
def crear_libro_body(libro: LibroEntrada):
    nuevo_id = len(biblioteca)
    biblioteca[nuevo_id] = libro.titulo
    return {"id": nuevo_id, "titulo": libro.titulo, "autor": libro.autor}
