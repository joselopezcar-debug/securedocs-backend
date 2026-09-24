from app.models.user import RolEnum

# Matriz RBAC definida en las especificaciones del laboratorio
RBAC_PERMISSIONS = {
    RolEnum.ADMINISTRADOR: {
        "CREAR", "CONSULTAR", "MODIFICAR", "ELIMINAR",
        "APROBAR", "VER_AUDITORIA", "GESTIONAR_USUARIOS", "ASIGNAR_ROLES"
    },
    RolEnum.GERENTE: {
        "CREAR", "CONSULTAR", "MODIFICAR", "ELIMINAR", "APROBAR", "VER_AUDITORIA"
    },
    RolEnum.SUPERVISOR: {
        "CREAR", "CONSULTAR", "MODIFICAR", "APROBAR"
    },
    RolEnum.EMPLEADO: {
        "CREAR", "CONSULTAR", "MODIFICAR"
    },
    RolEnum.AUDITOR: {
        "CONSULTAR", "VER_AUDITORIA"
    },
    RolEnum.INVITADO: {
        "CONSULTAR"
    }
}

def check_rbac_permission(rol: RolEnum, accion: str) -> bool:
    """Valida si el rol tiene asignada la operación solicitada."""
    permisos_del_rol = RBAC_PERMISSIONS.get(rol, set())
    return accion.upper() in permisos_del_rol
