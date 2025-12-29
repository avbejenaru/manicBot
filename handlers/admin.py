"""Административные обработчики"""
from telegram import Update
from telegram.ext import ContextTypes
from config import MASTER_TELEGRAM_ID

async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик текстовых сообщений"""
    user = update.effective_user
    
    if user.id != MASTER_TELEGRAM_ID:
        await update.message.reply_text("❌ У вас нет доступа к этому боту.")
        return
    
    text = update.message.text
    
    # Обработка кнопок главного меню
    if text == "📅 Новая запись":
        from handlers.appointment import new_appointment_handler
        return await new_appointment_handler(update, context)
    elif text == "📋 Список записей":
        from handlers.appointment import appointments_list_handler
        await appointments_list_handler(update, context)
    elif text == "📊 Статистика":
        from handlers.statistics import statistics_handler
        await statistics_handler(update, context)
    elif text == "📢 Объявление":
        from handlers.announcement import announcement_handler
        return await announcement_handler(update, context)
    elif text == "👥 Информация о группе":
        from handlers.group import group_info_handler
        await group_info_handler(update, context)
    else:
        await update.message.reply_text("Неизвестная команда. Используйте кнопки меню.")

