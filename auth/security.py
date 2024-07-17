from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import jwt
from jwt.exceptions import InvalidTokenError
from passlib.context import CryptContext
from typing import Optional
import datetime

from .config import JWT_SECRET_KEY, JWT_TOKEN_ALGORITHM
from db.database import Database
from models.users import User
from .schemas import TokenData


# Create a cryptographic context for password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Проверяет, соответствует ли заданное безопасное пароль хеш-паролю.

    Args:
        plain_password (str): Безопасное пароль для проверки.
        hashed_password (str): Хешированный пароль для сравнения.

    Returns:
        bool: True, если безопасное пароль соответствует хешированному паролю, в противном случае False.
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Возвращает хешированный пароль для заданного безопасного пароля.

    Args:
        password (str): Безопасное пароль для хеширования.

    Returns:
        str: Хешированный пароль.
    """
    return pwd_context.hash(password)


async def authenticate_user(
    login: str, password: str, db: Session = Depends(Database)
) -> Optional[User]:
    """
    Аутентифицирует пользователя с заданным именем пользователя и паролем.

    Args:
        login (str): Имя пользователя.
        password (str): Пароль.
        db (Session): Сессия базы данных.

    Returns:
        Optional[User]: Аутентифицированный пользователь, если успешно, в противном случае None.
    """
    user = db.get_user_by_login(login)
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user


async def create_access_token(
    data: dict, expires_delta: Optional[datetime.timedelta] = None
) -> str:
    """
    Создает токен доступа для данных.

    Args:
        data (dict): Данные для кодирования в токене.
        expires_delta (Optional[datetime.timedelta], optional): Длительность времени истечения токена.
            По умолчанию None.

    Returns:
        str: Кодированный токен доступа.
    """
    to_encode = data.copy()
    if expires_delta:
        expire = expire = datetime.datetime.now(datetime.timezone.utc) + expires_delta
    else:
        expire = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(
            minutes=15
        )
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=JWT_TOKEN_ALGORITHM)
    return encoded_jwt


async def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(Database)
) -> User:
    """
    Получает текущего пользователя из токена.

    Args:
        token (str, optional): Токен для декодирования. По умолчанию Depends(oauth2_scheme).
        db (Session, optional): Сессия базы данных. По умолчанию Depends(get_db).

    Raises:
        HTTPException: Если токен недействителен или пользователь не найден.

    Returns:
        User: Текущий пользователь.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Не удалось проверить учетные данные",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_TOKEN_ALGORITHM])
        login: str = payload.get("sub")
        all_logins = [user.login for user in db.get_users()]
        if login not in all_logins:
            raise credentials_exception
        token_data = TokenData(login=login)
    except InvalidTokenError:
        raise credentials_exception
    user = db.get_user_by_login(login=token_data.login)
    if not user:
        raise credentials_exception
    return user
