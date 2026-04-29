# Використовуємо легку версію Python
FROM python:3.11-slim

# Встановлюємо робочу директорію всередині контейнера
WORKDIR /app

# Копіюємо файл зі списком бібліотек і встановлюємо їх
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо скрипт
COPY hw2.py .

# Команда, яка запуститься при старті контейнера
CMD ["python", "hw2.py"]