from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from core.config import settings
from sqlalchemy.orm import Session

# Creates DB engine
#
# pool_pre_ping prevents stale connections (production must-have)

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True
)

# Each request gets its own DB session
#
# Prevents accidental writes

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
