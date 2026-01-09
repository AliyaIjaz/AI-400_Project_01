"""Database configuration and session management."""

from sqlmodel import create_engine, Session, SQLModel
from typing import Generator
from app.config import settings


# Create database engine
engine = create_engine(
    settings.database_url,
    echo=settings.db_echo,
    connect_args=settings.db_connect_args
)


def create_db_and_tables():
    """Create database tables."""
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """
    Dependency to get database session.

    Usage with FastAPI:
        @app.get("/items")
        def get_items(session: Session = Depends(get_session)):
            ...
    """
    with Session(engine) as session:
        yield session
