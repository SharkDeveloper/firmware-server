from db import session
from sqlalchemy import select
from models.firmwares import FirmwareFiles


class Database:
    def __init__(self):
        pass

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
        session.add(new_firmware)
        session.commit()

    def get_firmwares(self, type, hardware) -> list[FirmwareFiles]:
        if type == "all":
            statement = select(FirmwareFiles).limit(100)
            firmwares = session.execute(statement).scalars().all()
            return firmwares
        else:
            statement = (
                select(FirmwareFiles)
                .where(
                    FirmwareFiles.type == type, FirmwareFiles.hardware_int == hardware
                )
                .limit(100)
            )
            firmwares = session.execute(statement).scalars().all()
            return firmwares
