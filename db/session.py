from typing import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from utils.minio_manager import MinIOService

from .config import (
    SQLALCHEMY_DATABASE_URI,
    MINIO_ACCESS_KEY,
    MINIO_SECRET_KEY,
    MINIO_HOST,
    MINIO_API_PORT,
)

# Create database engine
engine = create_engine(SQLALCHEMY_DATABASE_URI, echo=False)

# Create database session
session_factory = sessionmaker(bind=engine)


def get_session() -> Generator[Session, None, None]:
    with session_factory() as session:
        yield session


# Create MinIO service
def get_minio_service() -> Generator[MinIOService, None, None]:
    minio_db = MinIOService(
        MINIO_ACCESS_KEY, MINIO_SECRET_KEY, MINIO_HOST, MINIO_API_PORT
    )
    return minio_db
