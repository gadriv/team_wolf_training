from __future__ import annotations

from datetime import date, datetime
from enum import Enum
from typing import List, Optional

from sqlmodel import Field, Relationship, SQLModel


class UserRole(str, Enum):
    ATHLETE = "athlete"
    TRAINER = "trainer"


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    full_name: str
    email: str = Field(unique=True, index=True)
    role: UserRole = Field(default=UserRole.ATHLETE)
    country: Optional[str] = None
    date_of_birth: Optional[date] = None
    physical_condition: Optional[str] = None
    medical_conditions: Optional[str] = None
    training_preferences: Optional[str] = None
    national_id: Optional[str] = Field(default=None, unique=True)
    profile_photo_url: Optional[str] = None
    strava_profile: Optional[str] = None
    garmin_profile: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

    trainings: List["TrainingSession"] = Relationship(back_populates="trainer")
    attendances: List["Attendance"] = Relationship(back_populates="athlete")


class TrainingSession(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    capacity: int = 10
    start_time: datetime
    location: Optional[str] = None
    trainer_id: int = Field(foreign_key="user.id")

    trainer: Optional[User] = Relationship(back_populates="trainings")
    attendances: List["Attendance"] = Relationship(back_populates="session")


class Attendance(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    athlete_id: int = Field(foreign_key="user.id")
    session_id: int = Field(foreign_key="trainingsession.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    athlete: Optional[User] = Relationship(back_populates="attendances")
    session: Optional[TrainingSession] = Relationship(back_populates="attendances")
