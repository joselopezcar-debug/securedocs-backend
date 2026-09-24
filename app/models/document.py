from pydantic import BaseModel
from enum import Enum
from datetime import datetime

class EstadoDocumentoEnum(str, Enum):
    PENDIENTE = "PENDIENTE"
    APROBADO = "APROBADO"
    PUBLICADO = "PUBLICADO"

class Document(BaseModel):
    id: int
    titulo: str
    descripcion: str
    propietario: int  # ID del usuario propietario
    departamento: str
    nivel_confidencialidad: int
    estado: EstadoDocumentoEnum
    pais: str
    fecha_creacion: str
