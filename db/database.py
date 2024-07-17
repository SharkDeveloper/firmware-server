from .session import get_session, get_minio_service, MinIOService
from models.firmwares import FirmwareFiles
from models.users import User

from fastapi import Depends
from sqlalchemy.orm import Session
from sqlalchemy import select, delete, update

from datetime import datetime


class Database:
    def __init__(
        self,
        session: Session = Depends(get_session),
        minio_db: MinIOService = Depends(get_minio_service),
    ):
        self.session = session
        self.minio_db = minio_db

    def add_firmware(
        self,
        type: str,
        hardware: str,
        firmware: str,
        description: str,
        hardware_int: int,
        time: datetime,
        filename: str,
        firmware_file: str,
        firmware_file_bytes: bytes,
    ) -> None:
        """
        Добавить прошивуку в базу данных.

        Args:
            type (str): тип прошивки
            hardware (str): hardware прошивки
            firmware (str): версия прошивки
            description (str): описание прошивки
            hardware_int (int): hardware_int прошивки
            time (datetime): время добавления прошивки
            filename (str): название файла прошивки
            firmware_file (str): путь к файлу прошивки
            firmware_file_bytes (bytes): битовые данные прошивки

        Returns:
            None
        """
        url = "firmware/" + filename
        new_firmware = FirmwareFiles(
            type=type,
            hardware=hardware,
            hardware_int=hardware_int,
            firmware=firmware,
            description=description,
            time=time,
            url=url,
        )
        file_format = firmware_file.filename.split(".")[-1]
        if file_format not in self.VALID_FILE_FORMATS:
            raise ValueError(f"Неверный формат файла: {file_format}")
        self.session.add(new_firmware)
        self.session.commit()
        self.minio_db.put_object(
            "firmware", firmware_file.filename, firmware_file_bytes
        )

    def get_firmwares(
        self,
        type: str,
        hardware: str,
    ) -> list[FirmwareFiles]:
        """
        Получить все прошивки из базы данных.

        Args:
            type (str): тип прошивки
            hardware (str): хардвара прошивки

        Returns:
            list[FirmwareFiles]: лист с данными о прошивке
        """
        if type == "all":
            statement = select(FirmwareFiles).limit(100)
            firmwares = self.session.execute(statement).scalars().all()
            return firmwares
        else:
            statement = (
                select(FirmwareFiles)
                .where(
                    FirmwareFiles.type == type,
                    FirmwareFiles.hardware.like(f"{hardware.split('.')[0]}%"),
                )
                .limit(100)
            )
            firmwares = self.session.execute(statement).scalars().all()
            return firmwares

    def del_firmware(self, filename) -> int:
        """
        Удалить запись прошивки из базы данных по заданному URL.

        Args:
            filename (str): название файла прошивки для удаления.

        Returns:
            bool: True при успехе, False если запись не найдена
        """
        url = "firmwares/" + filename
        statement = delete(FirmwareFiles).where(FirmwareFiles.url == url)
        result = self.session.execute(statement)
        self.session.commit()
        self.minio_db.remove_object("firmware", filename)
        return result.rowcount == 1

    def edit_firmware(self, filename: str, description: str) -> None:
        """
        Изменить описание записи прошивки в базе данных по заданному URL.

        Args:
            filename (str): название файла прошивки.
            description (str): новое описание для записи.
        Returns:
            bool: True при успехе, False если запись не найдена
        """
        url = "firmwares/" + filename
        statement = (
            update(FirmwareFiles)
            .where(FirmwareFiles.url == url)
            .values(description=description)
        )
        result = self.session.execute(statement)
        self.session.commit()
        return result.rowcount == 1

    def get_firmware(self, filename: str) -> bytes:
        return self.minio_db.get_object("firmware", filename)

    def register_user(self, user: User, hashed_password: str) -> bool:
        """
        Добавить запись пользователя в базу данных с заданными параметрами.

        Args:
            user (User): объект пользователя с заполненными полями.
            hashed_password (str): хэш пароля пользователя.
        """
        if self.get_user_by_login(user.login):
            return False
        new_user = User(
            login=user.login,
            hashed_password=hashed_password,
            is_superuser=user.is_superuser,
        )
        self.session.add(new_user)
        self.session.commit()
        self.session.refresh(new_user)
        return True

    def get_user_by_login(self, login: str) -> User:
        """
        Получить запись пользователя в базе данных по заданному логину.

        Args:
            login (str): логин пользователя.

        Returns:
            User: запись пользователя, если успешно, в противном случае None.
        """
        statement = select(User).where(User.login == login)
        user = self.session.execute(statement).scalars().first()
        return user

    def del_user(self,login):
        """
        Удалить пользователя из базы данных.
        Returns:
            bool: True при успехе, False если запись не найдена
        """
        result = self.session.query(User).where(User.login == login).delete()
        self.session.commit()
        return result != 0

    def get_users(self) -> list[User]:
            """
            Получить всех пользователей из базы данных.

            Returns:
                list[User]: список всех пользователей.
            """
            return self.session.query(User).all()
