import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Load .env file
load_dotenv()

# Read database URL
database_url = os.getenv("DATABASE_URL")
print("hello world")
print("HI")
title = "FastAPI Blog"


# Create database engine
engine = create_engine(database_url)

# Create database engine
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


Base = declarative_base() 