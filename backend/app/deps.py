from __future__ import annotations

from sqlmodel import Session

from .database import get_session


def db_session() -> Session:
    """Provide a database session dependency."""
    yield from get_session()
