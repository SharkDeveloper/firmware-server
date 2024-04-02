from pydantic import BaseModel

from db.schemas import Firmware


class FirmwareList(BaseModel):
    firmwares: list[Firmware]
