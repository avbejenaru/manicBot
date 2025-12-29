"""Обработчики объявлений"""
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from services.group_service import send_announcement
from config import MASTER_TELEGRAM_ID

# Состояние для ввода объявления
STATE_ANNOUNCEMENT = 1

async def announcement_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Начать создание объявления"""
    if update.effective_user.id != MASTER_TELEGRAM_ID:
        await update.message.reply_text("❌ У вас нет доступа")
        return
    
    await update.message.reply_text(
        "📢 <b>Отправка объявления</b>\n\n"
        "Введите текст объявления, которое будет отправлено в группу:",
        parse_mode="HTML"
    )
    return STATE_ANNOUNCEMENT

async def announcement_text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик текста объявления"""
    text = update.message.text
    
    success, message = await send_announcement(update.get_bot(), text)
    
    if success:
        await update.message.reply_text(f"✅ {message}")
    else:
        await update.message.reply_text(f"❌ {message}")
    
    return ConversationHandler.END

