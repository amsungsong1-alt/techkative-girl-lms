FROM python:3.12.16-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    DJANGO_STATIC_ROOT=/srv/static

WORKDIR /app

COPY requirements.txt requirements-lock.txt ./
# Install from the exact lock so every build gets the same transitive versions.
# Optional build secret "ca": an extra CA bundle for builds behind a TLS-inspecting proxy. Unused otherwise.
RUN --mount=type=secret,id=ca,required=false \
    if [ -f /run/secrets/ca ]; then export PIP_CERT=/run/secrets/ca; fi; \
    pip install -r requirements-lock.txt

COPY . .

RUN useradd --system --uid 10001 --home /app lms \
    && mkdir -p /srv/static \
    && chown -R lms /srv/static
USER lms

EXPOSE 8000
ENTRYPOINT ["sh", "/app/docker/entrypoint.sh"]
CMD ["gunicorn", "techkative_lms.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--access-logfile", "-"]
