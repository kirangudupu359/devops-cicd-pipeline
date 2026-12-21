FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV DATABASE_PATH=/app/data/tasks.db PORT=5000
VOLUME ["/app/data"]
EXPOSE 5000
CMD ["python","app.py"]
