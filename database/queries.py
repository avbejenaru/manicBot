"""Запросы к базе данных"""
from sqlalchemy import select, and_, func
from sqlalchemy.orm import joinedload
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta
from database.models import Client, Appointment

# Client queries
async def get_or_create_client(session: AsyncSession, telegram_id: int, username: str = None, 
                               first_name: str = None, last_name: str = None) -> Client:
    """Получить или создать клиента"""
    result = await session.execute(select(Client).where(Client.telegram_id == telegram_id))
    client = result.scalar_one_or_none()
    
    if not client:
        client = Client(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
            last_name=last_name
        )
        session.add(client)
        await session.commit()
        await session.refresh(client)
    
    return client

async def get_client_by_id(session: AsyncSession, client_id: int) -> Client:
    """Получить клиента по ID"""
    result = await session.execute(select(Client).where(Client.id == client_id))
    return result.scalar_one_or_none()

async def get_all_clients(session: AsyncSession):
    """Получить всех клиентов"""
    result = await session.execute(select(Client).order_by(Client.first_name))
    return result.scalars().all()

# Appointment queries
async def create_appointment(session: AsyncSession, client_id: int, appointment_date: datetime,
                            service: str = None, notes: str = None) -> Appointment:
    """Создать запись"""
    appointment = Appointment(
        client_id=client_id,
        appointment_date=appointment_date,
        service=service,
        notes=notes
    )
    session.add(appointment)
    await session.commit()
    await session.refresh(appointment, ['client'])
    return appointment

async def get_appointment(session: AsyncSession, appointment_id: int) -> Appointment:
    """Получить запись по ID"""
    result = await session.execute(select(Appointment).where(Appointment.id == appointment_id))
    return result.scalar_one_or_none()

async def get_appointments_by_client(session: AsyncSession, client_id: int):
    """Получить все записи клиента"""
    result = await session.execute(
        select(Appointment)
        .options(joinedload(Appointment.client))
        .where(Appointment.client_id == client_id)
        .order_by(Appointment.appointment_date)
    )
    return result.scalars().unique().all()

async def get_upcoming_appointments(session: AsyncSession, limit: int = 50):
    """Получить предстоящие записи"""
    now = datetime.utcnow()
    result = await session.execute(
        select(Appointment)
        .options(joinedload(Appointment.client))
        .join(Client)
        .where(
            and_(
                Appointment.appointment_date >= now,
                Appointment.status == "scheduled"
            )
        )
        .order_by(Appointment.appointment_date)
        .limit(limit)
    )
    return result.scalars().unique().all()

async def get_appointments_for_reminder(session: AsyncSession, hours: int):
    """Получить записи для напоминания"""
    now = datetime.utcnow()
    reminder_time = now + timedelta(hours=hours)
    
    # Выбираем поле для проверки в зависимости от часов
    if hours == 24:
        reminder_condition = Appointment.reminder_24h_sent == False
    else:
        reminder_condition = Appointment.reminder_2h_sent == False
    
    result = await session.execute(
        select(Appointment)
        .options(joinedload(Appointment.client))
        .join(Client)
        .where(
            and_(
                Appointment.appointment_date >= now,
                Appointment.appointment_date <= reminder_time,
                Appointment.status == "scheduled",
                reminder_condition
            )
        )
    )
    return result.scalars().unique().all()

async def mark_reminder_sent(session: AsyncSession, appointment_id: int, hours: int):
    """Отметить напоминание как отправленное"""
    appointment = await get_appointment(session, appointment_id)
    if appointment:
        if hours == 24:
            appointment.reminder_24h_sent = True
        else:
            appointment.reminder_2h_sent = True
        await session.commit()

async def update_appointment_status(session: AsyncSession, appointment_id: int, status: str):
    """Обновить статус записи"""
    appointment = await get_appointment(session, appointment_id)
    if appointment:
        appointment.status = status
        await session.commit()

