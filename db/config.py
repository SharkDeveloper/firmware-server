"""Database config."""

from os import getenv

from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Database connection variables
DATABASE_USERNAME = getenv("POSTGRES_USER")
DATABASE_PASSWORD = getenv("POSTGRES_PASSWORD")
DATABASE_HOST = getenv("POSTGRES_HOST")
DATABASE_PORT = getenv("POSTGRES_PORT")
DATABASE_TABLE = getenv("POSTGRES_DB")
DB_DRIVER = getenv("POSTGRES_DRIVER")

SQLALCHEMY_DATABASE_URI = f"{DB_DRIVER}://{DATABASE_USERNAME}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_TABLE}"

# MinIO connection variables
MINIO_ACCESS_KEY = getenv("MINIO_ACCESS_KEY")
MINIO_SECRET_KEY = getenv("MINIO_SECRET_KEY")
MINIO_API_PORT = getenv("MINIO_API_PORT")
MINIO_HOST = getenv("MINIO_HOST")

# Reset data after each run
CLEANUP_DATA = False
