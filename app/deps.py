from collections.abc import Generator
from sqlalchemy.orm import Session
from app.db import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Provides a database session per request.
    Does NOT connect until actually used.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()