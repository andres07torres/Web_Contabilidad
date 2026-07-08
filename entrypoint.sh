#!/bin/bash

python manage.py migrate --noinput
python manage.py collectstatic --noinput

gunicorn Web.wsgi:application --bind 0.0.0.0:${PORT:-8000}
