from fastapi import APIRouter, UploadFile
from fastapi.responses import FileResponse

from .docs.files_docs import request_files

router = APIRouter()


@router.get("/file/{firmware_name}", **request_files)  # type: ignore
async def get_file(firmware_name: str) -> FileResponse:
    return FileResponse(
        "firmwares/" + firmware_name,
        filename=firmware_name,
        media_type="application/octet-stream",
    )


# @router.post("/file/upload-file")
# def upload_file(file: UploadFile) -> bytes:
#     return file.file.read()
