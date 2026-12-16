
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# SQLite database location
DATABASE_URL = "sqlite:///./amr_database.db"

# Create database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Create database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for database models
class Base(DeclarativeBase):
    pass


# Function to connect database with API
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


print("AMR database configuration completed!")
# Import models
import models

# Create all database tables
Base.metadata.create_all(bind=engine)

print("AMR database tables created successfully!")