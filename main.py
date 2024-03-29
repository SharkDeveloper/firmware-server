from fastapi import FastAPI

from api import api_router
from files import files_router

app = FastAPI(debug=True)


app.include_router(api_router)
app.include_router(files_router)
