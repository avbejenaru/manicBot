"""Сервис для работы с записями"""
from datetime import datetime
from database.db import get_session
from database.queries import (
    get_or_create_client, create_appointment, get_upcoming_appointments,
    get_appointments_by_client, update_appointment_status
)
from utils.validators import validate_date_time
from utils.formatters import format_appointment

async def create_new_appointment(telegram_id: int, username: str, first_name: str,
                                date_str: str, time_str: str, service: str = None,
                                notes: str = None) -> tuple[bool, str]:
    """Создать новую запись"""
    # Валидация даты и времени
    is_valid, appointment_date, error = validate_date_time(date_str, time_str)
    if not is_valid:
        return False, error
    
    async with get_session() as session:
        # Получить или создать клиента
        client = await get_or_create_client(
            session, telegram_id, username, first_name
        )
        
        # Создать запись
        appointment = await create_appointment(
            session, client.id, appointment_date, service, notes
        )
        
        return True, format_appointment(appointment)

async def get_appointments_list(limit: int = 20) -> str:
    """Получить список предстоящих записей"""
    async with get_session() as session:
        appointments = await get_upcoming_appointments(session, limit)
        
        if not appointments:
            return "📅 Нет предстоящих записей"
        
        # Форматируем внутри сессии, чтобы связанные объекты были доступны
        text = f"📋 <b>Предстоящие записи ({len(appointments)})</b>\n\n"
        for appointment in appointments:
            text += format_appointment(appointment) + "\n\n"
        
        return text

async def get_client_appointments(telegram_id: int) -> str:
    """Получить записи конкретного клиента"""
    async with get_session() as session:
        client = await get_or_create_client(session, telegram_id)
        appointments = await get_appointments_by_client(session, client.id)
        
        if not appointments:
            return "📅 У вас нет записей"
        
        # Форматируем внутри сессии, чтобы связанные объекты были доступны
        text = f"📋 <b>Ваши записи ({len(appointments)})</b>\n\n"
        for appointment in appointments:
            text += format_appointment(appointment) + "\n\n"
        
        return text

async def complete_appointment(appointment_id: int) -> tuple[bool, str]:
    """Отметить запись как выполненную"""
    async with get_session() as session:
        await update_appointment_status(session, appointment_id, "completed")
        return True, "Запись отмечена как выполненная"

async def cancel_appointment(appointment_id: int) -> tuple[bool, str]:
    """Отменить запись"""
    async with get_session() as session:
        await update_appointment_status(session, appointment_id, "cancelled")
        return True, "Запись отменена"

