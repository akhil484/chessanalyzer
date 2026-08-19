# Dockerfile
FROM python:3.12-slim

# Install stockfish from Debian repos (simplest, reliable on Linux)
RUN apt-get update && apt-get install -y stockfish && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV STOCKFISH_PATH=/usr/games/stockfish

EXPOSE 8000
CMD ["gunicorn", "chess_analyzer.wsgi:application", "--bind", "0.0.0.0:8000", "--timeout", "120"]