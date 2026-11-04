FROM python:3.12-slim
WORKDIR /app
RUN useradd --uid 10001 --create-home app && mkdir -p /data && chown app:app /data
COPY app.py accounts.csv ./
COPY public ./public
USER app
ENV HOST=0.0.0.0 PORT=8080 DATA_DIR=/data PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/healthz',timeout=2)"
CMD ["python", "app.py"]
