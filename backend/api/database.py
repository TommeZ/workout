from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQL_ALCHEMY_DATABASE_URL = "sqlite:///annotator_app.db"

engine = create_engine(
    SQL_ALCHEMY_DATABASE_URL,  # Database to connect to
    connect_args={"check_same_thread": False},  # Allows connections across threads
)

SessionLocal = sessionmaker(
    autocommit=False,  # Manually commit changes
    autoflush=False,  # Don't automatically flush changes before queries
    bind=engine,  # Bind sessions to the database engine
)

Base = declarative_base()
