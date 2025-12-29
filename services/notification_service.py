"""Сервис для отправки уведомлений"""
from telegram import Bot
from database.db import get_session
from database.queries import get_appointments_for_reminder, mark_reminder_sent
from utils.formatters import format_appointment
from config import GROUP_CHAT_ID, REMINDER_24H_ENABLED, REMINDER_2H_ENABLED

async def send_reminders(bot: Bot, hours: int):
    """Отправить напоминания за указанное количество часов"""
    if hours == 24 and not REMINDER_24H_ENABLED:
        return
    if hours == 2 and not REMINDER_2H_ENABLED:
        return
    
    async with get_session() as session:
        appointments = await get_appointments_for_reminder(session, hours)
        
        for appointment in appointments:
            try:
                client = appointment.client
                reminder_text = f"🔔 <b>Напоминание</b>\n\n"
                reminder_text += f"У вас запись через {hours} часов!\n\n"
                reminder_text += format_appointment(appointment)
                
                # Отправить клиенту
                await bot.send_message(
                    chat_id=client.telegram_id,
                    text=reminder_text,
                    parse_mode="HTML"
                )
                
                # Отметить как отправленное
                await mark_reminder_sent(session, appointment.id, hours)
                
            except Exception as e:
                print(f"Ошибка при отправке напоминания: {e}")

async def send_appointment_notification(bot: Bot, appointment, message: str):
    """Отправить уведомление о записи"""
    try:
        client = appointment.client
        await bot.send_message(
            chat_id=client.telegram_id,
            text=message,
            parse_mode="HTML"
        )
    except Exception as e:
        print(f"Ошибка при отправке уведомления: {e}")

