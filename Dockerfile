# Dockerfile


FROM python:3.11-slim

# Установка рабочей директории
WORKDIR /app

# Копирование файла зависимостей
COPY requirements.txt .

# Установка зависимостей 
RUN pip install --no-cache-dir -r requirements.txt

# Копирование всего остального кода
COPY . .

ENV BOT_TOKEN=

# Команда запуска
CMD ["python", "main.py"]