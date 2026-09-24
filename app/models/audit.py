from pydantic import BaseModel

class AuditLog(BaseModel):
    usuario: str
    recurso: str
    accion: str
    fecha: str
    resultado: str         # "PERMITIDO" o "DENEGADO"
    motivo: str            # Explicación clara de por qué se autorizó o denegó
