from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse

from .models import Firmware, FirmwareList
import psycopg

from .docs.firmware_api import request_firmwares

router =  APIRouter()



@router.post("/api/firmwares", **request_firmwares) #type: ignore 
async def firmwares(firmwares: FirmwareList) -> FirmwareList:
    return firmwares


# @router.post("/file/upload-file")
# def upload_file(file: UploadFile) -> bytes:
#     return file.file.read()

# @router.get("/db_check")
# def db_check() -> str:
#     conn = psycopg.connect("dbname=testdb user=postgres password=postgres host=localhost port=5432")
#     try:
#         return "db connected"
#     except BaseException:
#         return "db not connected"
#     finally:
#         conn.close()

