from __future__ import annotations

from typing import List

from fastapi import Depends, FastAPI, HTTPException, status
from sqlmodel import Session, select

from .database import init_db
from .deps import db_session
from .models import Attendance, TrainingSession, User, UserRole
from .schemas import (
    AttendanceCreate,
    AttendanceRead,
    TrainingSessionCreate,
    TrainingSessionRead,
    UserCreate,
    UserRead,
)

app = FastAPI(title="Team Wolf Training API", version="0.1.0")


@app.on_event("startup")
def on_startup() -> None:
    init_db()


@app.post("/users", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def create_user(user_in: UserCreate, session: Session = Depends(db_session)) -> User:
    existing_user = session.exec(select(User).where(User.email == user_in.email)).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(**user_in.model_dump())
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@app.get("/users/{user_id}", response_model=UserRead)
def get_user(user_id: int, session: Session = Depends(db_session)) -> User:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.post(
    "/sessions",
    response_model=TrainingSessionRead,
    status_code=status.HTTP_201_CREATED,
)
def create_session(
    session_in: TrainingSessionCreate,
    session: Session = Depends(db_session),
) -> TrainingSession:
    trainer = session.get(User, session_in.trainer_id)
    if not trainer or trainer.role != UserRole.TRAINER:
        raise HTTPException(status_code=400, detail="Trainer not found")

    training_session = TrainingSession(**session_in.model_dump())
    session.add(training_session)
    session.commit()
    session.refresh(training_session)
    return training_session


@app.get("/sessions", response_model=List[TrainingSessionRead])
def list_sessions(session: Session = Depends(db_session)) -> List[TrainingSession]:
    results = session.exec(select(TrainingSession)).all()
    return results


@app.post(
    "/sessions/{session_id}/attendance",
    response_model=AttendanceRead,
    status_code=status.HTTP_201_CREATED,
)
def register_attendance(
    session_id: int,
    attendance_in: AttendanceCreate,
    session: Session = Depends(db_session),
) -> Attendance:
    training_session = session.get(TrainingSession, session_id)
    if not training_session:
        raise HTTPException(status_code=404, detail="Training session not found")

    athlete = session.get(User, attendance_in.athlete_id)
    if not athlete:
        raise HTTPException(status_code=404, detail="Athlete not found")

    current_attendance = session.exec(
        select(Attendance).where(Attendance.session_id == session_id)
    ).all()
    if len(current_attendance) >= training_session.capacity:
        raise HTTPException(status_code=400, detail="Session capacity reached")

    already_registered = session.exec(
        select(Attendance).where(
            Attendance.session_id == session_id,
            Attendance.athlete_id == attendance_in.athlete_id,
        )
    ).first()
    if already_registered:
        raise HTTPException(status_code=400, detail="Athlete already registered")

    attendance = Attendance(session_id=session_id, athlete_id=attendance_in.athlete_id)
    session.add(attendance)
    session.commit()
    session.refresh(attendance)
    return attendance


@app.get(
    "/sessions/{session_id}/attendance",
    response_model=List[AttendanceRead],
)
def list_attendance(session_id: int, session: Session = Depends(db_session)) -> List[Attendance]:
    training_session = session.get(TrainingSession, session_id)
    if not training_session:
        raise HTTPException(status_code=404, detail="Training session not found")

    attendance = session.exec(
        select(Attendance).where(Attendance.session_id == session_id)
    ).all()
    return attendance
