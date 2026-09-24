from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from app.database.db_store import USERS_DB
from app.auth.jwt_handler import create_access_token

router = APIRouter(prefix="/auth", tags=["Autenticación"])

class LoginRequest(BaseModel):
    correo: str

@router.post("/login")
def login(request: LoginRequest):
    # Buscar usuario por correo
    user = next((u for u in USERS_DB if u.correo == request.correo), None)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Crear Token con los datos y atributos del usuario
    token_data = {
        "user_id": user.id,
        "correo": user.correo,
        "rol": user.rol,
        "departamento": user.departamento
    }
    token = create_access_token(token_data)

    return {
        "access_token": token,
        "token_type": "bearer",
        "usuario": user
    }
