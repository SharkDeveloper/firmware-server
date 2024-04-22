import os

from uvicorn.workers import UvicornWorker as BaseUvicornWorker
from dotenv import load_dotenv


class UvicornWorker(BaseUvicornWorker):
    CONFIG_KWARGS = {
        "loop": "uvloop",
        "http": "httptools",
    }


load_dotenv()

# The number of worker processes for handling requests
# workers = multiprocessing.cpu_count() * 2 + 1 # TODO
workers = 2

# Worker class
worker_class = "gunicorn_conf.UvicornWorker"

# The socket to bind
bind = f"{os.getenv('SERVER_HOST')}:{os.getenv('SERVER_PORT')}"
