#!/bin/sh
 
set -e
 
# Activate our virtual environment here
. /opt/pysetup/.venv/bin/activate

export PYTHONPATH=.

# Run migrations
alembic upgrade head

# Create superuser
python utils/create_superuser.py

sh -c "$*"
