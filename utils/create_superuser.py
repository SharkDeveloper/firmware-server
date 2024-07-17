from db.database import Database
from models.users import User
from auth.security import pwd_context
from db.session import session_factory

from sqlalchemy.orm import Session
from fastapi import Depends

from dotenv import load_dotenv
from os import getenv


load_dotenv()

SUPERUSER_LOGIN = getenv("SUPERUSER_LOGIN")
SUPERUSER_PASSWORD = getenv("SUPERUSER_PASSWORD")


def create_superuser() -> None:
    db = Database(session=session_factory())
    user = User(login=SUPERUSER_LOGIN, hashed_password=SUPERUSER_PASSWORD, is_superuser=True)
    hashed_password = str(pwd_context.hash(user.hashed_password))
    result = db.register_user( user, hashed_password)
    if not result:
        print("Superuser already exists")
    else:
        print("First superuser created")
    

if __name__ == "__main__":
    create_superuser()
