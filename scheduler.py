"""Планировщик уведомлений"""
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from telegram import Bot
from services.notification_service import send_reminders
from config import BOT_TOKEN, TIMEZONE

scheduler = AsyncIOScheduler(timezone=TIMEZONE)

async def setup_scheduler(bot: Bot):
    """Настроить планировщик"""
    # Напоминания за 24 часа - каждый час проверяем
    scheduler.add_job(
        send_reminders,
        trigger=CronTrigger(minute=0),  # Каждый час в 00 минут
        args=[bot, 24],
        id="reminder_24h",
        replace_existing=True
    )
    
    # Напоминания за 2 часа - каждые 30 минут проверяем
    scheduler.add_job(
        send_reminders,
        trigger=CronTrigger(minute="*/30"),  # Каждые 30 минут
        args=[bot, 2],
        id="reminder_2h",
        replace_existing=True
    )
    
    scheduler.start()
    print("✅ Планировщик уведомлений запущен")

def stop_scheduler():
    """Остановить планировщик"""
    if scheduler.running:
        scheduler.shutdown()
        print("⏹️  Планировщик остановлен")
    else:
        print("ℹ️  Планировщик уже остановлен")

