from pydantic import BaseModel, NaiveDatetime, ConfigDict


class Firmware(BaseModel):
    type: str
    hardware: str
    firmware: str
    description: str | None = None
    time: NaiveDatetime | None = None
    url: str | None = None
    
    model_config = ConfigDict(from_attributes=True)
