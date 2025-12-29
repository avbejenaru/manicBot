"""Форматирование сообщений"""
from datetime import datetime
from database.models import Appointment, Client

def format_appointment(appointment: Appointment) -> str:
    """Форматировать запись для отображения"""
    client = appointment.client
    client_name = client.first_name or client.username or f"ID: {client.telegram_id}"
    
    date_str = appointment.appointment_date.strftime("%d.%m.%Y %H:%M")
    service = appointment.service or "Не указана"
    
    status_emoji = {
        "scheduled": "📅",
        "completed": "✅",
        "cancelled": "❌"
    }
    
    emoji = status_emoji.get(appointment.status, "📅")
    
    text = f"{emoji} <b>{client_name}</b>\n"
    text += f"📆 Дата: {date_str}\n"
    text += f"💅 Услуга: {service}\n"
    
    if appointment.notes:
        text += f"📝 Примечание: {appointment.notes}\n"
    
    text += f"ID записи: {appointment.id}"
    
    return text

def format_client_info(client: Client) -> str:
    """Форматировать информацию о клиенте"""
    name = client.first_name or client.username or f"ID: {client.telegram_id}"
    text = f"👤 <b>{name}</b>\n"
    
    if client.username:
        text += f"@{client.username}\n"
    if client.phone:
        text += f"📞 {client.phone}\n"
    if client.notes:
        text += f"📝 {client.notes}\n"
    
    return text

