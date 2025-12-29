"""Основной файл запуска бота"""
import asyncio
import logging
from telegram import Bot, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ConversationHandler
from config import BOT_TOKEN, MASTER_TELEGRAM_ID
from database.db import init_db
from handlers.start import start_handler
from handlers.appointment import (
    new_appointment_handler, appointment_callback_handler, appointment_notes_handler,
    appointments_list_handler, STATE_DATE, STATE_TIME, STATE_SERVICE, STATE_NOTES
)
from handlers.statistics import statistics_handler
from handlers.announcement import (
    announcement_handler, announcement_text_handler, STATE_ANNOUNCEMENT
)
from handlers.group import group_info_handler
from handlers.admin import text_handler
from scheduler import setup_scheduler, stop_scheduler

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def post_init(application: Application) -> None:
    """Инициализация после запуска бота"""
    # Инициализация БД
    await init_db()
    logger.info("✅ База данных инициализирована")
    
    # Настройка планировщика
    bot = application.bot
    
    # Вывод информации о боте с повторными попытками
    max_retries = 3
    bot_info = None
    for attempt in range(max_retries):
        try:
            bot_info = await bot.get_me()
            logger.info(f"✅ Бот запущен: @{bot_info.username}")
            break
        except Exception as e:
            if attempt < max_retries - 1:
                logger.warning(f"⚠️  Попытка подключения {attempt + 1}/{max_retries} не удалась: {e}")
                await asyncio.sleep(2)  # Ждем 2 секунды перед повторной попыткой
            else:
                logger.error(f"❌ Не удалось подключиться к Telegram API после {max_retries} попыток")
                logger.error("Проверьте:")
                logger.error("1. Интернет-соединение")
                logger.error("2. Правильность BOT_TOKEN в .env")
                logger.error("3. Доступность api.telegram.org")
                raise
    
    # Настройка планировщика только после успешного подключения
    await setup_scheduler(bot)
    
    if MASTER_TELEGRAM_ID:
        logger.info(f"✅ Master ID: {MASTER_TELEGRAM_ID}")
    else:
        logger.warning("⚠️  MASTER_TELEGRAM_ID не установлен")

async def post_shutdown(application: Application) -> None:
    """Очистка при остановке бота"""
    stop_scheduler()
    logger.info("⏹️  Бот остановлен")

def main():
    """Главная функция"""
    # Создание приложения с увеличенными таймаутами
    from telegram.request import HTTPXRequest
    
    # Создаем request с увеличенными таймаутами
    request = HTTPXRequest(
        connection_pool_size=8,
        connect_timeout=30.0,
        read_timeout=30.0,
        write_timeout=30.0
    )
    
    application = Application.builder().token(BOT_TOKEN).request(request).post_init(post_init).post_shutdown(post_shutdown).build()
    
    # Обработчик команды /start
    application.add_handler(CommandHandler("start", start_handler))
    
    # Обработчик создания записи (ConversationHandler)
    appointment_conv = ConversationHandler(
        entry_points=[
            CommandHandler("new_appointment", new_appointment_handler),
            MessageHandler(filters.Regex("^📅 Новая запись$"), new_appointment_handler)
        ],
        states={
            STATE_DATE: [CallbackQueryHandler(appointment_callback_handler)],
            STATE_TIME: [CallbackQueryHandler(appointment_callback_handler)],
            STATE_SERVICE: [CallbackQueryHandler(appointment_callback_handler)],
            STATE_NOTES: [MessageHandler(filters.TEXT & ~filters.COMMAND, appointment_notes_handler)],
        },
        fallbacks=[CommandHandler("cancel", lambda u, c: ConversationHandler.END)],
    )
    application.add_handler(appointment_conv)
    
    # Обработчик списка записей
    application.add_handler(CommandHandler("appointments", appointments_list_handler))
    
    # Обработчик статистики
    application.add_handler(CommandHandler("statistics", statistics_handler))
    
    # Обработчик объявлений (ConversationHandler)
    announcement_conv = ConversationHandler(
        entry_points=[
            CommandHandler("announcement", announcement_handler),
            MessageHandler(filters.Regex("^📢 Объявление$"), announcement_handler)
        ],
        states={
            STATE_ANNOUNCEMENT: [MessageHandler(filters.TEXT & ~filters.COMMAND, announcement_text_handler)],
        },
        fallbacks=[CommandHandler("cancel", lambda u, c: ConversationHandler.END)],
    )
    application.add_handler(announcement_conv)
    
    # Обработчик информации о группе
    application.add_handler(CommandHandler("group_info", group_info_handler))
    
    # Обработчик текстовых сообщений (кнопки главного меню)
    # Должен быть последним, чтобы не перехватывать сообщения из ConversationHandler
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler))
    
    # Запуск бота
    logger.info("🚀 Запуск бота...")
    application.run_polling()

if __name__ == "__main__":
    main()

