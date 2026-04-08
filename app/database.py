import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

load_dotenv()

# Use the URL from your .env file
DATABASE_URL = os.getenv("DATABASE_URL")

# Engine: The physical connection to Postgres
engine = create_engine(DATABASE_URL)

# SessionLocal: A factory to create new database sessions for every request
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base: The class that all our SQL tables will inherit from
Base = declarative_base()

# Dependency: Opens a DB connection, gives it to the API, then closes it automatically
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()