from datetime import datetime

from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class FirmwareFiles(Base):
    __tablename__ = "firmware_files"
    id: Mapped[int] = mapped_column(primary_key=True)
    type: Mapped[str]
    hardware: Mapped[str]
    firmware: Mapped[str]
    hardware_int: Mapped[int]
    description: Mapped[str]
    time: Mapped[datetime]
    url: Mapped[str]
