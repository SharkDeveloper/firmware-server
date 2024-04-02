from db import session
from models.firmwares import FirmwareFiles


def add_firmware(type, hardware, firmware, description, time, url):
    new_firmware = FirmwareFiles(
        type=type,
        hardware=hardware,
        firmware=firmware,
        description=description,
        time=time,
        url=url,
    )
    session.add(new_firmware)
    session.commit()


def Test():
    print(session.query(FirmwareFiles).all())
