from datetime import datetime
from app.models.user import User, RolEnum, EstadoUsuarioEnum, TipoContratoEnum
from app.models.document import Document, EstadoDocumentoEnum
from app.models.environment import Environment

class ABACEngine:
    @staticmethod
    def evaluate_policies(user: User, doc: Document, action: str, env: Environment) -> tuple[bool, str]:
        """
        Evalúa secuencialmente las 8 políticas ABAC.
        Retorna (True/False, "Motivo de la decisión").
        """
        
        # Política 7 — Estado del usuario
        if user.estado != EstadoUsuarioEnum.ACTIVO:
            return False, "Política 7 Denegada: El usuario no se encuentra ACTIVO."

        # Política 8 — Invitados
        if user.rol == RolEnum.INVITADO or user.tipo_contrato == TipoContratoEnum.EXTERNO:
            es_externo = user.tipo_contrato == TipoContratoEnum.EXTERNO
            es_confidencialidad_valida = doc.nivel_confidencialidad <= 1
            es_publicado = doc.estado == EstadoDocumentoEnum.PUBLICADO
            
            if not (es_externo and es_confidencialidad_valida and es_publicado):
                return False, "Política 8 Denegada: Los invitados solo acceden a documentos PUBLICADOS con confidencialidad <= 1."

        # Política 1 — Departamento
        # Un empleado solo consulta/opera sobre documentos de su propio departamento
        if user.rol == RolEnum.EMPLEADO and user.departamento != doc.departamento:
            return False, f"Política 1 Denegada: El departamento del usuario ({user.departamento}) no coincide con el del documento ({doc.departamento})."

        # Política 2 — Nivel de seguridad
        if user.nivel_seguridad < doc.nivel_confidencialidad:
            return False, f"Política 2 Denegada: Nivel de seguridad del usuario ({user.nivel_seguridad}) es menor a la confidencialidad del documento ({doc.nivel_confidencialidad})."

        # Política 3 — Propiedad
        # Un empleado solo modifica documentos que él creó (excepto GERENTE y ADMINISTRADOR)
        if action.upper() == "MODIFICAR":
            if user.rol not in [RolEnum.GERENTE, RolEnum.ADMINISTRADOR]:
                if user.id != doc.propietario:
                    return False, "Política 3 Denegada: Solo el propietario o roles Gerente/Admin pueden modificar este documento."

        # Política 4 — Horario
        # Documentos nivel >= 4 solo se consultan entre 08:00 y 18:00
        if doc.nivel_confidencialidad >= 4:
            try:
                hora_peticion = datetime.strptime(env.hora, "%H:%M").time()
                hora_inicio = datetime.strptime("08:00", "%H:%M").time()
                hora_fin = datetime.strptime("18:00", "%H:%M").time()
                
                if not (hora_inicio <= hora_peticion <= hora_fin):
                    return False, f"Política 4 Denegada: Acceso fuera de horario permitido (08:00 - 18:00) para documentos confidenciales."
            except ValueError:
                return False, "Formato de hora de entorno inválido. Se espera HH:MM."

        # Política 5 — País
        # Documentos de operaciones de Perú solo consultables desde Perú
        if doc.pais == "PERU" and user.pais != "PERU":
            return False, "Política 5 Denegada: Documentos de Perú solo pueden ser accedidos por usuarios de Perú."

        # Política 6 — Dispositivo
        # Confidencialidad 4 o 5 requiere dispositivo CORPORATIVO
        if doc.nivel_confidencialidad >= 4 and env.dispositivo.upper() != "CORPORATIVO":
            return False, "Política 6 Denegada: Documentos nivel >= 4 requieren ingresar desde un dispositivo CORPORATIVO."

        return True, "Todas las políticas ABAC fueron cumplidas con éxito."
