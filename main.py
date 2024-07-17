import tomllib
from fastapi.staticfiles import StaticFiles

from fastapi import FastAPI
from firmwares import firmwares_router
from auth import auth_router


def get_version() -> str:
    with open("pyproject.toml", "rb") as f:
        data = tomllib.load(f)
        return str(data["tool"]["poetry"]["version"])


VERSION = get_version()

app = FastAPI(
    debug=True,
    version=VERSION,
)

app.include_router(firmwares_router)
app.include_router(auth_router)
