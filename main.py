import tomllib
from fastapi.staticfiles import StaticFiles

from fastapi import FastAPI
from api import api_router
from files import files_router


def get_version() -> str:
    with open("pyproject.toml", "rb") as f:
        data = tomllib.load(f)
        return str(data["tool"]["poetry"]["version"])


VERSION = get_version()

app = FastAPI(
    debug=True,
    version=VERSION,
)

app.include_router(api_router)
app.include_router(files_router)


app.mount(
    "/firmwares",
    StaticFiles(directory="firmwares"),
)
