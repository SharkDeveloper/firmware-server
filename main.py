from fastapi import FastAPI
from os import environ
from api import api_router
from files import files_router
from dotenv import load_dotenv

load_dotenv()


app = FastAPI(
    debug=True,
    version=environ["VERSION"],
)


app.include_router(api_router)
app.include_router(files_router)
