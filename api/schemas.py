from pydantic import BaseModel

class Firmware(BaseModel):
    type: str
    hardware: str
    firmware: str

class FirmwareList(BaseModel):
    firmwares: list[Firmware]
