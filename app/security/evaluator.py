from app.models.user import User
from app.models.document import Document
from app.models.environment import Environment
from app.security.rbac_engine import check_rbac_permission
from app.security.abac_engine import ABACEngine

def evaluate_access(user: User, doc: Document, action: str, env: Environment) -> tuple[bool, str, str]:
    """
    Evaluación combinada en 2 etapas:
    RBAC -> ABAC -> Decisión Final
    
    Retorna: (autorizado: bool, resultado: str, motivo: str)
    """
    # 1. Validación RBAC
    rbac_ok = check_rbac_permission(user.rol, action)
    if not rbac_ok:
        return False, "DENEGADO", f"Permiso RBAC denegado: El rol '{user.rol.value}' no puede realizar la acción '{action}'."

    # 2. Validación ABAC
    abac_ok, motivo_abac = ABACEngine.evaluate_policies(user, doc, action, env)
    if not abac_ok:
        return False, "DENEGADO", f"Permiso ABAC denegado: {motivo_abac}"

    # Éxito en ambas etapas
    return True, "PERMITIDO", "Acceso AUTORIZADO por RBAC y ABAC."
