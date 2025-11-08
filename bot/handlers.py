# bot/handlers.py

import logging
import os
from telegram import Update
from telegram.ext import ContextTypes
# Импортируем функцию для анализа и название колонки из utils.py
from bot.utils import analyze_csv_data, COLUMN_TO_ANALYZE 

logger = logging.getLogger(__name__)

# Создаем папку 'temp_files' куда будем временно скачивать файлы, прежде чем передать их на анализ
DOWNLOAD_DIR = 'temp_files'
os.makedirs(DOWNLOAD_DIR, exist_ok=True) 

async def file_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Основной обработчик: принимает загруженный файл, скачивает его, 
    анализирует с помощью Pandas и отправляет результат.
    """
    
    # 1. Проверка, что сообщение содержит документ и это CSV-файл
    if not update.message.document:
        # Если это просто текст, а не файл, ничего не делаем.
        return 

    document = update.message.document
    
    # Проверяем расширение файла (должно заканчиваться на .csv)
    if not document.file_name.lower().endswith('.csv'):
        await update.message.reply_text("❌ Ошибка: Пожалуйста, пришлите файл в формате **CSV**.")
        return

    logger.info(f"Получен файл: {document.file_name} от пользователя {update.message.from_user.id}")

    # 2. Скачивание файла
    download_path = ""
    try:
        # Получаем объект файла из Telegram по его ID
        file_id = document.file_id
        new_file = await context.bot.get_file(file_id)
        
        # Определяем путь для временного сохранения (используем file_id для уникальности имени)
        download_path = os.path.join(DOWNLOAD_DIR, f"{file_id}_{document.file_name}")
        
        # Скачиваем файл на в папку 'temp_files'
        await new_file.download_to_drive(custom_path=download_path)
        logger.info(f"Файл успешно скачан в: {download_path}")

    except Exception as e:
        logger.error(f"Ошибка при скачивании файла: {e}")
        await update.message.reply_text(f"❌ Извините, произошла ошибка при скачивании файла.")
        return

    # 3. Анализ данных
    # analyze_csv_data удалит файл с диска после завершения работы
    analysis_results = analyze_csv_data(download_path)

    # 4. Формирование ответа
    
    if 'Ошибка' in analysis_results:
        # Если функция analyze_csv_data вернула ошибку
        response_text = f"🚨 **Ошибка анализа данных**:\n\n{analysis_results['Ошибка']}"
        if "не содержит колонку" in analysis_results['Ошибка']:
             # Дополнительное сообщение, если ошибка в названии колонки
             response_text += f"\n\nПроверьте, что ваш файл имеет колонку: **{COLUMN_TO_ANALYZE}**"
    else:
        # Если анализ успешен, форматируем результат
        total = analysis_results['Всего_записей']
        
        # Форматирование чисел до двух знаков после запятой
        avg = f"{analysis_results['Среднее']:.2f}"
        med = f"{analysis_results['Медиана']:.2f}"
        min_val = f"{analysis_results['Минимум']:.2f}"
        max_val = f"{analysis_results['Максимум']:.2f}"

        response_text = (
            f"✅ **Результаты анализа продаж** (колонка: `{COLUMN_TO_ANALYZE}`):\n\n"
            f"📊 Всего записей (валидных): **{total}**\n\n"
            f"🔹 **Среднее значение:** {avg} \n"
            f"🔸 **Медиана:** {med}\n"
            f"⬇️ **Минимальное значение:** {min_val}\n"
            f"⬆️ **Максимальное значение:** {max_val}"
        )

    # 5. Отправка ответа
    await update.message.reply_text(response_text, parse_mode='Markdown')
    logger.info("Анализ завершен, результат отправлен пользователю.")