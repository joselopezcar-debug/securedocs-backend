from pydantic import BaseModel, EmailStr
from enum import Enum
from typing import Optional

class RolEnum(str, Enum):
    ADMINISTRADOR = "ADMINISTRADOR"
    GERENTE = "GERENTE"
    SUPERVISOR = "SUPERVISOR"
    EMPLEADO = "EMPLEADO"
    AUDITOR = "AUDITOR"
    INVITADO = "INVITADO"

class TipoContratoEnum(str, Enum):
    INTERNO = "INTERNO"
    EXTERNO = "EXTERNO"

class EstadoUsuarioEnum(str, Enum):
    ACTIVO = "ACTIVO"
    SUSPENDIDO = "SUSPENDIDO"
    INACTIVO = "INACTIVO"

class User(BaseModel):
    id: int
    nombre: str
    correo: str
    rol: RolEnum
    departamento: str
    nivel_seguridad: int
    pais: str
    tipo_contrato: TipoContratoEnum
    estado: EstadoUsuarioEnum
