from datetime import datetime, timedelta

from fastapi.testclient import TestClient

from app.main import app
from app.database import init_db


client = TestClient(app)


def setup_module() -> None:
    init_db()


def create_user(role: str = "athlete") -> int:
    payload = {
        "full_name": f"Test {role}",
        "email": f"{role}-{datetime.utcnow().timestamp()}@example.com",
        "role": role,
    }
    response = client.post("/users", json=payload)
    assert response.status_code == 201, response.text
    return response.json()["id"]


def test_create_session_and_attendance_flow():
    trainer_id = create_user(role="trainer")
    athlete_id = create_user(role="athlete")

    session_payload = {
        "title": "Entrenamiento matutino",
        "description": "Sesión de intervalos",
        "capacity": 1,
        "start_time": (datetime.utcnow() + timedelta(days=1)).isoformat(),
        "location": "Parque Central",
        "trainer_id": trainer_id,
    }

    session_response = client.post("/sessions", json=session_payload)
    assert session_response.status_code == 201, session_response.text
    session_id = session_response.json()["id"]

    attendance_response = client.post(
        f"/sessions/{session_id}/attendance", json={"athlete_id": athlete_id}
    )
    assert attendance_response.status_code == 201

    # capacity reached
    athlete_2 = create_user(role="athlete")
    full_response = client.post(
        f"/sessions/{session_id}/attendance", json={"athlete_id": athlete_2}
    )
    assert full_response.status_code == 400
    assert full_response.json()["detail"] == "Session capacity reached"
