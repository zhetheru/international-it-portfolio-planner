from collections.abc import Generator
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATABASE_DIRECTORY = PROJECT_ROOT / "database"
DATABASE_PATH = DATABASE_DIRECTORY / "meridian_portfolio.db"

# Ensure the local database folder exists before SQLite creates the file.
DATABASE_DIRECTORY.mkdir(parents=True, exist_ok=True)

DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    """Base class for all Meridian SQLAlchemy database models."""


def get_db() -> Generator[Session, None, None]:
    """
    Provide a database session for future FastAPI routes.

    The session is always closed after the request or operation finishes.
    """
    database_session = SessionLocal()

    try:
        yield database_session
    finally:
        database_session.close()