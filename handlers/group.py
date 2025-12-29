"""Обработчики для работы с группой"""
from telegram import Update
from telegram.ext import ContextTypes
from services.group_service import get_group_info
from config import MASTER_TELEGRAM_ID

async def group_info_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показать информацию о группе"""
    if update.effective_user.id != MASTER_TELEGRAM_ID:
        await update.message.reply_text("❌ У вас нет доступа")
        return
    
    info = await get_group_info(update.get_bot())
    await update.message.reply_text(info, parse_mode="HTML")

