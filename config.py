# config.py

import os
# Импортируем функцию load_dotenv из установленной библиотеки
from dotenv import load_dotenv

# Загружаем переменные из файла .env
load_dotenv()

# Получаем токен бота из переменных окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Проверяем, что токен загрузился.
if not BOT_TOKEN:
    raise ValueError("Токен бота не найден. Проверьте файл .env")