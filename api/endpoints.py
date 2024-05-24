from typing import Annotated, Any

import aiofiles
from fastapi import APIRouter, File, Form, UploadFile, Depends
from pydantic import NaiveDatetime
from db.database import Database
from .docs.firmware_api import request_firmwares, upload_files, get_firmwares
from .schemas import FirmwareList
from db.schemas import Firmware

router = APIRouter()

# db = Database()


@router.post("/api/firmwares", response_model=list[Firmware], response_model_exclude_none=True, **request_firmwares)  # type: ignore
async def firmwares(firmwares: FirmwareList, db: Database = Depends(Database)) -> list:
    firmwaresList = []
    for firmware in firmwares.firmwares:
        firmware = db.get_firmwares(firmware.type, firmware.hardware)
        print(firmware)
        firmwaresList.extend(firmware)
    return firmwaresList


@router.get("/api/firmwares/all", response_model=list[Firmware], **get_firmwares)  # type: ignore
async def firmwares(db: Database = Depends(Database)) -> list:
    return db.get_firmwares("all", "all")


@router.post("/api/upload", **upload_files)  # type: ignore
async def upload_file(
    type: Annotated[str, Form()],
    hardware: Annotated[str, Form()],
    firmware: Annotated[str, Form()],
    description: Annotated[str, Form()],
    hardware_int: Annotated[int, Form()],
    time: Annotated[NaiveDatetime, Form()],
    firmware_file: Annotated[UploadFile, File()],
    db: Database = Depends(Database),
) -> dict:
    async with aiofiles.open(
        "firmwares/" + (firmware_file.filename or "firmware"), "wb"
    ) as out_file:
        content = firmware_file.file.read()
        await out_file.write(content)
    db.add_firmware(
        type,
        hardware,
        firmware,
        description,
        hardware_int,
        time,
        "firmwares/" + (firmware_file.filename or "firmware"),
    )
    return {
        "filename": firmware_file.filename,
        "content_type": firmware_file.content_type,
    }


# async def upload_file(firmware: UploadFirmware = Form(...), firmware_file: UploadFile = File(...) ) -> bytes:
#     form_data = firmware_file.file.read()
#     return form_data

# @router.post("/files/")
# async def create_file(
#         token: Annotated[str, Form()],
#         file: Annotated[bytes, File()],
#         fileb: Annotated[UploadFile, File()],
#         ) -> Any:
#         return {
#             "file_size": len(file),
#             "token": token,
#             "fileb_content_type": fileb.content_type,
#         }
# @router.get("/db_check")
# def db_check() -> str:
#     conn = psycopg.connect("dbname=testdb user=postgres password=postgres host=localhost port=5432")
#     try:
#         return "db connected"
#     except BaseException:
#         return "db not connected"
#     finally:
#         conn.close()
