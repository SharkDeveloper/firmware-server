from .session import get_session
from sqlalchemy import select
from models.firmwares import FirmwareFiles
from fastapi import Depends
from sqlalchemy.orm import Session


class Database:
    def __init__(self, session: Session = Depends(get_session)):
        self.session = session

    def add_firmware(
        self, type, hardware, firmware, description, hardware_int, time, url
    ):
        new_firmware = FirmwareFiles(
            type=type,
            hardware=hardware,
            hardware_int=hardware_int,
            firmware=firmware,
            description=description,
            time=time,
            url=url,
        )
        self.session.add(new_firmware)
        self.session.commit()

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
