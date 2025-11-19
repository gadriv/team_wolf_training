# Team Wolf Training

Plataforma multiplataforma para que atletas y entrenadores gestionen entrenamientos, asistencia, retos internos e integraciones
con apps deportivas.

## Documentación inicial
- [Plan del proyecto](docs/PROJECT_PLAN.md)
- [Arquitectura del sistema](docs/SYSTEM_ARCHITECTURE.md)

## Backend API (FastAPI)
Se agregó un microservicio inicial en `backend/` con FastAPI + SQLModel para manejar:
- Registro y consulta de usuarios (roles atleta/entrenador).
- Creación y listado de sesiones de entrenamiento.
- Registro de asistencia con validación de cupos.

### Requisitos
- Python 3.11+

### Instalación y ejecución
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Pruebas
```bash
cd backend
pytest
```

## Próximos pasos
1. Completar wireframes/UI y flujos detallados.
2. Extender la API con autenticación, pagos y sincronizaciones (Strava/Garmin).
3. Preparar repositorios de frontend (React Native/React) y backend con CI/CD.
4. Definir esquema de base de datos y contratos API (OpenAPI) más completos.
