from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import settings


class Base(DeclarativeBase):
    pass


def get_engine():
    """
    Lazily create engine.
    Does NOT connect until first use.
    """
    return create_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True,
        echo=False,
        future=True,
    )


engine = get_engine()

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


# ------------------------------------------------
# FASTAPI DATABASE DEPENDENCY
# ------------------------------------------------

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()