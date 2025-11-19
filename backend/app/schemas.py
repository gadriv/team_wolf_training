from __future__ import annotations

from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

from .models import UserRole


class UserBase(BaseModel):
    full_name: str
    email: EmailStr
    role: UserRole = UserRole.ATHLETE
    country: Optional[str] = None
    date_of_birth: Optional[date] = None
    physical_condition: Optional[str] = None
    medical_conditions: Optional[str] = None
    training_preferences: Optional[str] = None
    national_id: Optional[str] = Field(default=None, max_length=32)
    profile_photo_url: Optional[str] = None
    strava_profile: Optional[str] = None
    garmin_profile: Optional[str] = None


class UserCreate(UserBase):
    pass


class UserRead(UserBase):
    id: int

    class Config:
        from_attributes = True


class TrainingSessionBase(BaseModel):
    title: str
    description: Optional[str] = None
    capacity: int = Field(ge=1, le=200)
    start_time: datetime
    location: Optional[str] = None
    trainer_id: int


class TrainingSessionCreate(TrainingSessionBase):
    pass


class TrainingSessionRead(TrainingSessionBase):
    id: int

    class Config:
        from_attributes = True


class AttendanceCreate(BaseModel):
    athlete_id: int


class AttendanceRead(BaseModel):
    id: int
    athlete_id: int
    session_id: int
    created_at: datetime

    class Config:
        from_attributes = True
