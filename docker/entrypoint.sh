#!/bin/sh
set -e
# Only the web service runs migrations and collects static; the worker skips this.
if [ "${RUN_MIGRATIONS:-0}" = "1" ]; then
  python manage.py migrate --noinput
  python manage.py collectstatic --noinput
fi
exec "$@"
