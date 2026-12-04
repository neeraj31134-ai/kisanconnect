#!/usr/bin/env bash
# Render build script: runs on every deploy.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input

# Optional: load demo categories, users and listings (set SEED_DEMO_DATA=true on Render)
if [ "$SEED_DEMO_DATA" = "true" ]; then
  python manage.py seed_demo_data
fi

# Optional: create an admin account (set the three DJANGO_SUPERUSER_* variables on Render)
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
  python manage.py createsuperuser --no-input --email "${DJANGO_SUPERUSER_EMAIL:-admin@example.com}" || true
fi
