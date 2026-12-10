FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/web

WORKDIR /app

COPY web/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r /app/requirements.txt

COPY docker-entrypoint.sh /app/docker-entrypoint.sh
RUN chmod +x /app/docker-entrypoint.sh

COPY web /app/web

RUN addgroup --system appuser \
    && adduser --system --ingroup appuser appuser \
    && mkdir -p /data /app/web/staticfiles /app/web/.cache \
    && chown -R appuser:appuser /app /data

WORKDIR /app/web

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD python -c "import urllib.request; req = urllib.request.Request('http://127.0.0.1:8000/robots.txt', headers={'X-Forwarded-Proto': 'https'}); urllib.request.urlopen(req, timeout=3)" || exit 1

ENTRYPOINT ["/app/docker-entrypoint.sh"]
