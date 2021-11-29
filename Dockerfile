FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]



# tweak 2 at 2025-09-25 10:24:24

# tweak 19 at 2025-09-25 10:24:33

# tweak 2 at 2025-09-25 10:40:51

