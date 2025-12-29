"""Основные клавиатуры"""
from telegram import ReplyKeyboardMarkup, KeyboardButton

def get_main_keyboard() -> ReplyKeyboardMarkup:
    """Главная клавиатура"""
    keyboard = [
        [KeyboardButton("📅 Новая запись"), KeyboardButton("📋 Список записей")],
        [KeyboardButton("📊 Статистика"), KeyboardButton("📢 Объявление")],
        [KeyboardButton("👥 Информация о группе")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

