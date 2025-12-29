"""Обработчик команды /start"""
from telegram import Update
from telegram.ext import ContextTypes
from keyboards.main import get_main_keyboard
from config import MASTER_TELEGRAM_ID

async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    user = update.effective_user
    
    # Проверка, что это мастер
    if user.id != MASTER_TELEGRAM_ID:
        await update.message.reply_text(
            "❌ У вас нет доступа к этому боту."
        )
        return
    
    welcome_text = (
        "👋 <b>Добро пожаловать!</b>\n\n"
        "Я помогу вам управлять записями клиентов.\n\n"
        "Доступные функции:\n"
        "📅 Создание новых записей\n"
        "📋 Просмотр списка записей\n"
        "📊 Статистика\n"
        "📢 Отправка объявлений\n"
        "👥 Информация о группе"
    )
    
    await update.message.reply_text(
        welcome_text,
        reply_markup=get_main_keyboard(),
        parse_mode="HTML"
    )

