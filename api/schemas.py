from pydantic import BaseModel, NaiveDatetime


class Firmware(BaseModel):
    type: str
    hardware: str
    firmware: str
    description: str|None = None
    time: NaiveDatetime|None = None
    url: str|None = None

class FirmwareList(BaseModel):
    firmwares: list[Firmware]
