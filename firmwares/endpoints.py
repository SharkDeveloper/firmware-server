import io
from typing import Annotated, Any

import aiofiles
from fastapi import APIRouter, File, Form, UploadFile, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from pydantic import NaiveDatetime
from db.database import Database
from .docs.firmware_api import (
    request_firmwares,
    upload_files,
    get_firmwares,
    del_firmware,
    edit_firmware,
    request_file
)
from .schemas import FirmwareList, SendFile, UploadFile, StatusResponse
from db.schemas import Firmware
from auth.security import oauth2_scheme

router = APIRouter()


@router.post("/api/firmwares", response_model=list[Firmware], response_model_exclude_none=True, **request_firmwares)  # type: ignore
async def firmwares(
    firmwares: FirmwareList,
    db: Database = Depends(Database),
    token: str = Depends(oauth2_scheme),
) -> list:
    firmwaresList = []
    for firmware in firmwares.firmwares:
        firmware = db.get_firmwares(firmware.type, firmware.hardware)
        firmwaresList.extend(firmware)
    return firmwaresList


@router.get("/api/firmwares/all", response_model=list[Firmware], **get_firmwares)  # type: ignore
async def firmwares_all(
    db: Database = Depends(Database), token: str = Depends(oauth2_scheme)
) -> list:
    return db.get_firmwares("all", "all")


@router.post("/api/upload", response_model=UploadFile, **upload_files)  # type: ignore
async def upload_file(
    type: Annotated[str, Form()],
    hardware: Annotated[str, Form()],
    firmware: Annotated[str, Form()],
    description: Annotated[str, Form()],
    hardware_int: Annotated[int, Form()],
    time: Annotated[NaiveDatetime, Form()],
    firmware_file: Annotated[UploadFile, File()],
    db: Database = Depends(Database),
    token: str = Depends(oauth2_scheme),
) -> dict:
    firmware_file_bytes = await firmware_file.read()
    try:
        db.add_firmware(
            type,
            hardware,
            firmware,
            description,
            hardware_int,
            time,
            (firmware_file.filename or "firmware"),
            firmware_file,
            firmware_file_bytes,
        )
        return {
            "filename": firmware_file.filename,
            "content_type": firmware_file.content_type,
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e)
        )
    except:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Неверные параметры запроса",
        )


@router.post("/api/delete/{filename}", response_model=StatusResponse, **del_firmware)  # type: ignore
async def delete_firmware(
    filename: str, db: Database = Depends(Database), token: str = Depends(oauth2_scheme)
) -> dict:
    result = db.del_firmware(filename)
    if result:
        return {"status": "Success"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Прошивка в базе данных не найдена",
    )


@router.post("/api/edit/", response_model=StatusResponse, **edit_firmware)
async def edit_firmware(
    filename: Annotated[str, Form()],
    description: Annotated[str, Form()],
    db: Database = Depends(Database),
    token: str = Depends(oauth2_scheme),
) -> dict:
    result = db.edit_firmware(filename, description)
    if result:
        return {"status": "Success"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Не удалось изменить запись в базе данных",
    )


@router.get("/api/file/{firmware_name}",response_model=SendFile,  **request_file)  # type: ignore
async def get_file(
    firmware_name: str, token: str = Depends(oauth2_scheme),
    db: Database = Depends(Database)
) -> StreamingResponse:    
    print(token)
    try:
        response = db.get_firmware(firmware_name)
        response.headers["Content-Disposition"] = f"attachment; filename={firmware_name}"
        response.headers["Content-Type"] = "application/x-dmi-archive"
        return StreamingResponse(io.BytesIO(response.data),headers=response.headers)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(e)
        )
    except:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Неверные параметры запроса",
        )
