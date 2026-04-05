FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --prefix=/install --no-cache-dir -r requirements.txt

FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY . .
RUN mkdir -p logs assets
HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD python scripts/healthcheck.py
CMD ["python", "bot.py"]
