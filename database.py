from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

database_url ="postgresql://postgres:postgres@localhost/blogdb"

engine = create_engine(database_url)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


Base = declarative_base() 