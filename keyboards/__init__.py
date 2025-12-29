"""Клавиатуры"""
from keyboards.main import get_main_keyboard
from keyboards.appointment import get_date_keyboard, get_time_keyboard, get_service_keyboard

__all__ = [
    "get_main_keyboard",
    "get_date_keyboard",
    "get_time_keyboard",
    "get_service_keyboard",
]

