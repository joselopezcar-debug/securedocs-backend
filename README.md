# SecureDocs - API de Gestión de Expedientes (RBAC + ABAC)

API REST desarrollada en Python FastAPI para la gestión segura de documentos empresariales mediante autorización dinámica centralizada en dos etapas (RBAC y ABAC) con registro síncrono de auditoría.

## 🚀 Despliegue en la Nube
- **Servidor:** AWS EC2 (Ubuntu 24.04 LTS)
- **IP Pública:** `18.212.219.84`
- **Puerto:** `8000`
- **Swagger UI:** `http://18.212.219.84:8000/docs`

## 🛠️ Requisitos e Instalación Local
- Python 3.10+
- Virtualenv

```bash
# 1. Clonar repositorio
git clone [https://github.com/TU_USUARIO/securedocs-backend.git](https://github.com/TU_USUARIO/securedocs-backend.git)
cd securedocs-backend

# 2. Crear y activar entorno virtual
python3 -m venv venv
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Iniciar servidor de desarrollo
uvicorn app.main:app --host 0.0.0.0 --port 8000

```
## Diagrama de Arquitectura

```mermaid
graph TD
    Client[Cliente / Swagger UI / App Web] -->|HTTP REST Request| API[Amazon EC2 - FastAPI App]
    
    subgraph FastAPI_App [Backend - SecureDocs]
        API --> Evaluator[Evaluador Centralizado - evaluator.py]
        
        subgraph Motor_Seguridad [Motor de Seguridad Desacoplado]
            Evaluator -->|Fase 1| RBAC[RBAC Engine - rbac_engine.py]
            RBAC -->|Permitido| ABAC[ABAC Engine - abac_engine.py]
            RBAC -->|Denegado| Audit[Modulo Auditoria]
            ABAC -->|Evalúa 8 Políticas| Audit
        end
        
        Audit -->|Graba Registro| DB[(Base de Datos DB_STORE)]
        ABAC -->|Permitido| DB
    end
