"""Backward-compatible aliases for database session imports."""

from app.db.database import (
    Base,
    SessionLocal,
    close_database,
    engine,
    get_db,
    initialize_database,
)

get_session = get_db
AsyncSessionLocal = SessionLocal

__all__ = [
    "AsyncSessionLocal",
    "Base",
    "SessionLocal",
    "close_database",
    "engine",
    "get_db",
    "get_session",
    "initialize_database",
]
