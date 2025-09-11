#!/bin/bash
poetry run python manage.py migrate
yes yes | poetry run python manage.py collectstatic
poetry run python manage.py runserver 0.0.0.0:8000
