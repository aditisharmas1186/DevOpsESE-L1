FROM python:3.11-slim

WORKDIR /app

COPY frontend.html index.html
COPY frontend-server.py .

EXPOSE 8080

CMD ["python", "frontend-server.py"]
