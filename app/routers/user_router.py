from fastapi import APIRouter, HTTPException
from typing import List
from app.models.user import User
from app.database.db_store import USERS_DB

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.get("/")
def listar_usuarios():
    return USERS_DB

@router.get("/{user_id}")
def obtener_usuario(user_id: int):
    user = next((u for u in USERS_DB if u.id == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user

@router.post("/")
def crear_usuario(usuario: User):
    USERS_DB.append(usuario)
    return {"mensaje": "Usuario creado con éxito", "usuario": usuario}
