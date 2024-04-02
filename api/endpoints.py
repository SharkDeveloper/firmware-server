from typing import Annotated

import aiofiles
from fastapi import APIRouter, File, Form, UploadFile
from pydantic import NaiveDatetime

from db.database import add_firmware

from .docs.firmware_api import request_firmwares, upload_files
from .schemas import FirmwareList

router = APIRouter()


@router.post("/api/firmwares", response_model_exclude_none=True, **request_firmwares)  # type: ignore
async def firmwares(firmwares: FirmwareList) -> FirmwareList:
    return firmwares


@router.post("/api/upload", **upload_files)  # type: ignore
async def upload_file(
    type: Annotated[str, Form()],
    hardware: Annotated[str, Form()],
    firmware: Annotated[str, Form()],
    description: Annotated[str, Form()],
    time: Annotated[NaiveDatetime, Form()],
    firmware_file: Annotated[UploadFile, File()],
) -> dict:
    async with aiofiles.open(
        "firmwares/" + (firmware_file.filename or "firmware"), "wb"
    ) as out_file:
        content = firmware_file.file.read()
        await out_file.write(content)
    add_firmware(
        type,
        hardware,
        firmware,
        description,
        time,
        "firmwares/" + firmware_file.filename,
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
