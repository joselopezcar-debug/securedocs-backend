from datetime import datetime
from app.models.user import User, RolEnum, TipoContratoEnum, EstadoUsuarioEnum
from app.models.document import Document, EstadoDocumentoEnum

# 1. Usuarios precargados por defecto
USERS_DB = [
    User(
        id=25,
        nombre="Carlos Ruiz",
        correo="carlos.ruiz@techcorp.com",
        rol=RolEnum.SUPERVISOR,
        departamento="FINANZAS",
        nivel_seguridad=3,
        pais="PERU",
        tipo_contrato=TipoContratoEnum.INTERNO,
        estado=EstadoUsuarioEnum.ACTIVO
    ),
    User(
        id=26,
        nombre="Ana Torres",
        correo="ana.torres@techcorp.com",
        rol=RolEnum.EMPLEADO,
        departamento="RRHH",
        nivel_seguridad=2,
        pais="PERU",
        tipo_contrato=TipoContratoEnum.INTERNO,
        estado=EstadoUsuarioEnum.ACTIVO
    ),
    User(
        id=28,
        nombre="Pedro Gomez",
        correo="pedro.gomez@techcorp.com",
        rol=RolEnum.EMPLEADO,
        departamento="FINANZAS",
        nivel_seguridad=3,
        pais="PERU",
        tipo_contrato=TipoContratoEnum.INTERNO,
        estado=EstadoUsuarioEnum.ACTIVO
    )
]

# 2. Documentos precargados por defecto
DOCUMENTS_DB = [
    Document(
        id=501,
        titulo="Presupuesto Anual",
        descripcion="Documento financiero 2027",
        propietario=25,
        departamento="FINANZAS",
        nivel_confidencialidad=3,
        estado=EstadoDocumentoEnum.PENDIENTE,
        pais="PERU",
        fecha_creacion="2026-09-23"
    ),
    Document(
        id=502,
        titulo="Estrategia Corporativa",
        descripcion="Plan estratégico reservado",
        propietario=25,
        departamento="FINANZAS",
        nivel_confidencialidad=4,  # Confidencial: Requiere horario 08:00 - 18:00
        estado=EstadoDocumentoEnum.PENDIENTE,
        pais="PERU",
        fecha_creacion="2026-09-23"
    )
]

# 3. Base de datos de auditoría
AUDIT_LOGS_DB = []

def save_audit_log(usuario: str, recurso: str, accion: str, resultado: str, motivo: str):
    log = {
        "usuario": usuario,
        "recurso": recurso,
        "accion": accion,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "resultado": resultado,
        "motivo": motivo
    }
    AUDIT_LOGS_DB.append(log)
