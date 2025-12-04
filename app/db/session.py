from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# Using synchronous SQLAlchemy to avoid async driver complications.
# DATABASE_URL should be like: postgresql+psycopg://user:pass@host:5432/dbname
engine = create_engine(settings.DATABASE_URL, future=True)

# Use session maker to create scoped sessions
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

def get_db():
    """Dependency: provide a DB session, and ensure it's closed after use."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
