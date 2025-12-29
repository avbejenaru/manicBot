"""Сервис для расчета статистики"""
from sqlalchemy import select, func, and_
from datetime import datetime, timedelta
from database.db import get_session
from database.models import Client, Appointment

async def get_general_statistics() -> str:
    """Получить общую статистику"""
    async with get_session() as session:
        # Всего клиентов
        clients_result = await session.execute(select(func.count(Client.id)))
        total_clients = clients_result.scalar()
        
        # Всего записей
        appointments_result = await session.execute(select(func.count(Appointment.id)))
        total_appointments = appointments_result.scalar()
        
        # Записи на сегодня
        today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        today_end = today_start + timedelta(days=1)
        today_result = await session.execute(
            select(func.count(Appointment.id))
            .where(
                and_(
                    Appointment.appointment_date >= today_start,
                    Appointment.appointment_date < today_end,
                    Appointment.status == "scheduled"
                )
            )
        )
        today_appointments = today_result.scalar()
        
        # Записи на неделю
        week_end = today_start + timedelta(days=7)
        week_result = await session.execute(
            select(func.count(Appointment.id))
            .where(
                and_(
                    Appointment.appointment_date >= today_start,
                    Appointment.appointment_date < week_end,
                    Appointment.status == "scheduled"
                )
            )
        )
        week_appointments = week_result.scalar()
        
        # Выполненные записи
        completed_result = await session.execute(
            select(func.count(Appointment.id))
            .where(Appointment.status == "completed")
        )
        completed_appointments = completed_result.scalar()
        
        text = "📊 <b>Общая статистика</b>\n\n"
        text += f"👥 Всего клиентов: {total_clients}\n"
        text += f"📅 Всего записей: {total_appointments}\n"
        text += f"✅ Выполнено: {completed_appointments}\n"
        text += f"📆 Записей сегодня: {today_appointments}\n"
        text += f"📆 Записей на неделю: {week_appointments}"
        
        return text

async def get_client_statistics(client_id: int) -> str:
    """Получить статистику по клиенту"""
    async with get_session() as session:
        client = await session.get(Client, client_id)
        if not client:
            return "Клиент не найден"
        
        # Всего записей
        total_result = await session.execute(
            select(func.count(Appointment.id))
            .where(Appointment.client_id == client_id)
        )
        total = total_result.scalar()
        
        # Выполненные
        completed_result = await session.execute(
            select(func.count(Appointment.id))
            .where(
                and_(
                    Appointment.client_id == client_id,
                    Appointment.status == "completed"
                )
            )
        )
        completed = completed_result.scalar()
        
        # Предстоящие
        upcoming_result = await session.execute(
            select(func.count(Appointment.id))
            .where(
                and_(
                    Appointment.client_id == client_id,
                    Appointment.appointment_date >= datetime.utcnow(),
                    Appointment.status == "scheduled"
                )
            )
        )
        upcoming = upcoming_result.scalar()
        
        name = client.first_name or client.username or f"ID: {client.telegram_id}"
        text = f"📊 <b>Статистика: {name}</b>\n\n"
        text += f"📅 Всего записей: {total}\n"
        text += f"✅ Выполнено: {completed}\n"
        text += f"📆 Предстоящих: {upcoming}"
        
        return text

