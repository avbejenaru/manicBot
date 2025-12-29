"""Конфигурация бота"""
import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Bot Token
BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не установлен в .env файле")

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./booking_bot.db")

# Master settings
MASTER_TELEGRAM_ID = int(os.getenv("MASTER_TELEGRAM_ID", "0"))
if MASTER_TELEGRAM_ID == 0:
    print("⚠️  MASTER_TELEGRAM_ID не установлен. Некоторые функции могут не работать.")

# Group settings
GROUP_CHAT_ID = os.getenv("GROUP_CHAT_ID")
if GROUP_CHAT_ID:
    GROUP_CHAT_ID = int(GROUP_CHAT_ID)

# Notification settings
REMINDER_24H_ENABLED = os.getenv("REMINDER_24H_ENABLED", "true").lower() == "true"
REMINDER_2H_ENABLED = os.getenv("REMINDER_2H_ENABLED", "true").lower() == "true"

# Timezone (для планировщика)
TIMEZONE = "Europe/Moscow"

