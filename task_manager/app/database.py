from sqlmodel import create_engine, Session, SQLModel
from .config import settings


# Create engine using DATABASE_URL from environment variables
engine = create_engine(settings.database_url, echo=settings.debug)


def create_db_and_tables():
    """Create database tables."""
    SQLModel.metadata.create_all(engine)


def get_db():
    """Dependency to get database session."""
    with Session(engine) as session:
        yield session
