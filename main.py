# main.py

import logging
from config import BOT_TOKEN 
# Импортируем обработчики команд
from bot.commands import start_command, help_command 
# Импортируем обработчик файлов
from bot.handlers import file_handler 

# Импортируем классы для создания и запуска бота и обработчики
from telegram.ext import Application, CommandHandler, MessageHandler, filters

# --- Настройка логирования ---
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


def main() -> None:
    """Запускает бота."""
    
    # Создание приложения 
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Создание обработчиков
    
    # Обработчики команд (реагируют на /start и /help)
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command)) 

    # Обработчик сообщений с документами
    # MessageHandler принимает сообщения. filters.Document.ALL - говорит, что нам нужны все сообщения, содержащие документ (файл). 
    # Когда приходит такой документ, вызывается обработчик файла - file_handler.
    application.add_handler(MessageHandler(filters.Document.ALL, file_handler))
    
    # 3. Запуск бота
    logger.info("Бот успешно запущен и готов к работе!")
    application.run_polling(poll_interval=1.0) 

if __name__ == '__main__':
    main()