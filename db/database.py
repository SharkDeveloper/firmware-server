from .session import get_session, get_minio_service, MinIOService
from sqlalchemy import select, delete, update
from models.firmwares import FirmwareFiles
from fastapi import Depends
from sqlalchemy.orm import Session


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
        type,
        hardware,
        firmware,
        description,
        hardware_int,
        time,
        filename,
        firmware_file,
        firmware_file_bytes,
    ):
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
            "firmware", "firmware/" + firmware_file.filename, firmware_file_bytes
        )

    def get_firmwares(self, type, hardware) -> list[FirmwareFiles]:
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
                    # FirmwareFiles.hardware == hardware,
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
