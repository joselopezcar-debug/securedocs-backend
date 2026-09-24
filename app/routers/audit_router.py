from fastapi import APIRouter
from app.database.db_store import AUDIT_LOGS_DB

router = APIRouter(prefix="/auditoria", tags=["Auditoría"])

@router.get("/")
def obtener_auditoria():
    return {
        "total_registros": len(AUDIT_LOGS_DB),
        "logs": AUDIT_LOGS_DB
    }
