from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

@app.get("/libros")
def obtener_libros():
    return {"mensaje": "Bienvenido a la API de libros"}

biblioteca = {
    0: "El Principito",
    1: "Cien años de soledad",
    2: "1984"
}

@app.get("/libro/{id}")
def obtener_libro(id: int):
    if id in biblioteca:
        return {"id": id, "titulo": biblioteca[id]}
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "id": id,
                "error": "Libro no encontrado",
                "tip": "Verifica que el ID exista en la biblioteca"
            }
        )

@app.post("/libro")
def agregar_libro(titulo: str):
    nuevo_id = len(biblioteca)
    biblioteca[nuevo_id] = titulo
    return {"id": nuevo_id, "titulo": titulo, "mensaje": "Libro agregado correctamente"}

class LibroRespuesta(BaseModel):
    id: int
    titulo: str
    autor: str | None = None
    paginas: int | None = None

@app.post("/libro-modelo", response_model=LibroRespuesta,
          status_code=status.HTTP_201_CREATED)
def crear_libro(titulo: str, autor: str = "Desconocido", paginas: int = 100):
    nuevo_id = len(biblioteca)
    biblioteca[nuevo_id] = titulo
    return {"id": nuevo_id, "titulo": titulo, "autor": autor, "paginas": paginas}

class LibroValidado(BaseModel):
    id: int = Field(ge=0)
    titulo: str = Field(min_length=3)
    autor: str | None = None

class LibroEntrada(BaseModel):
    titulo: str
    autor: str
    paginas: int

@app.post("/libro-body", response_model=LibroValidado,
          status_code=status.HTTP_201_CREATED)
def crear_libro_body(libro: LibroEntrada):
    nuevo_id = len(biblioteca)
    biblioteca[nuevo_id] = libro.titulo
    return {"id": nuevo_id, "titulo": libro.titulo, "autor": libro.autor}

