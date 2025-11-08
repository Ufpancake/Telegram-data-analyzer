# bot/commands.py

import os
from telegram import Update, InputFile 
from telegram.ext import ContextTypes

# Путь к тестовому файлу, который отправляем по /help
EXAMPLE_CSV_PATH = os.path.join('data', 'examples', 'sales.csv')

# --- Обработчик команды /start ---
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обрабатывает команду /start. Отправляет приветственное сообщение."""
    
    welcome_message = (
        "🤖 Привет! Я Бот-Аналитик Продаж. 📊\n\n"
        "Я могу проанализировать CSV-файл с данными о продажах и "
        "выдать тебе ключевые метрики (среднее, медиана, минимум, максимум).\n\n"
        "Для начала работы просто **пришли мне CSV-файл**!\n"
        "Набери /help, чтобы увидеть инструкцию и пример файла."
    )

    await update.message.reply_text(welcome_message, parse_mode='Markdown')


# --- Обработчик команды /help ---
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обрабатывает команду /help. Отправляет инструкцию и пример файла."""
    
    help_text = (
        "💡 **Инструкция по использованию Бота-Аналитика:**\n\n"
        "1. **Подготовьте CSV-файл:** Ваш файл должен обязательно содержать "
        "колонку с заголовком: `Сумма_Продажи` .\n"
        "2. **Отправьте файл:** Просто прикрепите и отправьте CSV-файл в этот чат.\n"
        "3. **Получите результат:** Бот автоматически проанализирует данные и "
        "выведет ключевые метрики.\n\n"
        "👇 Ниже прикреплен **пример CSV-файла** для проверки."
    )
    
    # 1. Отправляем текстовую инструкцию
    await update.message.reply_text(help_text, parse_mode='Markdown')
    
    # 2. Отправляем пример CSV-файла
    if os.path.exists(EXAMPLE_CSV_PATH):
        # Открываем файл для чтения 
        with open(EXAMPLE_CSV_PATH, 'rb') as f:
            # Отправляем файл как документ
            await update.message.reply_document(
                document=InputFile(f, filename='example_sales.csv'),
                caption="Пример файла: example_sales.csv" # Подпись к файлу
            )
    else:
         # Это сообщение для нас, если файл не найден
         await update.message.reply_text("❌ Ошибка: Пример файла не найден. Проверьте папку data/examples.")