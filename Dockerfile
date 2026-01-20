FROM python:3.12-slim

RUN useradd --system --uid 10001 appuser

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt \
    && rm -rf /root/.cache

COPY ipmonitor.py .

RUN mkdir -p /data && chown appuser:appuser /data

USER appuser


ENV CHECK_INTERVAL=300
ENV STATE_FILE=/data/last_ip.txt
ENV IP_API_URL=https://api.ipify.org
ENV ENSHROUDED_PORT=15069

CMD ["python", "ipmonitor.py"]
