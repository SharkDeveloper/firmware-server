from pydantic import BaseModel, FileUrl

from db.schemas import Firmware


class FirmwareList(BaseModel):
    firmwares: list[Firmware]


class SendFile(BaseModel):
     url: FileUrl

class UploadFile(BaseModel):
    filename: str
    content_type: str

class StatusResponse(BaseModel):
    status: str
