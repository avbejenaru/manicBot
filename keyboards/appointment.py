"""Клавиатуры для записи"""
from telegram import InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime, timedelta

def get_date_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура выбора даты (следующие 14 дней)"""
    buttons = []
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    for i in range(14):
        date = today + timedelta(days=i+1)
        date_str = date.strftime("%d.%m.%Y")
        weekday = date.strftime("%a")
        button_text = f"{date_str} ({weekday})"
        buttons.append([InlineKeyboardButton(button_text, callback_data=f"date_{date_str}")])
    
    buttons.append([InlineKeyboardButton("❌ Отмена", callback_data="cancel")])
    return InlineKeyboardMarkup(buttons)

def get_time_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура выбора времени"""
    times = [
        "09:00", "10:00", "11:00", "12:00",
        "13:00", "14:00", "15:00", "16:00",
        "17:00", "18:00", "19:00", "20:00"
    ]
    
    buttons = []
    row = []
    for i, time in enumerate(times):
        row.append(InlineKeyboardButton(time, callback_data=f"time_{time}"))
        if len(row) == 3 or i == len(times) - 1:
            buttons.append(row)
            row = []
    
    buttons.append([InlineKeyboardButton("❌ Отмена", callback_data="cancel")])
    return InlineKeyboardMarkup(buttons)

def get_service_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура выбора услуги"""
    services = [
        "Маникюр",
        "Педикюр",
        "Маникюр + Педикюр",
        "Наращивание",
        "Дизайн",
        "Другое"
    ]
    
    buttons = []
    for service in services:
        buttons.append([InlineKeyboardButton(service, callback_data=f"service_{service}")])
    
    buttons.append([InlineKeyboardButton("❌ Отмена", callback_data="cancel")])
    return InlineKeyboardMarkup(buttons)

