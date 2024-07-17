"""authentication config."""

from os import getenv

from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

JWT_SECRET_KEY = getenv("JWT_SECRET_KEY")
JWT_TOKEN_ALGORITHM = getenv("JWT_TOKEN_ALGORITHM")
JWT_ACCESS_TOKEN_EXPIRE_MINUTES = getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES")
