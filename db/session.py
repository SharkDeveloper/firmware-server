from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from .config import SQLALCHEMY_DATABASE_URI

# Create database engine
engine = create_engine(SQLALCHEMY_DATABASE_URI, echo=False)

# Create database session
session_factory = sessionmaker(bind=engine)


def get_session() -> Generator[Session, None, None]:
    with session_factory() as session:
        yield session
