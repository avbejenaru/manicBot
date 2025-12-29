"""Обработчики для работы с записями"""
from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from keyboards.appointment import get_date_keyboard, get_time_keyboard, get_service_keyboard
from services.appointment_service import (
    create_new_appointment, get_appointments_list, get_client_appointments
)
from config import MASTER_TELEGRAM_ID

# Состояния для FSM
STATE_DATE = 1
STATE_TIME = 2
STATE_SERVICE = 3
STATE_NOTES = 4

async def new_appointment_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Начать создание новой записи"""
    if update.effective_user.id != MASTER_TELEGRAM_ID:
        await update.message.reply_text("❌ У вас нет доступа")
        return
    
    await update.message.reply_text(
        "📅 <b>Создание новой записи</b>\n\n"
        "Выберите дату:",
        reply_markup=get_date_keyboard(),
        parse_mode="HTML"
    )
    return STATE_DATE

async def appointment_callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик callback для создания записи"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "cancel":
        await query.edit_message_text("❌ Создание записи отменено")
        return ConversationHandler.END
    
    user = query.from_user
    if user.id != MASTER_TELEGRAM_ID:
        await query.edit_message_text("❌ У вас нет доступа")
        return ConversationHandler.END
    
    # Сохраняем данные в context.user_data
    if query.data.startswith("date_"):
        date_str = query.data.replace("date_", "")
        context.user_data["appointment_date"] = date_str
        await query.edit_message_text(
            "⏰ Выберите время:",
            reply_markup=get_time_keyboard()
        )
        return STATE_TIME
    
    elif query.data.startswith("time_"):
        time_str = query.data.replace("time_", "")
        context.user_data["appointment_time"] = time_str
        await query.edit_message_text(
            "💅 Выберите услугу:",
            reply_markup=get_service_keyboard()
        )
        return STATE_SERVICE
    
    elif query.data.startswith("service_"):
        service = query.data.replace("service_", "")
        context.user_data["appointment_service"] = service
        await query.edit_message_text(
            "📝 Введите примечание (или отправьте /skip чтобы пропустить):"
        )
        return STATE_NOTES
    
    return ConversationHandler.END

async def appointment_notes_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик примечания к записи"""
    notes = update.message.text
    user_data = context.user_data
    
    date_str = user_data.get("appointment_date")
    time_str = user_data.get("appointment_time")
    service = user_data.get("appointment_service", "Не указана")
    
    if not date_str or not time_str:
        await update.message.reply_text("❌ Ошибка: данные не найдены")
        return ConversationHandler.END
    
    # Создаем запись
    success, message = await create_new_appointment(
        telegram_id=update.effective_user.id,
        username=update.effective_user.username,
        first_name=update.effective_user.first_name,
        date_str=date_str,
        time_str=time_str,
        service=service,
        notes=notes if notes != "/skip" else None
    )
    
    if success:
        await update.message.reply_text(
            f"✅ <b>Запись создана!</b>\n\n{message}",
            parse_mode="HTML"
        )
    else:
        await update.message.reply_text(f"❌ {message}")
    
    # Очищаем данные
    context.user_data.clear()
    return ConversationHandler.END

async def appointments_list_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Показать список записей"""
    if update.effective_user.id != MASTER_TELEGRAM_ID:
        await update.message.reply_text("❌ У вас нет доступа")
        return
    
    text = await get_appointments_list()
    await update.message.reply_text(text, parse_mode="HTML")

