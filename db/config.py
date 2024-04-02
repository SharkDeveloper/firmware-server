"""Database config."""

from os import getenv

from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Database connection variables
DATABASE_USERNAME = getenv("DB_USER")
DATABASE_PASSWORD = getenv("DB_PASS")
DATABASE_HOST = getenv("DB_HOST")
DATABASE_PORT = getenv("DB_PORT")
DATABASE_TABLE = getenv("DB_TABLE")
DB_DRIVER = getenv("DB_DRIVER")

SQLALCHEMY_DATABASE_URI = f"{DB_DRIVER}://{DATABASE_USERNAME}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_TABLE}"

# Reset data after each run
CLEANUP_DATA = False
