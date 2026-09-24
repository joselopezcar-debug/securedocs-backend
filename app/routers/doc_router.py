from fastapi import APIRouter, HTTPException, status
from typing import Optional
from app.models.document import Document, EstadoDocumentoEnum
from app.models.environment import Environment
from app.database.db_store import USERS_DB, DOCUMENTS_DB, save_audit_log
from app.security.evaluator import evaluate_access

router = APIRouter(prefix="/documentos", tags=["Documentos"])

def build_environment(ip: str, ubicacion: str, dispositivo: str, hora: str) -> Environment:
    return Environment(
        hora=hora,
        fecha="2026-09-23",
        direccion_ip=ip,
        ubicacion=ubicacion,
        dispositivo=dispositivo
    )

@router.get("/")
def listar_documentos():
    return DOCUMENTS_DB

@router.get("/{doc_id}")
def consultar_documento(
    doc_id: int,
    user_id: int,
    hora_entorno: str = "10:30",
    dispositivo_entorno: str = "CORPORATIVO",
    ubicacion_entorno: str = "PERU",
    ip_entorno: str = "192.168.1.1"
):
    user = next((u for u in USERS_DB if u.id == user_id), None)
    doc = next((d for d in DOCUMENTS_DB if d.id == doc_id), None)

    if not user or not doc:
        raise HTTPException(status_code=404, detail="Usuario o documento no encontrado")

    env = build_environment(ip_entorno, ubicacion_entorno, dispositivo_entorno, hora_entorno)
    accion = "CONSULTAR"

    autorizado, resultado, motivo = evaluate_access(user, doc, accion, env)
    save_audit_log(user.correo, f"documento-{doc.id}", accion, resultado, motivo)

    if not autorizado:
        raise HTTPException(status_code=403, detail={"resultado": resultado, "motivo": motivo})

    return {"documento": doc, "autorizacion": resultado, "motivo": motivo}

@router.post("/")
def crear_documento(
    titulo: str,
    descripcion: str,
    departamento: str,
    nivel_confidencialidad: int,
    user_id: int,
    hora_entorno: str = "10:30",
    dispositivo_entorno: str = "CORPORATIVO",
    ubicacion_entorno: str = "PERU",
    ip_entorno: str = "192.168.1.1"
):
    user = next((u for u in USERS_DB if u.id == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    nuevo_doc = Document(
        id=len(DOCUMENTS_DB) + 501,
        titulo=titulo,
        descripcion=descripcion,
        propietario=user.id,
        departamento=departamento,
        nivel_confidencialidad=nivel_confidencialidad,
        estado=EstadoDocumentoEnum.PENDIENTE,
        pais=user.pais,
        fecha_creacion="2026-09-23"
    )

    env = build_environment(ip_entorno, ubicacion_entorno, dispositivo_entorno, hora_entorno)
    accion = "CREAR"

    autorizado, resultado, motivo = evaluate_access(user, nuevo_doc, accion, env)
    save_audit_log(user.correo, f"documento-{nuevo_doc.id}", accion, resultado, motivo)

    if not autorizado:
        raise HTTPException(status_code=403, detail={"resultado": resultado, "motivo": motivo})

    DOCUMENTS_DB.append(nuevo_doc)
    return {"mensaje": "Documento creado con éxito", "documento": nuevo_doc}

@router.put("/{doc_id}")
def modificar_documento(
    doc_id: int,
    user_id: int,
    nuevo_titulo: str,
    hora_entorno: str = "10:30",
    dispositivo_entorno: str = "CORPORATIVO",
    ubicacion_entorno: str = "PERU",
    ip_entorno: str = "192.168.1.1"
):
    user = next((u for u in USERS_DB if u.id == user_id), None)
    doc = next((d for d in DOCUMENTS_DB if d.id == doc_id), None)

    if not user or not doc:
        raise HTTPException(status_code=404, detail="Usuario o documento no encontrado")

    env = build_environment(ip_entorno, ubicacion_entorno, dispositivo_entorno, hora_entorno)
    accion = "MODIFICAR"

    autorizado, resultado, motivo = evaluate_access(user, doc, accion, env)
    save_audit_log(user.correo, f"documento-{doc.id}", accion, resultado, motivo)
    
    if not autorizado:
        raise HTTPException(status_code=403, detail={"resultado": resultado, "motivo": motivo})
        
    doc.titulo = nuevo_titulo
    return {"mensaje": "Documento modificado con éxito", "documento": doc}

@router.delete("/{doc_id}")
def eliminar_documento(
    doc_id: int,
    user_id: int,
    hora_entorno: str = "10:30",
    dispositivo_entorno: str = "CORPORATIVO",
    ubicacion_entorno: str = "PERU",
    ip_entorno: str = "192.168.1.1"
):
    user = next((u for u in USERS_DB if u.id == user_id), None)
    doc = next((d for d in DOCUMENTS_DB if d.id == doc_id), None)

    if not user or not doc:
        raise HTTPException(status_code=404, detail="Usuario o documento no encontrado")

    env = build_environment(ip_entorno, ubicacion_entorno, dispositivo_entorno, hora_entorno)
    accion = "ELIMINAR"

    autorizado, resultado, motivo = evaluate_access(user, doc, accion, env)
    save_audit_log(user.correo, f"documento-{doc.id}", accion, resultado, motivo)

    if not autorizado:
        raise HTTPException(status_code=403, detail={"resultado": resultado, "motivo": motivo})

    DOCUMENTS_DB.remove(doc)
    return {"mensaje": "Documento eliminado con éxito", "doc_id": doc_id}

@router.post("/{doc_id}/aprobar")
def aprobar_documento(
    doc_id: int,
    user_id: int,
    hora_entorno: str = "10:30",
    dispositivo_entorno: str = "CORPORATIVO",
    ubicacion_entorno: str = "PERU",
    ip_entorno: str = "192.168.1.1"
):
    user = next((u for u in USERS_DB if u.id == user_id), None)
    doc = next((d for d in DOCUMENTS_DB if d.id == doc_id), None)

    if not user or not doc:
        raise HTTPException(status_code=404, detail="Usuario o documento no encontrado")

    env = build_environment(ip_entorno, ubicacion_entorno, dispositivo_entorno, hora_entorno)
    accion = "APROBAR"

    autorizado, resultado, motivo = evaluate_access(user, doc, accion, env)
    save_audit_log(user.correo, f"documento-{doc.id}", accion, resultado, motivo)

    if not autorizado:
        raise HTTPException(status_code=403, detail={"resultado": resultado, "motivo": motivo})

    doc.estado = EstadoDocumentoEnum.APROBADO
    return {"mensaje": "Documento aprobado con éxito", "documento": doc}
