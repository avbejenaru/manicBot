"""Обработчики статистики"""
from telegram import Update
from telegram.ext import ContextTypes
from services.statistics_service import get_general_statistics
from config import MASTER_TELEGRAM_ID

async def statistics_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показать статистику"""
    if update.effective_user.id != MASTER_TELEGRAM_ID:
        await update.message.reply_text("❌ У вас нет доступа")
        return
    
    text = await get_general_statistics()
    await update.message.reply_text(text, parse_mode="HTML")

