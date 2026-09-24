from pydantic import BaseModel

class Environment(BaseModel):
    hora: str              # Formato "HH:MM", ej: "10:30"
    fecha: str             # Formato "YYYY-MM-DD"
    direccion_ip: str
    ubicacion: str         # País desde donde se conecta
    dispositivo: str       # "CORPORATIVO" o "PERSONAL"
